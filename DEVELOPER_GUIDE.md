# 🚀 Quick Reference Guide for Developers

## Getting Started in 5 Minutes

### 1. Setup Environment
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env
```

### 2. Add API Key
- Get free key: https://makersuite.google.com/app/apikeys
- Edit `.env`:
  ```
  GEMINI_API_KEY=AIza_your_key_here
  ```

### 3. Add Knowledge Base (Optional)
```bash
# Place .txt or .pdf in data/ directory
echo "PMVVY is a pension scheme..." > data/PMVVY_scheme.txt
```

### 4. Run the App
```bash
python app.py
# Open: http://127.0.0.1:7860
```

---

## Module Description

### `core/rag_engine.py` — Master Orchestrator
**Main entry point for RAG processing**

```python
from core.rag_engine import RAGEngine

engine = RAGEngine()
engine.initialize_system()  # Load docs, build DB

answer, sources, docs, is_emergency = engine.process_query("What is PMVVY?")
```

**Key Methods:**
- `initialize_system()` — Loads documents and builds vector store
- `process_query(query)` — Full RAG pipeline (returns 4-tuple)
- `reset_session()` — Clears conversation memory

---

### `core/generator.py` — LLM Answer Generation
**Manages conversational state and generates responses**

```python
from core.generator import GeneratorManager

gen = GeneratorManager()
answer, sources = gen.generate_response(query, context_docs)
```

**Key Features:**
- Chat memory management (6-message window)
- Query rewriting integration
- Source citation extraction
- Medical disclaimer support

---

### `core/query_rewriter.py` — Follow-Up Intelligence ⭐ NEW
**Resolves pronouns and references using chat history**

```python
from core.query_rewriter import QueryRewriter

rewriter = QueryRewriter()
rewritten = rewriter.rewrite_query("Tell me more about that", chat_history)
# Output: "Tell me more about PMVVY pension scheme benefits"
```

**Why It Matters:**
- Elderly users ask "Tell me more", not "Tell me more about PMVVY"
- System resolves context automatically

---

### `core/retriever.py` — Hybrid Search
**Combines semantic + keyword retrieval**

```python
from core.retriever import HybridRetrieverManager

retriever = HybridRetrieverManager(vector_store, documents)
docs = retriever.retrieve("PMVVY pension")
# Uses RRF: 60% semantic, 40% BM25
```

**When to Adjust:**
- More keyword-focused? Increase `KEYWORD_WEIGHT` to 0.5
- More semantic? Increase `SEMANTIC_WEIGHT` to 0.7

---

### `core/vector_store.py` — ChromaDB Storage
**Manages persistent vector database**

```python
from core.vector_store import VectorStoreManager

vs = VectorStoreManager()
vs.initialize_db(chunks)      # First time
vs.get_vector_store()         # Load existing
```

---

### `core/voice_handler.py` — Voice I/O
**Speech-to-Text and Text-to-Speech**

```python
from core.voice_handler import VoiceHandler

voice = VoiceHandler()
text = voice.stt("audio.wav")                    # Speech → Text
audio_path = voice.tts("Hello, how are you?", slow=True)  # Text → Speech
# Returns: /tmp/response_abc123.mp3
```

**Tuning:**
- `slow=True` for elderly users who need slower playback
- Supports Indian English (en-IN) by default

---

### `app.py` — Gradio UI
**Web interface and user interactions**

```python
python app.py
# Starts server on http://127.0.0.1:7860
```

**Key Functions:**
- `chat_interface()` — Handles text and voice input
- `trigger_emergency()` — Emergency button handler
- `clear_conversation()` — Reset session

---

## Common Tasks

### Add a New Knowledge Domain

1. **Create file:**
   ```bash
   echo "# Ayushman Bharat

   This is a health insurance scheme...
   Eligibility: Below poverty line households
   Coverage: Hospital care up to ₹5 lakhs/year
   " > data/Ayushman_Bharat.txt
   ```

2. **Restart app** — It auto-loads new documents
3. **Test:**
   - "What is Ayushman Bharat?"
   - "Am I eligible for Ayushman?"

---

### Adjust RAG Parameters

**For faster responses (sacrifice depth):**
```python
# core/retriever.py
K_SEMANTIC = 3    # Was 5
K_KEYWORD = 3     # Was 5

# core/generator.py
TEMPERATURE = 0.2  # More focused
MAX_OUTPUT_TOKENS = 256  # Shorter answers
```

**For better conversational flow:**
```python
# core/generator.py
MAX_MEMORY_TURNS = 5  # Was 3 (10 messages instead of 6)
```

---

### Add Emergency Keywords

```python
# core/rag_engine.py
EMERGENCY_KEYWORDS = [
    # ... existing keywords ...
    "dizzy", "dizzy spell", "faint", "fainting"  # Add new
]
```

Then test:
```bash
python test_rag.py TestElderCareRAG.test_emergency_fast_path
```

---

### Debug Query Rewriting

```python
from core.query_rewriter import QueryRewriter
from core.generator import GeneratorManager

gen = GeneratorManager()
gen.chat_history.append(HumanMessage("What is PMVVY?"))
gen.chat_history.append(AIMessage("PMVVY is a pension scheme..."))

