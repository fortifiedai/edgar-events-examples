"""Fetch recent 13D activist stakes and print them.

    pip install edgar-events
    EDGAR_EVENTS_KEY=ee_... python fetch_activist_stakes.py
"""
import os
from edgar_events import EdgarEvents

client = EdgarEvents(api_key=os.environ["EDGAR_EVENTS_KEY"])

result = client.recent_activist_stakes(hours=72, limit=25)
items = result.get("results", []) if isinstance(result, dict) else result
for stake in items:
    print(stake)
