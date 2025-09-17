# Tasks: AI Market Chat Agent

**Input**: Design documents from `/specs/001-specify-ai-market/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests
   → Core: tools, agent, app
   → Integration: logging, Docker, env
   → Polish: unit tests, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Phase 3.1: Setup
- [x] T001 Initialize project with `uv init` (repo root)
- [x] T002 Add dependencies with `uv add` (Streamlit, LangChain, langchain-openai, yfinance, pandas, python-dotenv)
- [ ] T003 Create `.env.example` with `OPENAI_API_KEY`, `OPENAI_MODEL_ID`, `TZ`
- [x] T004 [P] Scaffold files: `app.py`, `agent.py`, `tools/market.py`, `prompts/system_style.txt`
- [x] T005 [P] Create `Dockerfile` and `README.md` (≤1 page)

## Phase 3.2: Tests First (TDD)
- [ ] T006 [P] Unit test invalid ticker in `tests/unit/test_market_tools.py`
- [ ] T007 [P] Unit test insufficient MA window in `tests/unit/test_market_tools.py`
- [ ] T008 [P] Unit test 7-day window returns ≤7 rows in `tests/unit/test_market_tools.py`

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [x] T009 Implement `tools/market.py` with functions from contracts
- [x] T010 Implement `agent.py` (LangChain ReAct + tools)
- [x] T011 Implement `app.py` (Streamlit chat; render verbatim)
- [x] T012 Add minimal structured logging (tool calls) without secrets
- [x] T013 Add `prompts/system_style.txt` with style rules + few-shots

## Phase 3.4: Integration & Ops
- [x] T014 Add `.env` handling via `python-dotenv`
- [x] T015 `uv run streamlit run app.py` quick validation
- [x] T016 Build Docker image and run container exposing 8501

## Phase 3.5: Polish
- [ ] T017 [P] Expand unit tests for pct change and moving averages
- [x] T018 [P] Update `README.md` with run and Docker instructions
- [x] T019 Verify acceptance criteria (style, "last trade", "last 7 calendar days")

## Dependencies
- Setup (T001–T005) before Tests (T006–T008)
- Tests (T006–T008) before Core (T009–T013)
- Core before Integration (T014–T016)
- Integration before Polish (T017–T019)

## Parallel Example
```
# Launch these in parallel after setup:
T006, T007, T008
```

## Validation Checklist
- [ ] All contracts have corresponding implementation tasks
- [ ] All entities are represented in tools/agent/app
- [ ] Tests come before implementation
- [ ] Parallel tasks are independent
- [ ] Each task specifies exact file path or command
