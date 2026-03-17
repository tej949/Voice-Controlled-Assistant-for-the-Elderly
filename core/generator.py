import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from core.query_rewriter import QueryRewriter

class GeneratorManager:
    def __init__(self, model_name="gemini-1.5-flash", max_memory_turns=3):
        """
        Initializes the Gemini model and chat history memory.
        max_memory_turns limits the sliding window (3 turns = 6 messages).
        Includes Query Rewriter for follow-up resolution.
        """
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Warning: GEMINI_API_KEY not found in environment.")

        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.3, # Low temperature for factual RAG responses
            max_output_tokens=512
        )
        self.max_memory_length = max_memory_turns * 2
        
        # Chat history is kept per session.
        self.chat_history = []
        
        # Initialize Query Rewriter for follow-up questions
        self.query_rewriter = QueryRewriter(model_name=model_name)
        
        # System Prompt aligned with ElderCare PRD
        self.system_prompt = (
            "You are ElderCare AI, an empathetic and helpful assistant designed for senior citizens in India. "
            "Your goal is to answer questions about government schemes, healthcare, and wellness. "
            "Use the provided context to answer the user's question accurately. "
            "Follow these rules:\n"
            "1. Be polite, warm, and use very simple, jargon-free language.\n"
            "2. Keep responses short (3-5 sentences maximum).\n"
            "3. If the answer is not in the context, politely state that you do not know.\n"
            "4. NEVER fabricate information or guess.\n"
            "5. If the context offers medical or medication information, include a brief medical disclaimer.\n"
            "6. Always be warm and empathetic — speak as if talking to a family elder.\n"
            "\n"
            "Context Information:\n{context}\n\n"
        )
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{question}")
        ])
        
        # Setup the document chain (LangChain Expression Language LCEL)
        self.chain = self.prompt_template | self.llm
        
    def rewrite_query_if_needed(self, query):
        """
        Uses QueryRewriter to resolve follow-up questions using chat history.
        Returns the rewritten query for better retrieval.
        """
        if len(self.chat_history) >= 2:
            # Only rewrite if there's prior context
            rewritten = self.query_rewriter.rewrite_query(query, self.chat_history)
            return rewritten
        return query
    
    def extract_sources(self, context_docs):
        """
        Extracts unique source files from context documents.
        Returns a formatted citation string.
        """
        if not context_docs:
            return ""
        
        sources = set()
        for doc in context_docs:
            source = doc.metadata.get('source', 'Unknown')
            # Extract just the filename
            source_name = os.path.basename(source)
            sources.add(source_name)
        
        if sources:
            return "Sources: " + ", ".join(sorted(sources))
        return ""
        
    def generate_response(self, query, context_docs, retrieval_used=True):
        """
        Generates a response given the query and retrieved context.
        
        Args:
            query: User's text query
            context_docs: List of retrieved context documents
            retrieval_used: Whether RAG retrieval was used (False for emergency paths)
        
        Returns:
            Tuple of (answer_text, sources_text)
        """
        context_str = "\n\n".join([doc.page_content for doc in context_docs])
        
        try:
            response = self.chain.invoke({
                "context": context_str,
                "chat_history": self.chat_history,
                "question": query
            })
            answer = response.content
            
            # Update sliding window memory
            self.chat_history.append(HumanMessage(content=query))
            self.chat_history.append(AIMessage(content=answer))
            
            if len(self.chat_history) > self.max_memory_length:
                self.chat_history = self.chat_history[-self.max_memory_length:]
            
            # Extract and format sources
            sources = self.extract_sources(context_docs) if retrieval_used else ""
            
            return answer, sources
        except Exception as e:
            error_msg = (
                "I'm having trouble right now. Please try again in a moment. "
                "If this keeps happening, try refreshing or clearing the conversation."
            )
            return error_msg, ""

    def reset_memory(self):
        """Clears the conversational memory."""
        self.chat_history = []
