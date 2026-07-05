# Agent quickstart (MCP)

Give an AI agent read access to SEC filing events through the [edgar-events-mcp](https://github.com/fortifiedai/edgar-events-mcp) server. The agent gets tools for resolved SC 13D activist stakes and typed 8-K, S-1, and merger filings, and can call them mid-conversation.

The tools:

- `get_recent_activist_stakes` — latest resolved 13D stakes. Free, no key.
- `get_activist_stakes` — the same feed with date, ticker, and percent filters (key required).
- `get_filings` — typed filings across the tickers you name, e.g. 8-K item 2.02 (key required).
- `get_ticker_filings` — the same, scoped to one ticker (key required).

## Claude Desktop / any MCP client

Add the server to your MCP config. Follow the setup in the [edgar-events-mcp README](https://github.com/fortifiedai/edgar-events-mcp) — it lists the exact command and the `EDGAR_EVENTS_API_KEY` environment variable. Without a key the free tool still works; the filtered tools answer with a short note on how to get one.

Once connected, an agent can answer things like:

- "Who just filed a 13D activist stake, and in what company?"
- "Show 8-K item 2.02 (results) filings for NVDA, AMD, and INTC in the last 48 hours."
- "What has AAPL filed in the past week?"

## Without MCP

If your agent framework doesn't speak MCP, call the API directly with the [Python client](https://github.com/fortifiedai/edgar-events-python) and hand the results to the model as tool output. The `fetch_activist_stakes.py` script in this repo is a working starting point — it prints the live feed with a key, or the free keyless sample without one.
