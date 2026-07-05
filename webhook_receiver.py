"""Minimal webhook receiver for EDGAR Events push notifications.

Point your edgarevents.com webhook at this endpoint. It verifies nothing on
its own — put it behind a check on a shared secret you set when registering
the webhook, and run it behind a real server (gunicorn/uvicorn) in production.

    pip install flask
    python webhook_receiver.py
"""
import json
from flask import Flask, request

app = Flask(__name__)


@app.post("/edgar-events")
def receive():
    event = request.get_json(force=True, silent=True) or {}
    # event carries the filing type, ticker, and resolved fields.
    print(json.dumps(event, indent=2))
    # Act on it: enqueue a trade check, notify a channel, write to a DB, etc.
    return "", 204


if __name__ == "__main__":
    app.run(port=8000)
