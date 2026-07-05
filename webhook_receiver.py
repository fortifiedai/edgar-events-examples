"""Minimal webhook receiver for EDGAR Events push notifications.

Register a webhook (paid plan) and point its URL at this endpoint. Each delivery
is a POST with the filing event as JSON and these headers:

    X-Edgar-Signature: sha256=<hex>   HMAC-SHA256 of the raw body, keyed by your secret
    X-Edgar-Event:     <event_type>   e.g. activist_stake, 8-K, merger, ipo_or_prospectus
    X-Edgar-Delivery:  <event_id>

The signing secret is returned once when you register the webhook (store it).
Verify every delivery against it before acting on the payload.

    pip install flask
    EDGAR_WEBHOOK_SECRET=whsec_... python webhook_receiver.py
    # production: run behind gunicorn/uvicorn + HTTPS, not the dev server
"""
import hashlib
import hmac
import json
import os

from flask import Flask, request

app = Flask(__name__)
SECRET = os.environ.get("EDGAR_WEBHOOK_SECRET", "")


def valid_signature(body: bytes, header: str) -> bool:
    if not SECRET or not header:
        return False
    expected = "sha256=" + hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header)


@app.post("/edgar-events")
def receive():
    body = request.get_data()  # raw bytes — sign/verify over these, not re-serialized JSON
    if not valid_signature(body, request.headers.get("X-Edgar-Signature", "")):
        return "bad signature", 401
    event = json.loads(body or b"{}")
    # event carries the filing type, ticker, and resolved fields.
    print(request.headers.get("X-Edgar-Event", ""), json.dumps(event, indent=2))
    # Act on it: enqueue a trade check, notify a channel, write to a DB, etc.
    return "", 204


if __name__ == "__main__":
    app.run(port=8000)
