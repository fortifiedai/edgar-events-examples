# edgar-events-examples

Runnable consumers of the [EDGAR Events API](https://edgarevents.com) and the [MCP server](https://github.com/fortifiedai/edgar-events-mcp). Copy one, add your key, run.

| File | What it does |
|---|---|
| [fetch_activist_stakes.py](fetch_activist_stakes.py) | Pull recent 13D activist stakes with the Python client and print them. Runs the full feed with a key, or the free keyless sample without one. |
| [webhook_receiver.py](webhook_receiver.py) | A minimal endpoint that verifies the `X-Edgar-Signature` HMAC and prints filing-event push notifications. |
| [agent_quickstart.md](agent_quickstart.md) | Wire the MCP server into an agent and query filings in natural language. |

Get an API key at [edgarevents.com](https://edgarevents.com) — or run `fetch_activist_stakes.py` with no key for the keyless demo feed. The Python examples use [edgar-events](https://github.com/fortifiedai/edgar-events-python) (`pip install git+https://github.com/fortifiedai/edgar-events-python`); the webhook example uses Flask. Webhooks are a paid-plan feature.
