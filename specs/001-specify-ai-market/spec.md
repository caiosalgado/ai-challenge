# Feature Specification: AI Market Chat Agent

**Feature Branch**: `001-specify-ai-market`  
**Created**: 2025-09-17  
**Status**: Draft  
**Input**: User description: "/specify AI Market Chat Agent — a conversational app that answers natural-language questions about market data (current price, recent history, simple metrics) and enforces explicit semantics (what “current price” means, what “week” means, and potential provider delays). The product focuses on looking up and understanding market numbers — it does not place trades or provide financial advice. Personas include Curious investor, Busy analyst, Internal QA. Scope includes current price as last trade when available, period history using 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, simple metrics: % change; moving averages (7/20/50); “Week” means the last 7 calendar days and must be stated; clarifying questions only when truly necessary; clear error messages; out of scope trading, portfolios, alerts, advice, complex charting, multi-provider aggregation. Model-mediated only; no guessing beyond obvious intent; clarifying question only if progress impossible; input/output integrity; failure behavior: if the model returns nothing after up to 4 total attempts, show friendly unavailability; semantics: current price = last trade; week = last 7 calendar days; data may be delayed; not financial advice note when appropriate. Functional requirements: current price, history & periods, 7-day window semantics, simple metrics (percent change and moving averages 7/20/50) with insufficient data handling, errors & ambiguity handling, transparency (explain calculation briefly on request). Non-functional: clarity, responsiveness, reliability, privacy, accessibility. Ambiguity & typos policy: obvious typos/fuzzy names resolved; genuine ambiguity ask exactly one crisp question. Response style: first sentence direct numeric answer (prices two decimals; percentages one decimal when suitable); second sentence brief follow-up question encouraged and should appear in most responses; short parentheses for semantics when required; few-shot style examples provided; acceptance criteria listed; success metrics defined; risks & limitations stated; glossary included."

## Execution Flow (main)
```
1. Parse user description from Input
   → If empty: ERROR "No feature description provided"
2. Extract key concepts from description
   → Identify: actors, actions, data, constraints
3. For each unclear aspect:
   → Mark with [NEEDS CLARIFICATION: specific question]
4. Fill User Scenarios & Testing section
   → If no clear user flow: ERROR "Cannot determine user scenarios"
5. Generate Functional Requirements
   → Each requirement must be testable
   → Mark ambiguous requirements
6. Identify Key Entities (if data involved)
7. Run Review Checklist
   → If any [NEEDS CLARIFICATION]: WARN "Spec has uncertainties"
   → If implementation details found: ERROR "Remove tech details"
8. Return: SUCCESS (spec ready for planning)
```

---

## ⚡ Quick Guidelines
- ✅ Focus on WHAT users need and WHY
- ❌ Avoid HOW to implement (no tech stack, APIs, code structure)
- 👥 Written for business stakeholders, not developers

### Section Requirements
- **Mandatory sections**: Must be completed for every feature
- **Optional sections**: Include only when relevant to the feature
- When a section doesn't apply, remove it entirely (don't leave as "N/A")

### For AI Generation
When creating this spec from a user prompt:
1. **Mark all ambiguities**: Use [NEEDS CLARIFICATION: specific question] for any assumption you'd need to make
2. **Don't guess**: If the prompt doesn't specify something (e.g., "login system" without auth method), mark it
3. **Think like a tester**: Every vague requirement should fail the "testable and unambiguous" checklist item
4. **Common underspecified areas**:
   - User types and permissions
   - Data retention/deletion policies  
   - Performance targets and scale
   - Error handling behaviors
   - Integration requirements
   - Security/compliance needs

---

## User Scenarios & Testing (mandatory)

### Primary User Story
A user opens a single conversational interface to look up and understand market numbers. They ask natural-language questions like "What’s Apple’s current stock price?", "Show me PETR4 over the last 7 days", or "What’s the 20-day moving average for micro solft?". The assistant returns concise numeric answers in a consistent style: first sentence = direct numeric answer, second sentence = brief follow‑up question. Semantics are explicit (e.g., "last trade", "last 7 calendar days"), data delays are noted succinctly, and messages are informational only (not financial advice).

### Acceptance Scenarios
1. **Given** a valid asset like Apple (AAPL) with market data available, **When** the user asks for the current price, **Then** the response states the price as the last trade with two decimals and a brief follow‑up question, optionally noting data may be delayed.
2. **Given** a valid Brazilian ticker like PETR4, **When** the user asks for prices over "the last week", **Then** the system summarizes daily values over the last 7 calendar days, labels it as such, and includes a one-line take indicating whether the asset is up or down over the period.
3. **Given** Tesla (TSLA) with a known prior close, **When** the user asks for percentage change vs yesterday, **Then** the answer returns a single percentage with one decimal when suitable, in the required style.
4. **Given** a fuzzy name like "micro solft", **When** the user asks for a 20-day moving average, **Then** the system infers Microsoft (MSFT) and returns the 20-day moving average if at least 20 closes exist; otherwise it states the limitation clearly.
5. **Given** an invalid or unknown symbol (e.g., "ZZZQQQ"), **When** the user requests data, **Then** the system replies with a friendly "not found" message without fabricating values.
6. **Given** provider unavailability or timeouts, **When** a query is made, **Then** the system replies "couldn’t retrieve data now" and avoids partial or misleading output.
7. **Given** a query missing essentials (e.g., "Show me the last 5 closes" with no asset), **When** the system cannot proceed, **Then** it asks exactly one crisp clarification question.
8. **Given** a user asks "How did you compute that?", **When** the assistant responds, **Then** it explains the calculation in 1–2 sentences without code.
9. **Given** repeated model silence, **When** up to 4 attempts yield no response, **Then** a friendly unavailability message is shown.

