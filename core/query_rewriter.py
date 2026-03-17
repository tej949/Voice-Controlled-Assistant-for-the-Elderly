"""
Query Rewriting Module
Resolves pronouns and references from chat history into standalone, searchable queries.
This is critical for elderly users who ask follow-up questions like "Tell me more about that."
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage


class QueryRewriter:
    def __init__(self, model_name="gemini-1.5-flash"):
        """
        Initializes the Query Rewriter using Gemini LLM.
        """
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Warning: GEMINI_API_KEY not found in environment.")

        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.3,
            max_output_tokens=256
        )

        # System prompt for query rewriting
        self.system_prompt = (
            "You are a query rewriting assistant. Your job is to take a follow-up question "
            "from a user and rewrite it as a standalone search query that does NOT rely on "
            "previous context. Resolve all pronouns (he, she, it, that, this) using the chat history provided.\n\n"
            "RULES:\n"
            "1. Output ONLY the rewritten query (no explanations or markers).\n"
            "2. If the follow-up is a standalone question already, return it as-is.\n"
            "3. If you cannot resolve the reference, include both the original and likely topic.\n"
            "4. Keep the rewritten query factual, concise, and searchable (max 20 words).\n\n"
            "Chat History:\n{chat_history}\n\n"
            "User's Follow-up Question: {current_query}\n\n"
            "Rewritten Standalone Query:"
        )

        self.prompt_template = ChatPromptTemplate.from_template(self.system_prompt)

    def rewrite_query(self, current_query, chat_history):
        """
        Takes a current query and chat history, returns a rewritten standalone query.
        
        Args:
            current_query: The latest user question (string)
            chat_history: List of HumanMessage and AIMessage objects from prior turns
        
        Returns:
            Rewritten query as a string
        """
        if not chat_history or len(chat_history) < 2:
            # No prior context, return original query
            return current_query

        # Format chat history for the prompt
        history_str = ""
        for i, msg in enumerate(chat_history[-6:]):  # Use last 3 turns (6 messages)
            if isinstance(msg, HumanMessage):
                history_str += f"User: {msg.content}\n"
            elif isinstance(msg, AIMessage):
                history_str += f"Assistant: {msg.content}\n"

        try:
            # Invoke the rewriting chain
            rewritten = self.llm.invoke(
                self.prompt_template.format(
                    chat_history=history_str,
                    current_query=current_query
                )
            )
            
            rewritten_text = rewritten.content.strip()
            # If the LLM returns empty or very short output, fall back to original
            if not rewritten_text or len(rewritten_text) < 3:
                return current_query
                
            return rewritten_text
            
        except Exception as e:
            print(f"Query rewriting error: {e}. Returning original query.")
            return current_query
