"""Run an Apify actor with one of the ~/.env keys and save the dataset items.
usage: python3 -I run_actor.py <KEYNAME> <actor> <input.json> <out.json> <max_usd>
Never prints or stores the token."""
import json, sys, urllib.request, urllib.parse

key, actor, inp, out, cap = sys.argv[1:6]
token = next(l.split("=", 1)[1].strip().strip("\"'") for l in open(__import__("os").path.expanduser("~/.env"), encoding="utf-8") if l.startswith(key + "="))
q = urllib.parse.urlencode({"maxTotalChargeUsd": cap, "timeout": 600})
url = f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items?{q}"
req = urllib.request.Request(url, data=open(inp, "rb").read(), method="POST",
                             headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
try:
    data = json.load(urllib.request.urlopen(req, timeout=660))
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read()[:300]!r}")
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{len(data)} items -> {out}")
