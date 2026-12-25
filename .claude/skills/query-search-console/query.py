# /// script
# requires-python = ">=3.12"
# dependencies = ["google-api-python-client", "google-auth"]
# ///
"""Query Google Search Console Search Analytics for sc-domain:thalyndiamond.com. Prints TSV."""

import argparse
import os
import subprocess
from pathlib import Path

from google.oauth2 import service_account
from googleapiclient.discovery import build

SITE = "sc-domain:thalyndiamond.com"
KEY = Path.home() / ".config/locally/gsc-key.json"
OP_REF = "op://Private/locally gsc-reader key/gsc-key.json"


def key_file() -> Path:
    if not KEY.exists():
        KEY.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        data = subprocess.run(["op", "read", OP_REF], check=True, capture_output=True, text=True).stdout
        KEY.write_text(data)
        os.chmod(KEY, 0o600)
    return KEY


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("start", help="YYYY-MM-DD")
    p.add_argument("end", help="YYYY-MM-DD")
    p.add_argument("-d", "--dimensions", default="query", help="comma list: query,page,date,country,device")
    p.add_argument("-n", "--limit", type=int, default=25)
    p.add_argument("-f", "--filter", action="append", default=[], metavar="DIM:OP:VALUE",
                   help="e.g. page:contains:/th/ (op: equals, contains, notContains, includingRegex)")
    a = p.parse_args()

    creds = service_account.Credentials.from_service_account_file(
        key_file(), scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    dims = [d for d in a.dimensions.split(",") if d]
    body = {"startDate": a.start, "endDate": a.end, "dimensions": dims, "rowLimit": a.limit}
    if a.filter:
        body["dimensionFilterGroups"] = [{"filters": [
            dict(zip(("dimension", "operator", "expression"), f.split(":", 2))) for f in a.filter]}]
    rows = build("searchconsole", "v1", credentials=creds).searchanalytics().query(
        siteUrl=SITE, body=body).execute().get("rows", [])

    print("\t".join(dims + ["clicks", "impressions", "ctr", "position"]))
    for r in rows:
        print("\t".join(r.get("keys", []) + [str(int(r["clicks"])), str(int(r["impressions"])),
                                              f"{r['ctr']:.3f}", f"{r['position']:.1f}"]))


if __name__ == "__main__":
    main()
