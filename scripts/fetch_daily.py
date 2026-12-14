import csv, datetime, json, os, urllib.request

def fetch_yahoo(sym):
    p2 = int(datetime.datetime.now(datetime.timezone.utc).timestamp()) + 86400
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=0&period2={p2}&interval=1d&events=div,splits"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.loads(r.read().decode())
    res = j["chart"]["result"][0]
    ts = res["timestamp"]
    q = res["indicators"]["quote"][0]
    adj = (res["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
    rows = []
    for i, t in enumerate(ts):
        o, h, l, c, v, ac = q["open"][i], q["high"][i], q["low"][i], q["close"][i], q["volume"][i], adj[i]
        if c is None:
            continue
        dt = datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%d")
        rows.append([dt, o, h, l, c, ac, v])
    splits = res.get("events", {}).get("splits", {})
    return rows, splits

for sym in ("BOIL", "KOLD"):
    rows, splits = fetch_yahoo(sym)
    out = f"E:/__PY/boil_ssm/data/{sym.lower()}_daily.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "open", "high", "low", "close", "adj_close", "volume"])
        w.writerows(rows)
    print(sym, "rows:", len(rows), "first:", rows[0][0], rows[0][4], "last:", rows[-1][0], rows[-1][4], "splits:", len(splits))
