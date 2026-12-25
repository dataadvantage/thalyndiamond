# /// script
# requires-python = ">=3.12"
# ///
"""Query Rybbit web analytics for thalyndiamond.com. Prints TSV."""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://a.fireworkwebdesign.com/api/sites/fde6cbdf5dac"


def get(path: str, params: dict):
    req = urllib.request.Request(
        f"{BASE}/{path}?{urllib.parse.urlencode(params)}",
        headers={"Authorization": f"Bearer {os.environ['RYBBIT_API_KEY']}", "User-Agent": "query-rybbit"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)["data"]
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:500]}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("start", help="YYYY-MM-DD")
    p.add_argument("end", help="YYYY-MM-DD")
    p.add_argument("-d", "--dimension", default="",
                   help="empty for totals, outbound for clicked links, or a Rybbit parameter such as pathname")
    p.add_argument("-n", "--limit", type=int, default=25)
    p.add_argument("-f", "--filter", action="append", default=[], metavar="DIM:TYPE:VALUE",
                   help="e.g. channel:equals:Organic Search")
    a = p.parse_args()
    if not os.environ.get("RYBBIT_API_KEY"):
        sys.exit("RYBBIT_API_KEY is not set")

    params = {"start_date": a.start, "end_date": a.end, "time_zone": "Asia/Bangkok"}
    if a.filter:
        params["filters"] = json.dumps([
            {"parameter": d, "type": t, "value": [v]} for d, t, v in (f.split(":", 2) for f in a.filter)])

    if not a.dimension:
        rows, cols = [get("overview", params)], [
            "sessions", "users", "pageviews", "pages_per_session", "bounce_rate", "session_duration"]
    elif a.dimension == "outbound":
        rows, cols = get("events/outbound", params)[:a.limit], ["url", "count"]
    else:
        rows = get("metric", params | {"parameter": a.dimension, "limit": a.limit})["data"]
        cols = ["value", "count", "percentage", "bounce_rate"]

    print("\t".join(cols))
    for r in rows:
        print("\t".join(f"{v:.1f}" if isinstance(v := r.get(c, ""), float) else str(v) for c in cols))


if __name__ == "__main__":
    main()
