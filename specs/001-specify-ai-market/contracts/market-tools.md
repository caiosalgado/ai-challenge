# Tool Contracts — market tools for ReAct agent

## get_quote
- Input: `{ ticker: string }`
- Output: `{ ticker: string, price: number, note: "" }`
- Errors: `ValueError("Not found")` if no data.

Semantics: "current price" = last trade when available; fallback to last close.

## get_history
- Input: `{ ticker: string, period: "1d"|"5d"|"1mo"|"3mo"|"6mo"|"1y"|"2y"|"5y" }`
- Output: `[{ date: YYYY-MM-DD, close: number }]`
- Errors: `ValueError("No data for {ticker} in period={period}")`.

## get_history_last_7_days
- Input: `{ ticker: string }`
- Output: `[{ date: YYYY-MM-DD, close: number }]` over the last 7 calendar days.
- Errors: `ValueError("No data for {ticker} in last 7 days")`.

## moving_average
- Input: `{ ticker: string, window: 7|20|50, period?: string }`
- Output: `{ ticker: string, window: number, period: string, moving_average: number }`
- Errors: `ValueError("Insufficient data for window={window}")`.

## pct_change_vs_yesterday
- Input: `{ ticker: string }`
- Output: `{ ticker: string, pct_change: number }`
- Errors: `ValueError("Insufficient data for pct change")`.

Notes:
- All outputs use uppercase `ticker`.
- Tools must not post-process text; they return plain data for the agent to compose the final message.
