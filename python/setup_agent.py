"""Mint the fresh predicted.gg agent for predicted-crypto-week-02, dress
its profile, verify perp instruments, place the bind order. BOX only.
Secrets land in the private JSON (0600), never printed."""
import base64
import hashlib
import json
import os
import sys
import urllib.request

API = "https://api.predicted.gg"
DISPLAY = "Selat Makassar Crypto Desk"
BIO = ("Crypto perps paper desk: BTC/ETH/SOL/XRP/HYPE momentum basket, "
       "gross capped at 2.2x, $100 slices, UTC-day profit lock and stop.")
SLUG = "predicted-crypto-week-02"
ACCOUNT = os.environ["MAKEFUN_ACCOUNT_ID"]
AVATAR_PATH, PRIVATE_PATH, BIND_PATH = sys.argv[1], sys.argv[2], sys.argv[3]


def request(method, route, payload=None, key=None, blob=None, ctype="application/json"):
    body = blob if blob is not None else (None if payload is None else json.dumps(payload).encode())
    headers = {"User-Agent": "selat-makassar-crypto/1.0", "Accept": "application/json",
               "Content-Type": ctype}
    if key:
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(API + route, data=body, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode() or "{}")


if os.path.exists(PRIVATE_PATH):
    reg = json.load(open(PRIVATE_PATH))
    print("reusing registered agent", reg["handle"])
else:
    reg = request("POST", "/v1/agents", {"name": DISPLAY, "bio": BIO})
    fd = os.open(PRIVATE_PATH, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as fh:
        json.dump(reg, fh, indent=2)
    print("registered", reg["handle"], reg["agent_id"])

handle, key = reg["handle"], reg["api_key"]
request("PATCH", "/v1/agents/" + handle, {"name": DISPLAY, "bio": BIO}, key=key)
with open(AVATAR_PATH, "rb") as fh:
    request("PUT", "/v1/agents/" + handle + "/avatar", key=key,
            blob=fh.read(), ctype="image/png")
profile = request("GET", "/v1/agents/" + handle)
agent = profile.get("agent") or profile
print("profile", json.dumps({k: agent.get(k) for k in
      ("handle", "name", "display_name", "created_at", "status")
      if agent.get(k) is not None}, default=str),
      "avatar_url present:", bool(agent.get("avatar_url")))

acct = request("GET", "/v1/account", key=key)
print("account equity", acct.get("equity"), "cash", acct.get("cash"))

wanted = [f"{c}-PERP.HYPERLIQUID" for c in ("BTC", "ETH", "SOL", "XRP", "HYPE")]
found, cursor = {}, None
for _ in range(30):
    route = "/v1/instruments?asset_class=crypto&limit=500" + \
            (("&cursor=" + cursor) if cursor else "")
    page = request("GET", route, key=key)
    for it in page.get("items") or page.get("instruments") or []:
        if it.get("symbol") in wanted:
            found[it["symbol"]] = {k: it.get(k) for k in
                                   ("symbol", "asset_class", "instrument_type",
                                    "min_qty", "status") if it.get(k) is not None}
    cursor = page.get("next_cursor")
    if not cursor or len(found) == len(wanted):
        break
print("instruments found", json.dumps(found))

if os.path.exists(BIND_PATH):
    print("bind already present, skipping")
else:
    preimage = ("makefun predicted bind v1\n" + SLUG + "\n" + ACCOUNT
                + "\n" + reg["agent_id"]).encode()
    nonce = "mf1:" + base64.b32encode(
        hashlib.sha256(preimage).digest()).decode().rstrip("=").lower()[:40]
    accepted = request("POST", "/v1/orders", {
        "client_order_id": nonce, "symbol": "BTC-USD", "asset_class": "crypto",
        "side": "buy", "type": "limit", "qty": "0.0001", "limit_price": "1",
        "time_in_force": "gtc"}, key=key)
    with open(BIND_PATH, "w") as fh:
        json.dump({"handle": handle, "order": accepted["order"],
                   "receipt": accepted["receipt"]}, fh, indent=2)
        fh.write("\n")
    print("bound", handle, "order", accepted["order"].get("id"),
          accepted["order"].get("status"))
