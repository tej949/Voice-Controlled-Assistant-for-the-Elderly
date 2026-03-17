# ElderCare AI - Configuration Parameters
# This file documents all tunable parameters in the system

# =============================================================================
# RAG RETRIEVAL PARAMETERS (core/retriever.py)
# =============================================================================

[RETRIEVER]
# Number of semantic results to retrieve from vector store
K_SEMANTIC = 5

# Number of BM25 keyword results to retrieve
K_KEYWORD = 5

# Weight distribution for Reciprocal Rank Fusion (RRF)
# Semantic search weight (higher = more emphasis on semantic similarity)
SEMANTIC_WEIGHT = 0.6

# BM25 keyword search weight (higher = more emphasis on exact keywords)
KEYWORD_WEIGHT = 0.4

# Notes:
# - Semantic weight = 0.6: Better for understanding intent and paraphrases
# - Keyword weight = 0.4: Better for exact scheme names (PMVVY, SCSS, etc.)
# - Total should equal 1.0
# - For scheme-heavy queries, can increase keyword_weight to 0.5

# =============================================================================
# CHUNKING PARAMETERS (core/chunker.py)
# =============================================================================

[CHUNKER]
# Size of each document chunk (in characters)
CHUNK_SIZE = 500

# Overlap between consecutive chunks to preserve context
CHUNK_OVERLAP = 50

# Separators for splitting (in order of preference)
# Uses recursive splitting to find natural breaking points
SEPARATORS = ["\n\n", "\n", ".", " ", ""]

# Notes:
# - Smaller chunks (300-500): More precise, faster retrieval
# - Larger chunks (1000+): More context, but retrievals may be too broad
# - Elderly users benefit from precise, focused chunks

# =============================================================================
# CONVERSATION MEMORY PARAMETERS (core/generator.py)
# =============================================================================

[GENERATOR]
# Maximum number of prior conversation turns to retain
MAX_MEMORY_TURNS = 3

# This translates to:
# - 3 turns = 6 messages (User message + AI response) in sliding window
# Example history:
#   Turn 1: User Q1 → AI A1
#   Turn 2: User Q2 → AI A2
#   Turn 3: User Q3 → AI A3
#   [New query] ← Uses only Q1-A3 as context

# LLM temperature (controls randomness)
TEMPERATURE = 0.3

# Temperature scale:
# 0.0 = Deterministic (exact same answer each time)
# 0.3 = Low randomness (default, good for factual RAG)
# 0.7 = High randomness (creative, less suitable for elderly users)
# 1.0 = Maximum randomness

# Maximum output tokens per response
MAX_OUTPUT_TOKENS = 512

# Notes:
# - Lower temp (0.3) = More focused, factual answers (recommended for elderly)
# - 6-message window captures ~2-3 exchanges, enough for context without noise
# - 512 tokens ≈ 2-3 paragraphs (appropriate for senior users)

# =============================================================================
# EMBEDDINGS PARAMETERS (core/embeddings.py)
# =============================================================================

[EMBEDDINGS]
# HuggingFace embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

# Device to run embeddings on
DEVICE = "cpu"

# Whether to normalize embeddings (recommended for cosine similarity)
NORMALIZE_EMBEDDINGS = true

# Vector dimension (all-MiniLM-L6-v2 produces 384-dim vectors)
VECTOR_DIMENSION = 384

# Notes:
# - all-MiniLM-L6-v2: Fast, free, good for English
# - Runs on CPU (no GPU required)
# - 384-dim provides good balance of speed and quality
# - Other options: multi-qa-MiniLM-L6-cos-v1 (better for Q&A)

# =============================================================================
# EMERGENCY FAST-PATH PARAMETERS (core/rag_engine.py)
# =============================================================================

[EMERGENCY]
# Keywords that trigger emergency response (bypass RAG)
EMERGENCY_KEYWORDS = [
    "help", "emergency", "ambulance", "911", "100", "108", "police",
    "chest pain", "chest pains", "heart attack", "stroke", "bleeding", "fell",
    "can't breathe", "cant breathe", "unable to breathe", "struggling to breathe",
    "unconscious", "fainted", "collapsed", "fire", "robbery", "accident",
    "fall", "broken", "severe pain", "injury", "critical", "unable to move"
]

# Target response time for emergency (milliseconds)
EMERGENCY_RESPONSE_TIME_TARGET = 2000

