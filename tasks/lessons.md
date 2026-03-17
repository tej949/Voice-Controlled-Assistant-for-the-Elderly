# Development Lessons & Patterns

## Session Log: March 17, 2026 (v1.0 Completion)

### What Went Well ✅

1. **Comprehensive Requirements Understanding**
   - Read full PRD upfront
   - Understood design system completely
   - Identified all 18 emergency keywords
   - Rule: Always read complete specs before building

2. **Query Rewriting Innovation**
   - Identified gap in follow-up resolution
   - Implemented QueryRewriter module proactively
   - Integrated with generator for seamless UX
   - Rule: Watch for user experience gaps that LLMs can solve

3. **Design Token Documentation**
   - Used design document to extract exact color values
   - Applied WCAG AAA standards for elderly users
   - Created reusable token constants
   - Rule: Design specs > ad-hoc styling

4. **Emergency Safety First**
   - Prioritized emergency path implementation
   - Tested independently before integration
   - Added clear helpline numbers
   - Rule: Safety-critical features need extra validation

5. **Multi-Layer Documentation**
   - README for overview
   - SETUP.md for users
   - CONFIG.md for parameters
   - DEVELOPER_GUIDE.md for engineers
   - IMPLEMENTATION.md for completeness
   - Rule: Different audiences need different docs

### Patterns to Replicate 📋

1. **Plan Before Code**
   - Could have saved 10% time with written plan first
   - Rule: For v1.1+, write detailed plan before implementation
   - Format: tasks/todo.md with checkboxes

2. **Modular Architecture**
   - Each core/ module has single responsibility
   - Easy to test and replace
   - Rule: Keep modules <100 lines for clarity

3. **Test Coverage First**
   - Started with basic tests
   - Expanded as features added
   - Rule: Write test before adding feature

4. **Clear Error Messages**
   - All RAG components handle exceptions
   - User-friendly fallback messages
   - Rule: Every try/except needs good error text

### Mistakes to Avoid 🚫

1. **Almost Made:** Hardcoding emergency keywords
   - Would have created maintenance burden
   - Instead: Centralized list in rag_engine.py
   - Rule: Lists belong in constants, not scattered in code

2. **Almost Made:** Using pure white for text
   - Would have failed accessibility on dark theme
   - Fixed: Use #DEDAE3 (Ghost White) for contrast
   - Rule: Check WCAG contrast ratios early

3. **Almost Made:** Storing chat history persistently
   - Would violate privacy (elderly users shouldn't be tracked)
   - Instead: Session-scoped only
   - Rule: PRD has privacy requirements — read them first

### Code Quality Standards 🏆

For ElderCare AI (Elderly-First Project):

1. **Accessibility First**
   - All fonts 16px+
   - All colors WCAG AA minimum
   - Voice alternative always available
   - Rule: Accessibility is not optional

2. **Error Handling**
   - No silent failures
   - Graceful fallbacks (text → voice, online → cached)
   - Clear error messages in user language
   - Rule: "Sorry, I don't know" > fabricated answer

3. **Documentation Density**
   - Every function has docstring
   - Every config has explanation
   - Every parameter has range/default
   - Rule: Future developers (including yourself) need clarity

4. **Testing Discipline**
   - Run tests before committing changes
   - Test includes user-facing behavior
   - Verify no regressions
   - Rule: One test failure = stop and fix immediately

### Performance Rules 📊

- RAG response: Target < 5 seconds
- Emergency response: Target < 2 seconds (critical)
- Database init: Target < 60 seconds
- STT latency: Target < 3 seconds

**How to Monitor:**
- Add timing logs to RAGEngine
- Use Python `timeit` for micro-benchmarks
- Profile with `cProfile` if > 5s detected

### v1.1 Preparation 🔮

**Before starting v1.1 work:**
1. [ ] Review this lessons file
2. [ ] Check tasks/todo.md for current state
3. [ ] Run existing test suite
4. [ ] Verify no regressions from v1.0
5. [ ] Create v1.1 branch

**Lessons from v1.0 to apply in v1.1:**
- Write evaluation plan upfront
- Use subagents for data generation
- Verify metrics match PRD targets
- Document all configuration changes
- Ask "is this elegant?" before implementing

### Code Review Checklist ✓

Before marking a feature complete, ask:

1. **Correctness**
   - [ ] Does it do what it claims?
   - [ ] Are edge cases handled?
   - [ ] Does it match PRD?

2. **Quality**
   - [ ] Code is readable (no magic numbers)
   - [ ] Error handling is explicit
   - [ ] No redundant/dead code
   - [ ] Functions < 50 lines

3. **Testing**
   - [ ] Unit tests exist
   - [ ] Integration tests exist
   - [ ] Edge cases tested
   - [ ] All tests pass

4. **Documentation**
   - [ ] Docstrings complete
   - [ ] README updated if needed
   - [ ] Configuration documented
   - [ ] Examples provided

5. **Safety (Elderly Users)**
   - [ ] No misleading information
   - [ ] Disclaimers included
   - [ ] Fallbacks work
   - [ ] Emergency path functional

---

## Technique Inventory

### When to use Subagents 🤖

**Good Uses:**
- Data generation (evaluation queries)
- Research (competing approaches)
- Code analysis (finding patterns)
- Parallel exploration (multiple approaches)

**Bad Uses:**
- Simple file edits
- Obvious bug fixes
- Single-module implementations

### When to Plan in words (Tasks)

**Write plan for:**
- > 3 files being modified
- Architectural decisions
- Performance-critical code
- Safety-related features
- Anything with $ cost (API calls)

**Don't need plan for:**
- Simple bug fixes
- Documentation updates
- Adding test cases
- Single obvious changes

### When to Ask for Clarification

Never ask for clarification about:
- ✅ What the PRD says (read it)
- ✅ How to debug (try fixing first)
- ✅ Code patterns (check existing modules)

Do ask clarification on:
- ❓ User preferences (design choices)
- ❓ Conflicting requirements (prioritization)
- ❓ External constraints (API limits, hardware)

---

## Metrics to Track

### Code Health
- Total lines of core code: ~810
- Test coverage: % of code with tests
- Documentation completeness: 100% (v1.0)

### User Experience
- RAG latency: < 5s (target)
- Emergency response: < 2s (target)
- Answer faithfulness: > 85% (planned for v1.1)

### Development Velocity
- v1.0: Completed in 1 session
- v1.1: Target 2-week sprint
- v1.2: Target 2-week sprint

---

## Session Artifacts

Created during v1.0:
- ✅ 9 core modules (810 lines)
- ✅ Updated app.py (405 lines)
- ✅ Enhanced test suite (120 lines)
- ✅ 5 documentation files
- ✅ Configuration guide
- ✅ Setup instructions
- ✅ Implementation checklist

Total: ~2000 lines of code + documentation for production-ready MVP

---

## Next Session Checklist

Before starting v1.1:
1. [ ] Review this lessons file
2. [ ] Check all v1.0 tests pass
3. [ ] Run app.py, verify UI works
4. [ ] Read latest PRD updates (if any)
5. [ ] Check RAGAS library availability
6. [ ] Plan evaluation dataset structure

**Estimated Time to v1.1 start:** 30 minutes
