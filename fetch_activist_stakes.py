"""Fetch recent SC 13D activist stakes and print them.

With a key, pull the full feed; without one, fall back to the keyless demo.

    pip install edgar-events
    EDGAR_EVENTS_KEY=esk_... python fetch_activist_stakes.py   # full feed
    python fetch_activist_stakes.py                            # keyless demo

Get a key at https://edgarevents.com.
"""
import os
from edgar_events import EdgarEvents

key = os.environ.get("EDGAR_EVENTS_KEY")
client = EdgarEvents(api_key=key)

if key:
    result = client.activist_stakes(limit=25)
else:
    print("No EDGAR_EVENTS_KEY set — using the keyless demo feed.\n")
    result = client.demo("activist-stakes")

events = result.get("events", [])
print(f"{len(events)} activist stake(s):\n")
for e in events:
    target = e.get("target", {})
    holders = ", ".join(h.get("name", "?") for h in e.get("holders", [])) or "?"
    print(f"{e.get('filed_date','?')}  {target.get('ticker') or target.get('name','?'):<8} "
          f"{e.get('percent_of_class','?')}% of class  <- {holders}  ({e.get('form','?')})")
