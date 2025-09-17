# Data Model — AI Market Chat Agent

## Entities

### Asset
- name (string)
- symbol (string)
- market (string, optional)
- currency (string)

### User Query
- text (string)
- inferred_intent (enum: price, period_history, pct_change, moving_average)
- asset_symbol (string, optional)
- window (enum|string, optional) — e.g., 1d, 5d, 1mo, 7d

### Time Window
- label (string) — e.g., "last 7 calendar days"
- start (datetime, tz-aware)
- end (datetime, tz-aware)

### Price Point
- timestamp (datetime, tz-aware)
- price_type (enum: last_trade, close)
- value (float)
- currency (string)
- delay_note (string, optional)

### Series Summary
- points (list<Price Point>)
- start_price (float)
- end_price (float)
- direction (enum: up, down, flat)

### Metric
- kind (enum: pct_change, sma)
- window (int, for sma)
- value (float)
- sufficient_data (bool)

### Response
- text (string) — two-sentence, few-shot style
- semantics (string, optional) — e.g., "(last trade; data may be delayed)"

### Error
- code (enum: not_found, insufficient_data, provider_error, clarification_required)
- message (string)

## Validation Rules
- Moving average requires at least N closes.
- Week = last 7 calendar days, not business days.
- Numeric formatting: prices with two decimals; percentages with one decimal when suitable.
