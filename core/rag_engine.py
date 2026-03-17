from dotenv import load_dotenv

from core.document_loader import DocumentLoader
from core.chunker import Chunker
from core.vector_store import VectorStoreManager
from core.retriever import HybridRetrieverManager
from core.generator import GeneratorManager
from core.voice_handler import VoiceHandler

# Expanded emergency keywords from PRD (18 keywords total)
EMERGENCY_KEYWORDS = [
    # Core emergency
    "help", "emergency", "ambulance", "911", "100", "108", "police",
    # Health crises
    "chest pain", "chest pains", "heart attack", "stroke", "bleeding", "fell", 
    "can't breathe", "cant breathe", "unable to breathe", "struggling to breathe",
    "unconscious", "fainted", "collapsed", "fire", "robbery", "accident",
    # Elderly-specific
    "fall", "broken", "severe pain", "injury", "critical", "unable to move"
]

EMERGENCY_RESPONSE = (
    "🚨 EMERGENCY DETECTED 🚨\n\n"
    "Please hang up and call these numbers IMMEDIATELY:\n\n"
    "📞 Ambulance: 108\n"
    "🚔 Police & Fire: 100\n"
    "⚕️ Health Helpline: 104\n"
    "👴 Senior Citizen Helpline (24/7): 14567\n\n"
    "If you can, tell your family or neighbours about the emergency. "
    "**Please get professional help right away!**"
)

class RAGEngine:
    def __init__(self):
        load_dotenv()
        
        self.doc_loader = DocumentLoader()
        self.chunker = Chunker()
        self.vector_store_manager = VectorStoreManager()
        self.generator = GeneratorManager()
        self.voice_handler = VoiceHandler()
        
        self.retriever = None

    def initialize_system(self):
        """Loads docs, chunks, builds vector store, and initializes retriever."""
        docs = self.doc_loader.load_documents()
        chunks = self.chunker.split_documents(docs)
        
        if not chunks:
            print("Warning: No documents loaded into the system.")
            return False
            
        # Get or create vector db
        vector_store = self.vector_store_manager.get_vector_store()
        if not vector_store:
            vector_store = self.vector_store_manager.initialize_db(chunks)
            
        # Initialize Hybrid Retriever
        self.retriever = HybridRetrieverManager(vector_store, chunks)
        print("RAG Engine Initialization Complete.")
        return True

    def process_query(self, query):
        """
        End-to-end processing of a user text query with query rewriting and citation tracking.
        
        Returns:
            Tuple of (answer_text, sources_text, context_docs, is_emergency)
        """
        if not query or not query.strip():
            return "Please ask a question.", "", [], False

        # 1. Emergency Fast-Path Check
        lower_query = query.lower()
        for kw in EMERGENCY_KEYWORDS:
            if kw in lower_query:
                # Bypass RAG entirely!
                return EMERGENCY_RESPONSE, "", [], True

        # 2. Query Rewriting (resolve follow-ups using chat history)
        rewritten_query = self.generator.rewrite_query_if_needed(query)
        
        # 3. Retrieve Context using rewritten query
        if not self.retriever:
            return "The knowledge base has not been loaded yet. Please contact support.", "", [], False
        
        try:
            context_docs = self.retriever.retrieve(rewritten_query)
        except Exception as e:
            print(f"Retrieval error: {e}")
            return "I'm having trouble retrieving information. Please try again.", "", [], False
        
        # 4. Generate response with Gemini
        answer, sources = self.generator.generate_response(
            rewritten_query, 
            context_docs,
            retrieval_used=True
        )
        
        return answer, sources, context_docs, False

    def reset_session(self):
        self.generator.reset_memory()
        return "Session cleared. How can I help you today?"
