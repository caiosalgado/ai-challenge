from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional
from difflib import SequenceMatcher

import pandas as pd
import yfinance as yf


@dataclass
class Quote:
	ticker: str
	price: float
	note: str = ""


def _ensure_non_empty(df: pd.DataFrame, error_msg: str) -> None:
	if df is None or df.empty:
		raise ValueError(error_msg)


def resolve_ticker_yf(
	query: str,
    preferred_exchanges: Optional[List[str]] = None,   # e.g.: ['NasdaqGS','NYQ','SAO']
    allowed_types: Optional[List[str]] = None,         # e.g.: ['EQUITY','ETF']
	max_candidates: int = 10
) -> Dict[str, Any]:
	"""
    Use yfinance.Search with fuzzy search to convert imprecise text into Yahoo ticker symbols.
    Returns best_symbol and a ranked list of candidate matches.
	"""
	print(f"🔍 TOOL: resolve_ticker_yf('{query}')")
	allowed_types = allowed_types or ["EQUITY", "CRYPTOCURRENCY", "ETF"]

    # 1) Query Yahoo with fuzzy search
	s = yf.Search(
		query,
		enable_fuzzy_query=True,
		max_results=max_candidates,
		news_count=0,
		lists_count=0,
		include_cb=False,
		include_nav_links=False,
		include_research=False,
		timeout=15,
		raise_errors=False,
	)
	quotes = getattr(s, "quotes", None) or []

    # 2) Simple ranking by name similarity + small boost for preferred exchanges
	def score_name(name: Optional[str], q: str) -> float:
		if not name:
			return 0.0
		return SequenceMatcher(None, name.lower(), q.lower()).ratio()

	ranked = []
	for q in quotes:
		qtype = q.get("quoteType")
		if allowed_types and qtype not in allowed_types:
			continue
		sym = q.get("symbol")
		name = q.get("shortname") or q.get("longname") or q.get("name") or sym
		exch = q.get("exchange")
		ssim = score_name(name, query)
		if preferred_exchanges and exch in preferred_exchanges:
			ssim += 0.08
		ranked.append({
			"symbol": sym,
			"name": name,
			"exchange": exch,
			"quoteType": qtype,
			"score": round(ssim, 4),
		})

	ranked.sort(key=lambda x: x["score"], reverse=True)
	best = ranked[0] if ranked else None
	result = {
		"input_query": query,
		"best_symbol": best["symbol"] if best else None,
		"best": best,
		"candidates": ranked[:max_candidates],
	}
	print(f"🔍 TOOL: resolve_ticker_yf result: best_symbol='{result['best_symbol']}'")
	return result


def get_quote(ticker: str) -> Dict[str, Any]:
	"""Return last-trade style price for ticker or fallback to last close.

	Returns a dict with keys: ticker (upper), price (float), note (semantics).
	Raises ValueError when no data is available.
	"""
	print(f"🔧 TOOL: get_quote('{ticker}')")
	t = yf.Ticker(ticker)
	price: float | None = None

	# Try fast_info.last_price if available
	try:
		fi = getattr(t, "fast_info", None)
		if isinstance(fi, dict) and "last_price" in fi:
			price = float(fi["last_price"])  # type: ignore[index]
	except Exception:
		price = None

	if price is None:
		df = t.history(period="1d", auto_adjust=False)
		_ensure_non_empty(df, f"Not found: {ticker}")
		price = float(df["Close"].iloc[-1])

	result = {"ticker": ticker.upper(), "price": price, "note": ""}
	print(f"🔧 TOOL: get_quote result: {result}")
	return result


def get_history(ticker: str, period: str = "5d") -> List[Dict[str, Any]]:
	"""Return daily close series for valid periods: 1d,5d,1mo,3mo,6mo,1y,2y,5y."""
	print(f"📈 TOOL: get_history('{ticker}', '{period}')")
	df = yf.Ticker(ticker).history(period=period, auto_adjust=False)
	_ensure_non_empty(df, f"No data for {ticker} in period={period}")
	series: List[Dict[str, Any]] = []
	for dt, close in df["Close"].items():
		series.append({"date": dt.strftime("%Y-%m-%d"), "close": float(close)})
	return series


def get_history_last_7_days(ticker: str) -> List[Dict[str, Any]]:
	"""Return daily close series for the last 7 calendar days (UTC by default)."""
	end = datetime.now(timezone.utc)
	start = end - timedelta(days=7)
	df = yf.Ticker(ticker).history(start=start, end=end, interval="1d", auto_adjust=False)
	_ensure_non_empty(df, f"No data for {ticker} in last 7 days")
	series: List[Dict[str, Any]] = []
	for dt, close in df["Close"].items():
		series.append({"date": dt.strftime("%Y-%m-%d"), "close": float(close)})
	return series


def moving_average(ticker: str, window: int = 20, period: str = "3mo") -> Dict[str, Any]:
	"""Compute simple moving average over closes; requires >= window points."""
	df = yf.Ticker(ticker).history(period=period, auto_adjust=False)
	_ensure_non_empty(df, f"No data for {ticker} in period={period}")
	if len(df) < int(window):
		raise ValueError(f"Insufficient data for window={window}")
	ma = float(df["Close"].rolling(window).mean().iloc[-1])
	return {"ticker": ticker.upper(), "window": int(window), "period": period, "moving_average": ma}


def pct_change_vs_yesterday(ticker: str) -> Dict[str, Any]:
	"""Compute percentage change vs previous close using recent history."""
	print(f"📊 TOOL: pct_change_vs_yesterday('{ticker}')")
	df = yf.Ticker(ticker).history(period="5d", auto_adjust=False)
	if df is None or len(df) < 2:
		raise ValueError("Insufficient data for pct change")
	last_close = float(df["Close"].iloc[-1])
	prev_close = float(df["Close"].iloc[-2])
	pct = ((last_close - prev_close) / prev_close) * 100.0
	return {"ticker": ticker.upper(), "pct_change": pct}