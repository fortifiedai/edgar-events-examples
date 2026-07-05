# Agent quickstart (MCP)

Give an AI agent read access to SEC filing events through the [edgar-events-mcp](https://github.com/fortifiedai/edgar-events-mcp) server. The agent gets tools for recent 13D activist stakes and typed 8-K, S-1, and merger filings, and can call them mid-conversation.

## Claude Desktop / any MCP client

Add the server to your MCP config. Follow the setup in the [edgar-events-mcp README](https://github.com/fortifiedai/edgar-events-mcp) — it lists the exact command and the environment variable for your API key.

Once connected, an agent can answer things like:

- "Which companies got a new 13D activist stake filed this week?"
- "Show 8-K item 2.02 (results) filings for NVDA, AMD, and INTC in the last 48 hours."
- "Any S-1 or IPO filings today?"

## Without MCP

If your agent framework doesn't speak MCP, call the API directly with the [Python client](https://github.com/fortifiedai/edgar-events-python) and hand the results to the model as tool output. The `fetch_activist_stakes.py` script in this repo is a working starting point.
