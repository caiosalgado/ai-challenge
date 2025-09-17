# Quickstart — AI Market Chat Agent

## Prerequisites
- Python 3.11+
- `uv` package manager installed

## Setup
```bash
# Initialize and create venv
uv init

# Add dependencies
uv add streamlit langchain langchain-openai yfinance pandas python-dotenv

# Environment variables
cp .env.example .env
# Edit .env with your values
# OPENAI_API_KEY=sk-...
# OPENAI_MODEL_ID=gpt-4.1-mini
```

## Run
```bash
# Run Streamlit app with uv
uv run streamlit run app.py
```

## Notes
- Responses are displayed verbatim from the model (no post-processing).
- "Current price" = last trade; "Week" = last 7 calendar days.
