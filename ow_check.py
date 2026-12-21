"""One-off check: runs the bot's own fetch/parse/filter on today's feed and prints only COUNTS."""
import os, sys
os.environ.setdefault("FLOW_BOT_TOKEN", "x"); os.environ.setdefault("FLOW_CHAT_ID", "x")
import flow_alerts as f
from datetime import datetime
print("key set:", bool(f.OW_KEY))
import requests
r = requests.get(f.OW_URL + "current", params={"limit": 5000}, timeout=40,
                 headers={"X-API-Key": f.OW_KEY, "Accept": "application/json", "User-Agent": "TradingLab-check/1.0"})
print("HTTP", r.status_code, {k: v for k, v in r.headers.items() if k.lower().startswith(("x-ratelimit", "x-tier", "x-plan"))})
j = r.json() if r.status_code == 200 else {}
print("top-level keys:", list(j.keys()) if isinstance(j, dict) else type(j).__name__)
print("meta:", j.get("_meta") if isinstance(j, dict) else None)
trades = (j.get("trades") if isinstance(j, dict) else j) or []
print("session:", j.get("session") if isinstance(j, dict) else None, "| today NY:", datetime.now(f.NY).date())
print("trades:", len(trades))
if trades:
    print("first trade fields:", sorted(trades[0].keys()))
parsed = [x for x in (f.parse(t) for t in trades) if x]
today = datetime.now(f.NY).date()
td = [x for x in parsed if x["ts"].astimezone(f.NY).date() == today]
w = [x for x in td if f.wanted(x, today)]
print(f"parsed={len(parsed)} today={len(td)} wanted={len(w)}")
if td:
    print("latest trade time ET:", max(x["ts"] for x in td).astimezone(f.NY).strftime("%H:%M:%S"))
