## AI Market Chat Agent

Conversational app that answers natural-language questions about market data (current price, recent history, simple metrics) with explicit semantics.

### Requirements
- Python 3.12+
- `OPENAI_API_KEY` and `OPENAI_MODEL_ID` in environment (or `.env`)
- Optional: `TZ` (e.g., `America/Toronto`)

### Local Run (uv)
1) Install dependencies:
```bash
uv sync
```
2) Create `.env` (or export env vars):
```bash
cp .env.example .env  # if you created one
```
3) Start app:
```bash
uv run streamlit run app.py
```
App runs on `http://localhost:8501`.

### Docker
Build image:
```bash
docker build -t ai-market-chat-agent .
```
Run container:
```bash
docker run --rm -it \
  -p 8501:8501 \
  -e OPENAI_API_KEY=$OPENAI_API_KEY \
  -e OPENAI_MODEL_ID=${OPENAI_MODEL_ID:-gpt-4.1-mini} \
  -e TZ=${TZ:-UTC} \
  ai-market-chat-agent
```

### Notes
- Streamlit UI displays conversation verbatim.
- Semantics: "current price" = last trade; "week" = last 7 calendar days.
- Tools use `yfinance`; fuzzy search helps resolve symbols.