rewriter = QueryRewriter()
rewritten = rewriter.rewrite_query("Tell me more", gen.chat_history)
print(f"Original: 'Tell me more'")
print(f"Rewritten: '{rewritten}'")
```

---

## Testing

### Run All Tests
```bash
python test_rag.py -v
```

### Test Specific Feature
```bash
python -m unittest test_rag.TestElderCareRAG.test_query_rewriting
```

### Test Emergency Response (Quick)
```python
from core.rag_engine import RAGEngine

engine = RAGEngine()
engine.initialize_system()

answer, _, _, is_emergency = engine.process_query("I fell and can't move")
assert is_emergency, "Should detect emergency"
assert "108" in answer, "Should include ambulance"
print("✅ Emergency detection works!")
```

---

## Performance Monitoring

### Measure RAG Latency
```python
import time
from core.rag_engine import RAGEngine

engine = RAGEngine()
engine.initialize_system()

start = time.time()
answer, _, _, _ = engine.process_query("What is PMVVY?")
elapsed = time.time() - start
print(f"⏱️  Response time: {elapsed:.2f}s")
# Target: < 5 seconds
```

### Check Memory Usage
```python
import sys
from core.generator import GeneratorManager

gen = GeneratorManager()
# After some conversations:
history_size = sys.getsizeof(gen.chat_history)
print(f"Memory used: {history_size} bytes")
# Should be small (<10KB for 6 messages)
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'langchain'"
```bash
pip install -r requirements.txt
```

### "GEMINI_API_KEY not found"
```bash
cp .env.example .env
# Edit .env and add your key
```

### "No documents loaded"
```bash
# Check data/ directory
ls data/
# Should see .txt or .pdf files
# If empty, copy sample files:
echo "PMVVY Scheme Details" > data/sample.txt
```

### Microphone not working
```python
# Fall back to text input
# Keyboard tab (💬) always available
```

### Slow responses
- Check internet (Gemini API needs connection)
- Reduce `K_SEMANTIC` and `K_KEYWORD` in retriever
- Check if vector DB is corrupted: `rm -rf chroma_db/`

---

## Key Concepts

### Reciprocal Rank Fusion (RRF)
Combines multiple rankers without training:
1. Semantic search ranks: [doc1=1st, doc2=2nd, doc3=3rd]
2. BM25 ranks: [doc3=1st, doc1=2nd, doc4=3rd]
3. RRF merges them: [doc1, doc3, doc2, doc4, ...]

**Code:**
```python
# In core/retriever.py
EnsembleRetriever(
    retrievers=[semantic, bm25],
    weights=[0.6, 0.4]  # 60% semantic, 40% keyword
)
```

### Query Rewriting Flow
```
User: "Tell me more about that"
        ↓
QueryRewriter checks: is there prior context?
        ↓ YES
Sends to Gemini: "Context: 'What is PMVVY?'
                 Rewrite: 'Tell me more about that'"
        ↓
Gemini responds: "Tell me more about PMVVY pension scheme"
        ↓
New query used for retrieval (better results!)
```

### Emergency Fast-Path
```
User input: "chest pain"
        ↓
Check: "chest pain" in EMERGENCY_KEYWORDS?
        ↓ YES
Return hardcoded response (0 seconds retrieval)
Skip RAG, skip LLM, just return helplines
Return 108, 100, 104, 14567
        ↓ < 2 seconds total
```

---

## API Reference

### RAGEngine.process_query()
```python
answer, sources, context_docs, is_emergency = engine.process_query("What is PMVVY?")

# Returns:
# - answer (str): The response text
# - sources (str): "Sources: PMVVY_scheme.txt, ..."
# - context_docs (list): Retrieved document chunks
# - is_emergency (bool): True if emergency fast-path triggered
```

### QueryRewriter.rewrite_query()
```python
rewritten = rewriter.rewrite_query(
    current_query="Tell me more",
    chat_history=[HumanMessage(...), AIMessage(...), ...]
)
# Returns: Rewritten query as string
```

### VoiceHandler
```python
# STT
text = voice_handler.stt("path/to/audio.wav")

# TTS
audio_path = voice_handler.tts("Hello", slow=False)
# Returns: Path to .mp3 file
```

---

## Environment Variables

```bash
# Required
GEMINI_API_KEY=AIza_...

# Optional (with defaults)
CHROMA_DB_PATH=./chroma_db
DATA_DIR=./data
LOG_LEVEL=INFO
TTS_SPEED=normal  # or 'slow'
LLM_MODEL=gemini-1.5-flash
```

---

## Resources

- **LangChain:** https://python.langchain.com/
- **ChromaDB:** https://docs.trychroma.com/
- **Gemini API:** https://ai.google.dev/
- **Gradio:** https://gradio.app/
- **rank-bm25:** https://github.com/dorianbrown/rank_bm25

---

## Version History

- **v1.0** (March 2026) — MVP complete
  - All core features implemented
  - Query rewriting added
  - Comprehensive documentation
  
- **v1.1** (Q2 2026) — Evaluation & optimization
  - RAGAS metrics
  - Medication reminders
  
- **v1.2+** (Future)
  - Multi-language support
  - Additional integrations

---

*Happy coding! For issues, check README.md or SETUP.md*
