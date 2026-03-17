# ⚡ ElderCare AI — Session Quick Start Card

**Print this. Keep it visible. Use it every session.**

---

## 🚀 Before You Start (15 minutes)

### 1. Read Lessons
```bash
nvim tasks/lessons.md
# Focus on: Patterns, rules, mistakes to avoid
# Time: 5 min
```

### 2. Check Status
```bash
nvim tasks/todo.md
# What's blocking? What's next?
# Time: 5 min
```

### 3. Verify Nothing Broke
```bash
python test_rag.py -v
# All tests should pass
# Time: 2 min
```

### 4. Test App Manually
```bash
python app.py
# Type: "What is PMVVY?"
# Check: Audio plays, sources shown
# Time: 2 min
```

### 5. Plan Today's Work
```bash
nvim tasks/todo.md
# Add checkboxes for today
# Estimate time
# Time: 1 min
```

**Total setup:** ~15 minutes for highly focused work session

---

## 📋 Decision Tree: Plan or No Plan?

```
Is this task 3+ steps or new concept?
├─ YES → Plan in tasks/todo.md first
├─ NO  → Just fix it
```

---

## 🤖 Decision Tree: Use Subagent?

```
Exploration? Data generation? Research?
├─ YES → Use subagent (keep context clean)
├─ NO  → Do it yourself
```

---

## ✅ Before Marking Task Complete

- [ ] Write test for feature
- [ ] Run test (show passing)
- [ ] Check logs for errors
- [ ] Verify no regressions (`pytest`)
- [ ] Is code elegant for non-trivial change?
- [ ] Would staff engineer approve?

**If YES to all** → Mark checkbox complete

---

## 🔧 Autonomous Bug Fixing

1. **Reproduce locally** (run failing test)
2. **Check logs** (find root cause)
3. **Fix code** (not symptoms)
4. **Add test** (prevent regression)
5. **Verify fix** (run full suite)
6. **Report done** (show evidence)

**Never ask**: "What's this error?" "How do I fix it?" "Should I...?"

---

## 📚 Knowledge Base

### File Structure
```
Voice-Controlled Assistant for the Elderly/
├── core/                  (9 modules, ~810 lines)
├── app.py                (Gradio UI, 405 lines)
├── requirements.txt      (Dependencies)
├── .env.example          (API key template)
├── data/                 (Knowledge base .txt/.pdf)
├── chroma_db/            (Created on first run)
├── tasks/                (Planning & lessons)
└── [docs]                (README, SETUP, CONFIG, etc.)
```

### Size Limits
- Module: Keep < 100 lines
- Function: Keep < 50 lines
- Docstring: Required for all functions

---

## 🎯 Core Principles (Never Compromise)

### 1. Simplicity First
- Minimal code changes
- No side effects
- Clear variable names

### 2. Elderly-First Design
- Fonts 16px+
- WCAG AA contrast
- Voice alternative always
- No jargon

### 3. Hallucination Prevention
- Ground all answers in documents
- Include medical disclaimers
- "I don't know" > fabrication
- Citation on every fact

### 4. Emergency Safety
- < 2 second response
- Clear helpline numbers
- No filtering when emergency keyword detected
- Always callable

---

## 🚨 When to Escalate (Ask User)

- ❌ Conflicting PRD requirements
- ❌ Missing information (what should this do?)
- ❌ Blocked by external (API down, lib missing)
- ❌ Design decision (multiple right answers)
- ❌ Resource constraint (time, compute)

**EVERYTHING ELSE:** Fix autonomously

---

## 📊 Development Mode

| Phase | What | How Long |
|-------|------|----------|
| **Setup** | Read docs, check tests | 15 min |
| **Plan** | Write tasks/todo.md | 5 min |
| **Implement** | Code (verify before done) | ? |
| **Test** | pytest + manual | 5 min |
| **Docs** | Update README if needed | 5 min |
| **Lessons** | Update tasks/lessons.md | 5 min |

---

## 📞 Core Modules at a Glance

