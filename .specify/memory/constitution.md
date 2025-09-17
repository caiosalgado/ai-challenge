# Market Agent Constitution (simple version)

## Project Objective
A single Streamlit app with a chat interface, using LangChain in the ReAct format (think → act with tools → observe) and yfinance to fetch asset prices and historical data. Delivered with a Dockerfile ready to build and run. (Streamlit Docs)

## Core Principles

### I. Simplicity above all
Fewer layers, fewer "magic".

### II. Pragmatic modularity
Utility functions live in simple Python modules; no "library-first" requirement.

### III. Transparency
The chat shows exactly what the LLM outputs; no post-editing.

## Obligations (Mandatory)

- Interface: use Streamlit chat with `st.chat_message` + `st.chat_input`. Conversation state lives in `st.session_state`. (Streamlit Docs)
- Reasoning & Tools: use LangChain in the ReAct format so the LLM chooses when to act (call a tool) and when to observe (use the result) in the next iteration. (LangChain Docs)
- Market data: use `yfinance` for "current" price and history. Note: providers may have delays; `yfinance` wraps public Yahoo Finance data. (Rana Roussi)
- Delivery: include a Dockerfile for building and running the Streamlit app.
- Text processing prohibitions:
  - It is forbidden to pre-process the user's text before sending it to the LLM.
  - It is forbidden to post-process the LLM's text at any stage.
  - No regex/heuristics/normalizations to "interpret" intent: the LLM decides when and how to use tools (ReAct). (LangChain Docs)

## Minimum Architecture

- App: `app.py` (Streamlit).
- Agent: `agent.py` (configures OpenAI LLM via LangChain and the ReAct loop).
- Tools: `tools/market.py` with thin functions over `yfinance`:
  - `get_quote(ticker)`: tries "last trade" (when available) and states that provider data may be delayed.
  - `get_history(ticker, period|start-end, interval)`: returns a time series.
- Config: `.env` with `OPENAI_API_KEY` and `OPENAI_MODEL`.
- Docker: `Dockerfile` + `requirements.txt`.
- Semantic note displayed in responses:
  - "Current price" = last trade when available.
  - "Week" = last 7 calendar days.
  - Indicate that provider data may be delayed. (Rana Roussi)

## Execution Flow (ReAct)

1) The user sends text in the chat (Streamlit). (Streamlit Docs)
2) The LLM (LangChain Agent) thinks and decides to act by calling a Tool (e.g., `get_quote`). (LangChain Docs)
3) The Tool uses `yfinance` and returns with no post-processing. (Rana Roussi)
4) The LLM observes the result and composes the final answer, which is displayed as-is.
5) No layer outside the LLM alters the textual input/output.

## Quality & Logs

- Essential tests:
  - Simple unit tests for `tools/market.py` (valid/invalid tickers, empty series).
- Minimal observability:
  - Structured logs per Tool call (name, args hash, latency, success/error).
  - Never log secrets.

## Security & Compliance

- OpenAI: use the official API with the key in `OPENAI_API_KEY`.
- Privacy: do not collect user telemetry; only local logs.
- Content: the app is not financial advice; it is informational.
- Data: mention possible delays from Yahoo Finance/`yfinance` in responses. (Rana Roussi)

## Delivery & Run

- Use `uv init` to initialize the project.
- Use `uv add` to add dependencies.
- Use `uv run` to run Python scripts.
- `.env.example` with `OPENAI_API_KEY`, `OPENAI_MODEL`.
- Docker: image that runs `streamlit run app.py`.
- README (≤ 1 page): how to run locally/Docker, environment variables, and limitations (data delay).

## References

- Streamlit (chat) (Streamlit Docs)
- LangChain (Agents/ReAct) (LangChain Docs)
- `yfinance` (market data) (Rana Roussi)
- Note: LangChain's own documentation notes that classic ReAct has been migrating to LangGraph in new projects; here we follow ReAct with LangChain as required by scope. (LangChain)

## Governance

- One feature per branch and keep PRs short.
- PRs must maintain simplicity, meet the Obligations, and not introduce unnecessary extra layers.
- Avoid complex versioning: use SemVer only when breaking Tool APIs.

**Version**: 2.0.0 | **Ratified**: 2025-09-17 (America/São_Paulo) | **Last Amended**: 2025-09-17