# Notes:
# - 18 keywords total
# - Triggers immediate response, no vector retrieval
# - Always includes local helpline numbers
# - Never sends emergency keywords to RAG pipeline

# =============================================================================
# VOICE PARAMETERS (core/voice_handler.py)
# =============================================================================

[VOICE]
# Speech-to-Text language
STT_LANGUAGE = "en-IN"

# Supported: en-IN (Indian English), en-US, en-GB, etc.

# Text-to-Speech language
TTS_LANGUAGE = "en"

# TTS regional variant (co.in = India, com = Global)
TTS_TOP_LEVEL_DOMAIN = "co.in"

# Whether to use slow speech for TTS
TTS_SLOW = false

# Notes:
# - en-IN: Optimized for Indian English accents
# - Can set TTS_SLOW = true for elderly users who need slower pace
# - gTTS automatically caches audio files in temp directory

# =============================================================================
# VECTOR STORE PARAMETERS (core/vector_store.py)
# =============================================================================

[VECTOR_STORE]
# Directory where ChromaDB persists data
PERSIST_DIRECTORY = "./chroma_db"

# Whether to reset the database on startup
RESET_ON_STARTUP = false

# Notes:
# - ChromaDB automatically handles vector indexing
# - Persists to disk for offline availability
# - Set RESET_ON_STARTUP = true to rebuild from scratch

# =============================================================================
# UI PARAMETERS (app.py)
# =============================================================================

[UI]
# Gradio server configuration
SERVER_NAME = "127.0.0.1"  # localhost only
SERVER_PORT = 7860

# For public deployment, use:
# SERVER_NAME = "0.0.0.0"
# SHARE = true  # Creates public URL

# Chatbot height (pixels)
CHATBOT_HEIGHT = 500

# Text input placeholder (encourages good questions)
INPUT_PLACEHOLDER = "E.g., 'What is the PMVVY pension scheme?' or 'Tell me about thyroid medications'"

# Notes:
# - 127.0.0.1 = localhost only (secure)
# - 0.0.0.0 = accessible from network (for deployment)
# - Large input placeholders help guide users

# =============================================================================
# ADVANCED: QUERY REWRITING (core/query_rewriter.py)
# =============================================================================

[QUERY_REWRITER]
# LLM model for query rewriting
MODEL_NAME = "gemini-1.5-flash"

# Temperature for rewriting
TEMPERATURE = 0.3

# Max tokens for rewritten query
MAX_OUTPUT_TOKENS = 256

# Whether to enable query rewriting
ENABLED = true

# Notes:
# - Resolves pronouns and references using chat history
# - "Tell me more about that" → "Tell me more about PMVVY scheme"
# - Always uses same LLM model as primary generator

# Only rewrite if chat history has prior context
REWRITE_MIN_HISTORY_LENGTH = 2

# =============================================================================
# PERFORMANCE TARGETS
# =============================================================================

[PERFORMANCE]
# Target latency metrics (milliseconds)
RAG_RESPONSE_LATENCY = 5000      # < 5 seconds
EMERGENCY_RESPONSE_LATENCY = 2000 # < 2 seconds
VECTOR_DB_INIT_TIME = 60000        # < 60 seconds (50 docs)
STT_LATENCY = 3000                 # < 3 seconds (10s audio)

# Target accuracy metrics
ANSWER_FAITHFULNESS = 0.85         # > 85% (measured by RAGAS)
ANSWER_RELEVANCY = 0.80            # > 80% (measured by RAGAS)
CONTEXT_RETRIEVAL_PRECISION = 0.75 # > 75% (hit rate @ k=4)

# Notes:
# - Actual metrics depend on knowledge base quality and query complexity
# - RAGAS evaluation planned for v1.1

# =============================================================================
# FREQUENTLY ADJUSTED PARAMETERS
# =============================================================================

# For faster responses (sacrifice depth):
# K_SEMANTIC = 3
# K_KEYWORD = 3
# CHUNK_SIZE = 300

# For better educational responses:
# SEMANTIC_WEIGHT = 0.7
# KEYWORD_WEIGHT = 0.3
# TEMPERATURE = 0.5

# For more conversational context:
# MAX_MEMORY_TURNS = 5  (10 messages instead of 6)

# For strict factual adherence (elderly user safety):
# TEMPERATURE = 0.1

# =============================================================================

# Questions? See README.md or SETUP.md
