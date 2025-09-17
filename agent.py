import os
from typing import Any

from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from tools.market import (
	get_quote,
	get_history,
	get_history_last_7_days,
	moving_average,
	pct_change_vs_yesterday,
	resolve_ticker_yf,
)


@tool("get_quote", return_direct=False)
def lc_get_quote(ticker: str) -> str:
	"""Get last-trade style price for a ticker symbol, returning JSON-like string."""
	return str(get_quote(ticker))


@tool("get_history", return_direct=False)
def lc_get_history(ticker: str, period: str = "5d") -> str:
	"""Get daily close series for a ticker and period (1d,5d,1mo,3mo,6mo,1y,2y,5y)."""
	return str(get_history(ticker, period))


@tool("get_history_last_7_days", return_direct=False)
def lc_last_7(ticker: str) -> str:
	"""Get daily close series for the last 7 calendar days."""
	return str(get_history_last_7_days(ticker))


@tool("moving_average", return_direct=False)
def lc_moving_average(ticker: str, window: int = 20, period: str = "3mo") -> str:
	"""Compute simple moving average over closes."""
	return str(moving_average(ticker, window, period))


@tool("pct_change_vs_yesterday", return_direct=False)
def lc_pct_change(ticker: str) -> str:
	"""Compute percentage change vs. yesterday's close."""
	return str(pct_change_vs_yesterday(ticker))


@tool("search_ticker", return_direct=False)
def lc_search_ticker(query: str) -> str:
	"""Search for the correct ticker symbol using fuzzy search when a ticker is not found.
	Use this when you get 'Not found' errors or need to resolve company names to symbols.
	Examples: 'micro solft' -> MSFT, 'bitcoin' -> BTC-USD, 'petrobras' -> PETR4.SA"""
	result = resolve_ticker_yf(query, preferred_exchanges=['NasdaqGS', 'NYQ', 'SAO'], allowed_types=['EQUITY', 'ETF', 'CRYPTOCURRENCY'])
	return str(result)


TOOLS = [
	lc_get_quote,
	lc_get_history,
	lc_last_7,
	lc_moving_average,
	lc_pct_change,
	lc_search_ticker,
]


def build_agent(system_prompt: str | None = None) -> Any:
	"""Create a ReAct agent with OpenAI chat model and registered tools."""
	llm = ChatOpenAI(
		model=os.getenv("OPENAI_MODEL_ID", "gpt-4.1-mini"),
		temperature=0,
	)
	# Use LangGraph's create_react_agent (no stop parameter issues)
	agent_executor = create_react_agent(llm, TOOLS)
	return agent_executor