### Edge Cases
- Obvious typos in asset names (e.g., "Aplpe", "micro solft") are resolved to well‑known assets without asking.
- Genuine ambiguity (multiple assets, missing period where essential) triggers exactly one crisp clarification.
- Insufficient history for moving averages (e.g., fewer than N closes) results in a clear limitation message.
- Markets with different trading calendars and delayed data are handled with succinct delay notes when pertinent.
- Data currency and splits/dividends are out of scope unless directly affecting stated metrics; no advice is given.

## Requirements (mandatory)

### Functional Requirements
- **FR-001 Current price**: System MUST answer "current price" as the latest available last trade for the requested asset, formatted with two decimals, and include a brief follow‑up question. If last trade isn’t available, the system MUST state the closest available semantics (e.g., last close) without fabricating data. [NEEDS CLARIFICATION: fallback hierarchy when last trade unavailable]
- **FR-002 Period history**: System MUST return compact daily summaries for supported periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, and include a one‑line take indicating up/down over the requested period.
- **FR-003 7‑day window semantics**: When users say "week" or "last week" without dates, System MUST compute exactly the last 7 calendar days and state it explicitly as "(last 7 calendar days)".
- **FR-004 Simple metrics**: System MUST compute percentage change over user‑specified baselines and moving averages for windows 7/20/50 based on closing prices; when insufficient data exists, the limitation MUST be stated.
- **FR-005 Errors & ambiguity**: Unknown symbols MUST yield a friendly "not found" message; missing essentials MUST trigger exactly one crisp clarification question; provider issues MUST yield "couldn’t retrieve data now" without partial values.
- **FR-006 Transparency on request**: Upon request, System MUST explain the calculation in 1–2 sentences (no code), describing the data used and the formula at a high level.
- **FR-007 Typos & fuzzy names**: System MUST infer obvious typos/fuzzy names to well‑known assets (e.g., "micro solft" → Microsoft/MSFT) without asking; genuine ambiguity MUST trigger one clarification.
- **FR-008 Style adherence**: Responses MUST follow the few‑shot style: first sentence is a direct numeric answer (prices: two decimals; percentages: one decimal when suitable), second sentence is a brief follow‑up question in most responses; semantics appear in short parentheses where required (e.g., "(last trade; data may be delayed)").
- **FR-009 Semantics**: "Current price" MUST be treated as last trade when available; "Week" MUST mean last 7 calendar days; data delay caveats MUST be noted succinctly when pertinent; responses are informational only and not financial advice (short note only when appropriate).
- **FR-010 Model‑mediated operation**: The assistant MUST decide if/when/how to call tools and MUST avoid unnecessary clarifications; no pre‑processing of user input or post‑processing of model output beyond formatting dictated by the style rules.
- **FR-011 Input/output integrity**: What the model returns is displayed verbatim; no hidden transformations. On repeated model silence (up to 4 attempts), a friendly unavailability message MUST be shown.

### Key Entities (include if feature involves data)
- **Asset**: The financial instrument (e.g., stock, crypto); attributes include commonly used name, canonical symbol/ticker, exchange/market identifier, and currency context.
- **User Query**: Natural‑language request; includes raw text, inferred intent (price lookup, period history, percent change, moving average), target asset, and any period/window parameters.
- **Time Window**: Resolved interval derived from user input (e.g., last 7 calendar days, 1mo) with explicit calendar semantics.
- **Price Point**: A timestamped price value with price type (last trade, close), currency, and provider delay metadata.
- **Series Summary**: Compact daily list or summary statistics for a period, including start/end prices and directional take (up/down over the period).
- **Metric**: Computed value such as percentage change or moving average with window size and data sufficiency status.
- **Response**: Two‑sentence output following the few‑shot style, optionally including short parenthetical semantics and brief follow‑up question.
- **Error**: Standardized user‑facing messages for not found, clarification required, provider failure, and unavailability after repeated silence.

---

## Review & Acceptance Checklist
*GATE: Automated checks run during main() execution*

### Content Quality
- [ ] No implementation details (languages, frameworks, APIs)
- [ ] Focused on user value and business needs
- [ ] Written for non-technical stakeholders
- [ ] All mandatory sections completed

### Requirement Completeness
- [ ] No [NEEDS CLARIFICATION] markers remain
- [ ] Requirements are testable and unambiguous  
- [ ] Success criteria are measurable
- [ ] Scope is clearly bounded
- [ ] Dependencies and assumptions identified

### Feature‑Specific Acceptance
- [ ] "Current price" answers mention last trade when applicable
- [ ] "Week" answers explicitly state "last 7 calendar days"
- [ ] Period history returns a compact summary and one‑line take
- [ ] Moving averages compute correctly or state why not possible
- [ ] Invalid symbols yield a friendly "not found" message
- [ ] Clarifying questions appear only when essential (exactly one)
- [ ] Repeated model silence triggers friendly unavailability after up to 4 attempts
- [ ] No pre/post‑processing of user/model text beyond specified formatting
- [ ] Responses match the few‑shot style (numeric first sentence; brief follow‑up)

---

## Execution Status
*Updated by main() during processing*

- [ ] User description parsed
- [ ] Key concepts extracted
- [ ] Ambiguities marked
- [ ] User scenarios defined
- [ ] Requirements generated
- [ ] Entities identified
- [ ] Review checklist passed

---


