# ElderCare AI — Development Workflow Principles

## Applied from `idea/workflow_orchestration.md`

### 1. Plan Mode Default ✅

**Rule:** Enter plan mode for ANY non-trivial task (3+ steps or architectural decisions)

**How to Use:**
- Write detailed spec in `tasks/todo.md` BEFORE coding
- Break into checkboxes
- Verify plan matches PRD requirements
- Avoid starting implementation without written plan

**v1.1 Example:**
```
EVALUATION FRAMEWORK (v1.1)
- [ ] Install RAGAS library (1 file)
- [ ] Create evaluation dataset (script: eval_dataset.py)
- [ ] Implement faithfulness scorer (1 module)
- [ ] Document metrics
=> 4+ tasks = requires written plan
```

**If Something Goes Wrong:**
1. STOP immediately
2. Review plan in tasks/todo.md
3. Identify where assumptions broke
4. Update lessons.md with pattern
5. Re-plan before continuing

---

### 2. Subagent Strategy 🤖

**Rule:** Use subagents liberally to keep context clean

**When to Delegate to Subagent:**
- Generating test data (100+ queries for evaluation)
- Research tasks (comparing embedding models)
- Parallel exploration (should we use RAPTOR or Chroma?)
- Code refactoring at scale (finding all BM25 calls)

**When NOT to use:**
- Simple edits (< 5 lines)
- Obvious fixes (test failure diagnosis)
- Single module additions

**v1.1 Plan:**
```
MEDICATION REMINDER SYSTEM (Week 3-4)
Could use subagent to:
1. Research APScheduler alternatives
2. Design database schema (SQLite?)
3. Generate 50 medication test cases
4. Compare notification integrations (email vs SMS)

Main context: Implementation only (faster delivery)
```

---

### 3. Self-Improvement Loop 📚

**Rule:** After ANY correction from user → update lessons.md with pattern

**Workflow:**
1. User corrects something
2. Fix code immediately
3. Write rule in `tasks/lessons.md`
4. Format: "Mistake: X | Fix: Y | Rule: Z | Test: When"
5. Future sessions: Review lessons at start

**Example (from v1.0):**
```markdown
Mistake: Almost hardcoded emergency keywords in 3 places
Fix: Created EMERGENCY_KEYWORDS constant list in rag_engine.py
Rule: Configuration values belong in constants, not scattered
Test: Grep for duplicates before committing
```

**Session Review (Before v1.1):**
- Read `tasks/lessons.md` first
- Identify patterns relevant to new work
- Apply lessons upfront (prevent repeats)

---

### 4. Verification Before Done ✅

**Rule:** Never mark a task complete without proving it works

**Verification Checklist:**
- [ ] Write test case for feature
- [ ] Run test (show passing output)
- [ ] Check logs for errors
- [ ] Verify no regressions (run full test suite)
- [ ] Ask: "Would a staff engineer approve this?"

**Example (v1.1 RAGAS Integration):**
```python
# WRONG ❌
- [ ] Install RAGAS
- [ ] Create evaluation.py
(Just marking done without testing)

# RIGHT ✅
- [ ] Install RAGAS
  Test: pip show ragas (show version)
- [ ] Create evaluation.py
  Test: python evaluate.py --test-mode (show metrics)
- [ ] Verify no regressions
  Test: python test_rag.py (show all pass)
- [ ] Document results
  Test: README updated with baseline metrics
```

---

### 5. Demand Elegance (Balanced) 💎

**Rule:** For non-trivial changes, pause and ask "is there a more elegant way?"

**When to Apply:**
- Adding major feature (v1.1)
- Refactoring existing code
- Fixing recurring bugs
- Designing new API

**When to Skip:**
- Obvious one-liner fixes
- Documentation typos
- Third-party library issues
- Time-critical hotfixes

**v1.1 Example:**
```
MEDICATION REMINDERS (Week 3-4)

Bad way: Store reminders in JSON file
- No transactions
- Concurrent access issues
- Can't query by user

Better way: SQLite database
- Simple (no server)
- ACID transactions
- Queryable schema
- Backed up locally

Best way: Evaluate SQLite vs in-memory + file backup
            Choose based on concurrency needs

=> Ask: "What real problem am I solving?"
```

**After Implementation:**
- Pause and review: "Knowing what I know now..."
- Can any 10-line section become 2 lines?
- Any function doing 2 jobs?
- Any config that should be data?

---

### 6. Autonomous Bug Fixing 🔧

