# ElderCare AI — Task Management

## Current Session: v1.0 → v1.1 Planning

### Roadmap Items (Prioritized)

#### v1.0 ✅ COMPLETE (March 17, 2026)
- [x] Hybrid RAG system (semantic + BM25)
- [x] Query rewriting for follow-ups
- [x] Voice I/O (STT + TTS)
- [x] Emergency fast-path (18 keywords)
- [x] Conversation memory (6-message window)
- [x] Gradio UI with dark theme
- [x] Citation tracking
- [x] Government schemes KB
- [x] Comprehensive documentation

---

#### v1.1 (Q2 2026) — Evaluation & Optimization
**Goal:** Measure RAG quality, optimize pipeline, add reminders

##### Evaluation Framework
- [ ] Install RAGAS library
- [ ] Create evaluation dataset (50+ queries with ground truth)
- [ ] Implement faithfulness scorer
- [ ] Implement relevancy scorer
- [ ] Generate baseline metrics report
- [ ] Identify weak retrieval cases

**Testing Checklist:**
- [ ] Write evaluation tests
- [ ] Run against medication queries
- [ ] Run against government scheme queries
- [ ] Document gaps

##### Performance Optimization
- [ ] Profile inference latency (identify bottlenecks)
- [ ] Benchmark vector similarity search
- [ ] Optimize chunk retrieval (k-value tuning)
- [ ] Test with larger knowledge base (500+ documents)
- [ ] Measure memory consumption

**Testing:** Confirm < 5s latency on 95% of queries

##### Medication Reminders
- [ ] Install APScheduler
- [ ] Design reminder database schema
- [ ] Build pill scheduler interface
- [ ] Implement notification system (email/SMS?)
- [ ] Test reminder accuracy

**Testing:** Schedule 3 reminders, verify on-time delivery

##### Knowledge Base Improvements
- [ ] RAPTOR hierarchical indexing for large PDFs
- [ ] Auto-summarization for long documents
- [ ] Multi-document entity linking (cross-scheme references)
- [ ] Update README with new advanced features

**Testing:** Verify RAPTOR doesn't break existing queries

---

#### v1.2 (Q3 2026) — Localization
**Goal:** Support Hindi, Tamil, regional schemes

- [ ] Add language selection UI
- [ ] Integrate multilingual TTS (HinglishTTS?)
- [ ] Translate government schemes by region
- [ ] Add state-specific benefit info
- [ ] Multi-language documentation

**Testing:** Test Hindi voice I/O with sample queries

---

#### v1.3 (Q4 2026) — Integration
**Goal:** WhatsApp, Caregiver Dashboard, Persistence

- [ ] WhatsApp integration (Twilio)
- [ ] User profile persistence
- [ ] Caregiver dashboard
- [ ] Medication adherence tracking

---

#### v2.0 (2027) — Advanced AI
**Goal:** Fine-tuning, Self-RAG, Mobile

- [ ] Fine-tuned embedding on Indian govt corpus
- [ ] Self-RAG (adaptive retrieval confidence)
- [ ] Mobile app (iOS/Android)
- [ ] Open-source release

---

## Implementation Plan (v1.1)

### Phase 1: Evaluation (Week 1-2)
1. Set up RAGAS evaluation
2. Create test dataset
3. Generate baseline metrics

**Success:** Baseline report showing faithfulness & relevancy scores

### Phase 2: Optimization (Week 2-3)
1. Profile existing pipeline
2. Tune retrieval parameters
3. Test at scale

**Success:** Latency < 5s on 95% of queries, 10% improvement in metrics

### Phase 3: Medication Reminders (Week 3-4)
1. Design reminder system
2. Build UI components
3. Deploy & test

**Success:** Reminders delivered on schedule

### Phase 4: Documentation (End of sprint)
1. Update README with new features
2. Add v1.1 release notes
3. Create migration guide

---

## Testing Strategy

Before marking ANY task complete:
1. ✅ Write test case
2. ✅ Run test (show passing)
3. ✅ Check logs for errors
4. ✅ Verify no regressions

---

## Known Issues / Technical Debt

### Current (v1.0)
- No offline support (requires internet for Gemini + STT)
- No RAGAS evaluation metrics yet
- No medication reminders
- Limited to English/Indian English

### Planned for v1.1
- Evaluation metrics
- Performance optimization
- Medication reminders

### Accepted Tradeoffs (v1.0)
- Free tier API (15 RPM limit) — acceptable for elderly users
- CPU-only (no GPU) — good for accessibility
- Local knowledge base only — better for privacy

---

## Session Notes

**Started:** March 17, 2026  
**v1.0 Completion:** ✅ All PRD features implemented  
**Next:** Begin v1.1 evaluation framework  

---

## Review & Lessons

See `tasks/lessons.md` for accumulated corrections and patterns learned.
