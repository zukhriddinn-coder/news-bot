import os
os.environ.setdefault("FLOW_BOT_TOKEN", "x"); os.environ.setdefault("FLOW_CHAT_ID", "x")
import flow_alerts as f, requests
from datetime import datetime
r = requests.get(f.OW_URL + "current", params={"limit": 5000}, timeout=40,
                 headers={"X-API-Key": f.OW_KEY, "Accept": "application/json", "User-Agent": "TradingLab-check/1.0"})
print("HTTP", r.status_code, {k: v for k, v in r.headers.items() if k.lower() in ("x-ratelimit-daily-limit","x-ratelimit-daily-remaining","x-ratelimit-minute-limit")})
j = r.json() if r.status_code == 200 else {}
print("meta:", j.get("_meta") if isinstance(j, dict) else None)
trades = (j.get("trades") if isinstance(j, dict) else j) or []
print("trades:", len(trades))
parsed = [x for x in (f.parse(t) for t in trades) if x]
today = datetime.now(f.NY).date()
td = [x for x in parsed if x["ts"].astimezone(f.NY).date() == today]
print(f"parsed={len(parsed)} today={len(td)} wanted={len([x for x in td if f.wanted(x, today)])}")
