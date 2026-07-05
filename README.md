# edgar-events-examples

Runnable consumers of the [EDGAR Events API](https://edgarevents.com) and the [MCP server](https://github.com/fortifiedai/edgar-events-mcp). Copy one, add your key, run.

| File | What it does |
|---|---|
| [fetch_activist_stakes.py](fetch_activist_stakes.py) | Pull recent 13D activist stakes with the Python client and print them. |
| [webhook_receiver.py](webhook_receiver.py) | A minimal endpoint to receive filing-event push notifications. |
| [agent_quickstart.md](agent_quickstart.md) | Wire the MCP server into an agent and query filings in natural language. |

Get an API key at [edgarevents.com](https://edgarevents.com). The Python examples use [edgar-events](https://github.com/fortifiedai/edgar-events-python) (`pip install edgar-events`); the webhook example uses Flask.
