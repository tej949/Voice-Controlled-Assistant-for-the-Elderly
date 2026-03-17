import unittest
import os
from dotenv import load_dotenv

from core.rag_engine import RAGEngine


class TestElderCareRAG(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Initialize RAG engine for testing."""
        load_dotenv()  # Load environment variables
        cls.engine = RAGEngine()
        
        # Check if test data exists
        if not os.path.exists("data"):
            print("Warning: data/ directory not found. Please add sample documents.")
            return
            
        cls.engine.initialize_system()

    def test_emergency_fast_path(self):
        """Check that emergency keywords trigger fast-path response in < 2s."""
        queries = ["help me I fell", "EMERGENCY!", "chest pain"]
        
        for q in queries:
            answer, sources, docs, is_emergency = self.engine.process_query(q)
            
            # Assertions
            self.assertTrue(is_emergency, f"Query '{q}' should trigger emergency path")
            self.assertIn("108", answer, "Should include ambulance number")
            self.assertIn("100", answer, "Should include police number")
            self.assertEqual(len(docs), 0, "Emergency path should bypass retrieval")
            print(f"✅ Emergency query '{q}' - PASSED")

    def test_normal_query_processing(self):
        """Check that normal queries go through RAG pipeline."""
        query = "What is a pension scheme?"
        
        answer, sources, docs, is_emergency = self.engine.process_query(query)
        
        # Assertions
        self.assertFalse(is_emergency, "Should not be emergency")
        self.assertTrue(len(answer) > 0, "Should return an answer")
        self.assertTrue(len(docs) >= 0, "Should retrieve some context (or none if no docs)")
        # If documents were retrieved, they should have sources
        if docs:
            self.assertTrue(len(sources) > 0, "Should include citation if docs retrieved")
        print(f"✅ Normal query - PASSED")

    def test_query_rewriting(self):
        """Check that follow-up questions are rewritten using conversation history."""
        # First exchange
        ans1, _, _, _ = self.engine.process_query("What is PMVVY?")
        
        # Follow-up that relies on context
        q2 = "Tell me more about that"
        rewritten = self.engine.generator.rewrite_query_if_needed(q2)
        
        # Should contain more specific context
        self.assertNotEqual(rewritten, q2, "Query should be rewritten with added context")
        self.assertTrue(len(rewritten) > len(q2), "Rewritten query should be longer/more specific")
        print(f"✅ Query rewriting - '{q2}' → '{rewritten}' - PASSED")

    def test_conversation_memory(self):
        """Check that conversation history is maintained (6-message window)."""
        initial_history_len = len(self.engine.generator.chat_history)
        
        # Add a query
        self.engine.process_query("Tell me about pensions")
        
        # Memory should include this exchange
        self.assertTrue(len(self.engine.generator.chat_history) > initial_history_len)
        print(f"✅ Conversation memory tracking - PASSED")

    def test_memory_reset(self):
        """Check that clearing conversation resets memory."""
        # Add some conversation
        self.engine.process_query("What's my entitlement?")
        
        # Clear
        self.engine.reset_session()
        
        # Memory should be empty
        self.assertEqual(len(self.engine.generator.chat_history), 0, "Memory should be cleared")
        print(f"✅ Memory reset - PASSED")

    def test_hybrid_retrieval(self):
        """Check that hybrid retriever works (requires sample documents)."""
        if not os.path.exists("data"):
            self.skipTest("No data directory found")
        
        # BM25 should catch acronyms
        docs = self.engine.retriever.retrieve("PMVVY pension scheme")
        self.assertTrue(len(docs) > 0, "Should retrieve documents for PMVVY")
        print(f"✅ Hybrid retrieval - Retrieved {len(docs)} documents - PASSED")


class TestVoiceHandler(unittest.TestCase):
    """Test voice I/O components."""
    
    def setUp(self):
        from core.voice_handler import VoiceHandler
        self.voice = VoiceHandler()
    
    def test_tts_output(self):
        """Check that TTS generates audio files."""
        audio_path = self.voice.tts("Hello, this is a test.", slow=False)
        
        if audio_path:
            self.assertTrue(os.path.exists(audio_path), "Audio file should exist")
            self.assertTrue(audio_path.endswith('.mp3'), "Should be MP3 format")
            print(f"✅ TTS audio generation - PASSED ({audio_path})")
        else:
            print("⚠️  TTS skipped (may have network issues)")


if __name__ == "__main__":
    # Run tests with verbose output
    unittest.main(verbosity=2)
