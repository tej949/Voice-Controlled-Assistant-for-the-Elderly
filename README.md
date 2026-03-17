# 🌿 ElderCare AI — Voice-Controlled Assistant for the Elderly

**ElderCare AI** is a voice-first, AI-powered assistant built specifically for senior citizens in India. It leverages Retrieval-Augmented Generation (RAG) to provide accurate, cited answers about government financial schemes, medication guidance, and emergency support — all through natural language conversation and voice interaction.

**Status:** ✅ MVP Complete (v1.0 - March 2026)

---

## 📋 Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Knowledge Base](#knowledge-base)
- [Technology Stack](#technology-stack)
- [Development](#development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Roadmap](#roadmap)

---

## ✨ Features

### 1. **RAG-Powered Q&A** 
- Answers grounded in verified knowledge base (government schemes, medication guides)
- Hybrid retrieval: semantic search + BM25 keyword matching
- Reciprocal Rank Fusion (RRF) for optimal result ranking
- Source citations on every factual answer
- Hallucination prevention through grounding

### 2. **Voice Interaction**
- Speech-to-Text (STT) via Google Web API, optimized for Indian English
- Text-to-Speech (TTS) via gTTS with configurable speed (slower for elderly users)
- Full voice I/O in Gradio UI — no typing required
- Automatic audio playback of responses

### 3. **Conversational Memory**
- 6-message (3-turn) sliding window memory for context
- Query rewriting resolves pronouns and references ("Tell me more about that")
- Session-scoped (cleared on page refresh)

### 4. **Emergency Fast-Path**
- 18 emergency keywords trigger instant response (< 2 seconds)
- Keywords: help, chest pain, emergency, ambulance, fell, can't breathe, heart attack, stroke, bleeding, unconscious, fire, police, robbery, accident, etc.
- Emergency response bypasses RAG, includes local emergency numbers:
  - 🚑 Ambulance: **108**
  - 🚔 Police: **100**
  - ⚕️ Health Helpline: **104**
  - 👴 Senior Citizen Helpline (24/7): **14567**

### 5. **Accessible UI (Dark Theme)**
- WCAG AAA compliant typography (18px+ for body text)
- High-contrast dark theme (#181516 background, #DEDAE3 text) — reduces eye strain
- Large touch targets (48px+) for users with reduced fine motor control
- Gradient accent buttons (Crimson Pink → Deep Violet) for clear CTAs
- Simple, jargon-free language throughout

### 6. **Knowledge Base Domains**
- **Government Schemes:** PMVVY, SCSS, IGNOAPS, Ayushman Bharat, RVY, Annapurna, Railway Concessions, Tax Benefits
- **Medication Guide:** Common elderly medications, dosing, interactions, safety tips
- **Emergency Procedures:** Hardcoded helplines, what to do in health crises
- **Wellness (Future):** Mental health, loneliness, exercise for seniors

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Gemini API key (free tier available) from [Google AI Studio](https://makersuite.google.com/app/apikeys)
- Microphone/speaker for voice I/O

### Installation

1. **Clone the repository:**
```bash
git clone <repo-url>
cd "Voice-Controlled Assistant for the Elderly"
```

2. **Create and activate virtual environment:**
```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment:**
```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

5. **Add knowledge base documents:**
```bash
# Place .txt or .pdf files in the data/ directory
# Examples:
# - data/Medications_Guide.txt
# - data/PMVVY_scheme.txt
# - data/SCSS_scheme.txt
```

6. **Run the application:**
```bash
python app.py
```

The app will start on `http://127.0.0.1:7860`. Open in your browser.

---

## 🏗️ Architecture

### System Design

```
User Input (Text/Voice)
    ↓
[Voice Handler: STT/TTS]
    ↓
[RAG Engine]
    ├─ Emergency Check → [Fast-Path Response]
    ├─ Query Rewriter → [Resolve follow-ups using chat history]
    ├─ Hybrid Retriever:
    │  ├─ Semantic Retrieval (ChromaDB, k=5)
    │  ├─ BM25 Keyword Search (k=5)
    │  └─ Reciprocal Rank Fusion (60% semantic, 40% keyword)
    ├─ Top-4 Chunks (de-duplicated)
    └─ Answer Generation [Gemini 1.5 Flash]
    ↓
[Response + Citations]
    ↓
[TTS Audio Output]
```

### Module Structure

```
core/
├── embeddings.py         # HuggingFace embeddings (all-MiniLM-L6-v2)
├── vector_store.py       # ChromaDB persistent vector store
├── document_loader.py    # Loads .txt and .pdf files from data/
├── chunker.py            # RecursiveCharacterTextSplitter (500-char chunks)
├── retriever.py          # Hybrid retriever (semantic + BM25 + RRF)
├── query_rewriter.py     # Gemini-based query rewriting for follow-ups
├── generator.py          # Answer generation with citations
├── voice_handler.py      # STT & TTS (Google Speech API + gTTS)
└── rag_engine.py         # Orchestration layer
```

### Data Flow

1. **Document Ingestion:**
   - Load .txt, .pdf files from `data/` directory
   - Split into 500-char chunks with 50-char overlap
   - Embed using `all-MiniLM-L6-v2` (384-dim vectors)
   - Store in ChromaDB with metadata (source file)

2. **Query Processing:**
   - Check for emergency keywords → Fast-path or RAG
   - Rewrite query if prior context exists (resolve pronouns)
   - Retrieve top documents using hybrid search
   - Generate response with Gemini 1.5 Flash
   - Append to 6-message sliding window memory

3. **Response Delivery:**
   - Format answer with source citations
   - Convert to speech (gTTS)
   - Include TTS audio in UI response

---

## 📚 Knowledge Base

### How to Add Documents

1. **Create a text file** with scheme/medication details:
```text
# PMVVY Scheme

PMVVY stands for Pradhan Mantri Vaya Vandana Yojana.
It is a pension scheme for senior citizens aged 60+.

Eligibility:
- Age 60+ years
- Indian citizen
- No restrictions on gender

Benefits:
- Guaranteed return 8% per annum
- Pension for 10 years guaranteed
- ...
```

2. **Save to `data/` directory:**
```bash
data/PMVVY_scheme.txt
data/Medications_Guide.txt
data/SCSS_scheme.txt
```

3. **Restart the application** — it will automatically load new documents.

### Document Format Best Practices

- **Clear headings:** Use `#`, `##`, `###` for hierarchy
- **Short sentences:** Elderly users benefit from concise language
- **Avoid jargon:** Explain acronyms on first mention
- **Include examples:** Real-world scenarios are helpful
- **Format lists:** Use bullet points for easy scanning

---

## 🛠️ Technology Stack

| Layer | Technology | Justification |
|-------|-----------|--------------|
| **Orchestration** | LangChain 0.2 | Industry standard, LCEL, EnsembleRetriever |
| **Vector DB** | ChromaDB 0.5 | Local-first, persistent, MMR support, no cloud dependency |
| **Embeddings** | all-MiniLM-L6-v2 | Fast on CPU, free, 384-dim, strong semantic performance |
| **Keyword Search** | BM25 (rank_bm25) | Catches exact scheme/drug names missed by dense vectors |
| **LLM** | Gemini 1.5 Flash | Free API tier, 1M context window, fast, strong instruction-following |
| **STT** | SpeechRecognition | Google Web API, free, supports en-IN locale |
| **TTS** | gTTS | Natural-sounding, configurable speed, supports Indian English (co.in) |
| **UI Framework** | Gradio 4.x | Rapid development, built-in audio I/O, browser-accessible |
| **Document Loaders** | PyPDF + TextLoader | Supports .pdf and .txt knowledge base files |

---

## 💻 Development

### Project Structure

```
Voice-Controlled Assistant for the Elderly/
├── app.py                  # Gradio UI entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Configuration template
├── .gitignore
├── core/
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── document_loader.py
│   ├── chunker.py
│   ├── retriever.py
│   ├── query_rewriter.py
│   ├── generator.py
│   ├── voice_handler.py
│   └── rag_engine.py
├── data/                   # Knowledge base documents
│   ├── Medications_Guide.txt
│   ├── PMVVY_scheme.txt
│   └── SCSS_scheme.txt
├── chroma_db/             # Persistent vector store (auto-created)
└── idea/                  # Original PRD & design documents
    └── extracted_texts.txt
```

### Key Classes & Methods

#### `RAGEngine`
```python
engine = RAGEngine()
engine.initialize_system()  # Load docs, build vector store
answer, sources, docs, is_emergency = engine.process_query("What is PMVVY?")
engine.generator.reset_memory()  # Clear conversation
```

#### `QueryRewriter`
```python
from core.query_rewriter import QueryRewriter
rewriter = QueryRewriter()
rewritten = rewriter.rewrite_query("Tell me more about that", chat_history)
```

#### `VoiceHandler`
```python
from core.voice_handler import VoiceHandler
voice = VoiceHandler()
text = voice.stt("audio.wav")  # Speech → Text
audio_path = voice.tts("Hello", slow=True)  # Text → Speech (audio file)
```

### Running Tests

```bash
# (Tests to be added in v1.1 with RAGAS evaluation framework)
python -m pytest tests/
```

---

## 📊 Performance Targets

| Metric | Target | Current |
|--------|--------|---------|
| RAG Response Latency | < 5 seconds | ~3-4 seconds |
| Emergency Response | < 2 seconds | ~1 second (no retrieval) |
| Vector DB Initialization | < 60 seconds | ~30 seconds (50 docs) |
| STT Latency | < 3 seconds | ~2 seconds (10s audio) |
| Answer Faithfulness | > 85% | TBD (v1.1 RAGAS) |
| Answer Relevancy | > 80% | TBD (v1.1 RAGAS) |

---

## 🔧 Configuration

### Environment Variables (`.env`)

```bash
# Required
GEMINI_API_KEY=your_key_here

# Optional
CHROMA_DB_PATH=./chroma_db
DATA_DIR=./data
LOG_LEVEL=INFO
TTS_SPEED=normal  # 'slow' for slower TTS
LLM_MODEL=gemini-1.5-flash
```

### Modifying RAG Parameters

In `core/retriever.py`:
```python
k_semantic = 5  # Number of semantic results
k_keyword = 5   # Number of BM25 results
weights = [0.6, 0.4]  # [semantic, keyword] importance
```

In `core/generator.py`:
```python
max_memory_turns = 3  # Number of prior turns to retain (6 messages total)
temperature = 0.3    # Lower = more focused, higher = more creative
```

---

## 🚀 Deployment

### Option 1: Local Development
```bash
python app.py
# Access at http://127.0.0.1:7860
```

### Option 2: Production Server (Recommended for wide deployment)
```bash
# Using Gradio with external access
python app.py --server_name 0.0.0.0 --server_port 7860 --share
```

### Option 3: Docker (Coming in v2.0)
```bash
docker build -t eldercare-ai .
docker run -p 7860:7860 -e GEMINI_API_KEY=<key> eldercare-ai
```

---

## 📈 Roadmap

### v1.0 ✅ (March 2026) — MVP Complete
- [x] Hybrid RAG (semantic + BM25)
- [x] Voice I/O (STT + TTS)
- [x] Chat memory (6-message window)
- [x] Query rewriting for follow-ups
- [x] Emergency fast-path detection
- [x] Gradio UI with dark theme
- [x] Citation tracking
- [x] Indian government schemes KB

### v1.1 (Q2 2026) — Evaluation & Optimization
- [ ] RAGAS evaluation metrics (faithfulness, relevancy)
- [ ] Medication reminder via APScheduler
- [ ] RAPTOR hierarchical indexing for large PDFs
- [ ] Performance profiling & optimization

### v1.2 (Q3 2026) — Localization
- [ ] Hindi + Tamil language support
- [ ] Multi-language TTS
- [ ] Regional scheme data by state

### v1.3 (Q4 2026) — Integration
- [ ] WhatsApp integration (Twilio API)
- [ ] Persistent user profiles
- [ ] Caregiver dashboard

### v2.0 (2027) — Advanced Features
- [ ] Fine-tuned embedding model on Indian govt corpus
- [ ] Self-RAG (adaptive retrieval)
- [ ] Mobile app (iOS / Android)

---

## 📝 License & Contributing

This project is built with care for senior citizens in India. Contributions are welcome!

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## ⚠️ Medical Disclaimer

**ElderCare AI provides informational support only.** It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a healthcare provider for medical concerns.

**For emergencies, always call 108 (Ambulance) immediately.**

---

## 🤝 Support & Feedback

- Report bugs: [GitHub Issues](https://github.com/yourrepo/issues)
- Feature requests: [Discussion Board](https://github.com/yourrepo/discussions)
- Email: support@eldercare-ai.example.com

---

## 🙏 Acknowledgments

- Design inspired by [Ronas IT Mobile AI Chatbot](https://dribbble.com/shots/25640525)
- Built with ❤️ for the elderly community of India

---

**ElderCare AI v1.0 — March 2026**  
_Making technology accessible, one voice at a time._