| Module | Purpose | Size |
|--------|---------|------|
| `rag_engine.py` | Main orchestration | 70L |
| `query_rewriter.py` | Follow-up resolution | 60L |
| `generator.py` | Answer generation | 100L |
| `retriever.py` | Hybrid search | 35L |
| `vector_store.py` | ChromaDB wrapper | 35L |
| `voice_handler.py` | STT + TTS | 50L |
| `embeddings.py` | HuggingFace | 15L |
| `chunker.py` | Text splitting | 15L |
| `document_loader.py` | Load .txt/.pdf | 25L |

---

## 🔍 Testing Pattern

```python
# Every feature needs:
1. Test case in test_rag.py
   def test_feature_name(self):
       result = do_something()
       assert expected == result

2. Run: python test_rag.py -v

3. Check logs for warnings

4. Verify no regressions: ALL tests pass
```

---

## 📈 Performance Targets (Don't Miss)

| Metric | Target | How to Check |
|--------|--------|-------------|
| RAG response | < 5s | Time query manually |
| Emergency | < 2s | Emergency keyword test |
| DB init | < 60s | Startup log |
| STT | < 3s | Voice input test |
| Answer quality | > 85% | RAGAS (v1.1) |

---

## 💾 Git Workflow (Simple)

```bash
# Before starting feature
git checkout -b feature/description

# After feature complete
git add .
git commit -m "feature: description"
git push

# Tag for release
git tag v1.0.1
git push --tags
```

---

## 🎓 Session Types

### Quick Fix (< 30 min)
- 1 test failure
- Documentation typo
- Simple config change
- Obvious bug fix

**Process:** Fix → Test → Commit

### Medium Feature (1-2 hours)
- New retrieval strategy
- UI component addition
- Knowledge base expansion
- Optimization

**Process:** Plan → Implement → Test → Document

### Major Feature (1+ day)
- v1.1 features
- Architecture changes
- Major refactoring
- New capability

**Process:** Plan → Subagent research? → Implement → Test → Docs → Lessons

---

## 🎯 Your Default Mode

```
START SESSION
  ↓
Read lessons.md (5 min)
  ↓
Check todo.md (5 min)
  ↓
Run tests (pass? ✅)
  ↓
Plan today (write checkboxes)
  ↓
IMPLEMENT
  ├─ Plan complex work first
  ├─ Test before marking done
  ├─ Verify no regressions
  └─ Document as you go
  ↓
COMPLETE
  ├─ Update todo.md checkboxes
  ├─ Update docs/README if needed
  └─ Capture lessons
  ↓
NEXT SESSION
```

---

## 📞 Files to Keep Open

- `tasks/todo.md` — What you're doing
- `tasks/lessons.md` — How to do it better
- `tasks/workflow.md` — Process guidelines
- `README.md` or `DEVELOPER_GUIDE.md` — Reference

---

## ✨ Pro Tips

1. **Slow down on non-obvious work**
   - Ask "is there a more elegant way?"
   - Pause before implementation
   - Review after completion

2. **Test as you develop**
   - Not just at the end
   - One feature at a time
   - Catch issues early

3. **Document immediately**
   - Update README while coding
   - Add lessons while fresh
   - Don't leave docs for later

4. **Use logs effectively**
   - Print timing info
   - Log decision points
   - Check for warnings

5. **Protect elderly users**
   - No fabrication
   - Always include disclaimers
   - Emergency path NEVER skipped
   - Test accessibility

---

## 🔗 Quick Links

- **Home Page:** ElderCare AI v1.0
- **Code:** `core/` + `app.py`
- **Tests:** `test_rag.py`
- **Tasks:** `tasks/todo.md`
- **Lessons:** `tasks/lessons.md`
- **Docs:** `README.md` (overview)
- **Setup:** `SETUP.md` (user guide)
- **Config:** `CONFIG.md` (parameters)
- **Dev:** `DEVELOPER_GUIDE.md` (reference)

---

**Remember:** Plan → Test → Document → Learn

_Built with care for seniors in India_
