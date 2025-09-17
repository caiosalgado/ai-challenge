# Phase 0 Research — AI Market Chat Agent

## Decisions
- Fallback for "current price": Use yfinance `fast_info.last_price` when available; otherwise use last close from `history(period="1d")`. Always state semantics as "(last trade; data may be delayed)" or closest available.
- Week window semantics: Compute exactly the last 7 calendar days. Use system timezone from `TZ` when provided, otherwise UTC. Display label "(last 7 calendar days)".
- Tool error policy: Tool functions raise `ValueError` with concise, user-safe messages (e.g., "Not found", "Insufficient data"). The agent converts these to friendly replies per spec.
- Typos/fuzzy names: Do not implement symbol heuristics; rely on the LLM to infer obvious typos (e.g., "micro solft" → Microsoft). For genuine ambiguity, ask a single crisp clarification.
- Moving averages: Compute simple moving average over closes for windows 7/20/50. If fewer than N closes exist, return a clear limitation.
- Logging: Minimal structured logs for tool calls (name, args hash, latency, ok/err). Never log secrets.

## Rationale
- `fast_info.last_price` offers a near-real-time field when available; fallback to last close is a standard practice with public feeds.
- The spec mandates explicit semantics for "week"; calendar-based windows avoid business-day ambiguity.
- Clear exceptions enable graceful agent messaging without fabricating values.
- Heuristic normalization risks violating the no pre/post-processing rule; the LLM handles intent resolution under ReAct.
- Data sufficiency checks prevent misleading analytics.

## Alternatives Considered
- Heuristic ticker normalization (e.g., auto-adding ".SA" for B3 tickers). Rejected to preserve simplicity and avoid hidden transformations; rely on the model to ask once if needed.
- Complex caching layer. Rejected for simplicity; the app is single-user and latency is dominated by network/LLM.
- Direct OpenAI function calling without LangChain. Rejected per scope; ReAct agent via LangChain is required.

## References
- Streamlit Chat UI (Docs)
- LangChain ReAct agent and AgentExecutor (Docs)
- yfinance API reference (Rana Roussi)