**Rule:** When given a bug report → JUST FIX IT (don't ask for hand-holding)

**Workflow:**
1. Receive bug report
2. Reproduce locally (run tests)
3. Check logs → diagnose root cause
4. Fix in code (not symptoms, causes)
5. Add regression test
6. Verify fix works
7. Report done (with evidence)

**Example (Hypothetical v1.1 Bug):**
```
BUG REPORT: "Emergency keywords not triggering for 'Emergency help'"

My Action (NOT asking user):
1. Test: python -c "
   from core.rag_engine import EMERGENCY_KEYWORDS
   print('help' in EMERGENCY_KEYWORDS)  # True
   print('emergency help' in EMERGENCY_KEYWORDS)  # False - AH!
   "
   
2. Root Cause: Substring matching, not word boundaries
   "help" in "help me" works, but "emergency help" needs check for both

3. Fix: Update emergency detector to check individual words
   ```python
   query_words = query.lower().split()
   for kw in EMERGENCY_KEYWORDS:
       if kw in query_words:
           return True
   ```

4. Test: Add regression test
   ```python
   def test_emergency_keyword_variants(self):
       assert "emergency help" triggers emergency
       assert "I need emergency help" triggers emergency
       assert "please emergency help me" triggers emergency
   ```

5. Report: "Fixed. Bug was substring matching. 
   Updated word-boundary check. Added 3 regression tests."
```

**Never do:**
- ❌ "What does this error mean?" (check logs yourself)
- ❌ "Should I fix X or Y?" (fix the root cause)
- ❌ "Do I need to update tests?" (yes, always)

---

### 7. Task Management System 📋

**Core Process (All v1.1+ Work):**

1. **Plan First**
   - Write plan to `tasks/todo.md`
   - Create checkboxes for each item
   - Verify alignment with PRD
   - Estimate time for each

2. **Verify Plan**
   - Read it aloud (catch gaps)
   - Ask: "Can this be done in the time?"
   - Check dependencies
   - Update PRD section if needed

3. **Track Progress**
   - Mark items complete as you go
   - Use `[x]` in checkbox
   - Don't batch completions
   - Update todo.md every session

4. **Explain Changes**
   - High-level summary after each major task
   - Point to modified files
   - Show test results

5. **Document Results**
   - Add to `CHANGELOG.md` (new for v1.1)
   - Update README if user-facing
   - Add examples to DEVELOPER_GUIDE.md if technical

6. **Capture Lessons**
   - Update `tasks/lessons.md` after corrections
   - Write rules for yourself
   - Prevent same mistake twice

---

### 8. Core Principles for ElderCare AI 🎯

#### Principle 1: Simplicity First
- Make every change as simple as possible
- Minimal code impact
- No side effects
- Easy for future devs to understand

**Applied to ElderCare:**
- Keep core modules < 100 lines
- One responsibility per class
- Clear variable names
- Comments only for WHY, not WHAT

#### Principle 2: No Laziness
- Find root causes, not symptoms
- Senior developer standards
- Verify everything works
- Leave code better than you found it

**Applied to ElderCare:**
- If emergency path is slow, profile it (don't just accept)
- If tests fail, fix the bug (don't skip the test)
- If docs are unclear, rewrite them
- If a module is messy, refactor it

#### Principle 3: Minimal Impact
- Only touch what's necessary
- No new bugs from changes
- Backward compatibility where possible
- Document what changes

**Applied to ElderCare:**
- Update one core module, verify all tests pass
- New feature shouldn't break existing queries
- Configuration changes in `CONFIG.md` only
- Version constraints in `requirements.txt`

---

## Decision Tree: When to Plan

```
Is this task non-trivial? (3+ steps or new concept)
    ├─ YES → Write plan in tasks/todo.md
    │         Check it's reasonable
    │         Then implement
    │
    └─ NO  → Just fix it
             (simple typo, mode doc, test case)
```

---

## Decision Tree: When to use Subagent

```
Does this involve exploration or data generation?
    ├─ YES → Use subagent
    │         (research, generate eval dataset, compare approaches)
    │
    └─ NO  → Do it yourself
             (implementation, basic debugging)

Is this blocking critical path?
    ├─ YES → Do it yourself (faster than subagent orchestration)
    │
    └─ NO  → Consider subagent (keep context clean)
```

---

## Session Startup Checklist ✓

Whenever starting work on ElderCare AI:

1. [ ] Read `tasks/lessons.md` (5 min)
   - Refresh on patterns learned
   - Check for relevant rules

2. [ ] Review `tasks/todo.md` (5 min)
   - Understand current state
   - See what's blocked

3. [ ] Run test suite (2 min)
   ```bash
   python test_rag.py -v
   ```
   - Verify v1.0 still works
   - No regressions

4. [ ] Test app manually (2 min)
   ```bash
   python app.py
   # Open http://127.0.0.1:7860
   # Try: "What is PMVVY?"
   # Check: Audio plays, sources shown
   ```

5. [ ] Read relevant PRD section (5 min)
   - Confirm understanding
   - Check for updates

6. [ ] Plan for session (5 min)
   - Update todo.md
   - Break work into checkboxes
   - Estimate time

**Total:** ~20 minutes setup for highly focused session

---

## When Quality Matters Most

**Critical (Must Be Perfect):**
1. Emergency response code
2. Medical disclaimers
3. Citation generation
4. Error messages for elderly users

**Important (High Standards):**
1. Query rewriting logic
2. Memory management
3. RAG retrieval
4. Documentation

**Standard (Good Enough):**
1. UI styling
2. Internal utilities
3. Configuration helpers
4. Logging

**Does NOT need perfection:**
1. Comments (if code is clear)
2. Log formatting
3. Test file organization
4. Temporary scripts

---

## Escalation Rules 🚨

If you encounter ANY of these, STOP and ask user:
- Conflicting requirements (PRD vs reality)
- Missing information (what should this do?)
- Blocked by external (API down, library missing)
- Design decision (multiple right answers)
- Resource constraint (time, compute)

**Everything else:** Fix autonomously

---

## Summary: Your Operating Mode

1. **Plan non-trivial work** in tasks/todo.md
2. **Use subagents** for exploration and data generation
3. **Test everything** before marking done
4. **Ask for elegance** on major changes
5. **Fix bugs autonomously** (don't ask how)
6. **Document lessons** after corrections
7. **Keep code simple** and minimal impact
8. **Review workflow** at session start

**Your default:** Autonomous, planned, verified, documented

**Only escalate when:** Conflicting requirements or blocked
