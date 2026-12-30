#!/usr/bin/env python3
"""Zero-dependency Clay / outbound quickstart for FundedThisWeek SEC Form D JSON.

Pulls the live verified SEC Form D cohort from https://fundedthisweek.com/data/newly-funded-this-week.json,
filters for operating startups raising $1M+ in AI/Software or actively hiring on public ATS boards,
and writes a ready-to-import CSV (or prints JSON payloads for a Clay HTTP webhook).

Usage:
  python3 examples/clay_sec_form_d_quickstart.py --min-usd 1000000 --out clay_import.csv
  python3 examples/clay_sec_form_d_quickstart.py --hiring-only --json

Unlock all 150+ weekly & 30-day archive 29-column CSV rows (with SEC Corporate Officer Names) at:
  https://fundedthisweek.com/pricing/
"""

from __future__ import annotations

import argparse
import csv
import csv
import json
import sys
import urllib.request

FEED_URL = "https://fundedthisweek.com/data/newly-funded-this-week.json"


def fetch_cohort(url: str = FEED_URL) -> list[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "FundedThisWeek-Clay-Quickstart/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload.get("topOperatingRaises") or payload.get("filings") or []


def filter_leads(filings: list[dict], min_usd: int, hiring_only: bool, ai_only: bool) -> list[dict]:
    out = []
    for row in filings:
        if not row.get("isOperatingCompany"):
            continue
        sold = int(row.get("totalAmountSold") or 0)
        if sold < min_usd:
            continue
        if hiring_only and int(row.get("openRolesCount") or 0) <= 0:
            continue
        if ai_only and "ai" not in (row.get("sector") or "").lower():
            continue
        out.append(row)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Filter FundedThisWeek SEC Form D raises for Clay.")
    parser.add_argument("--min-usd", type=int, default=1_000_000, help="Minimum closed USD raised (default: 1000000)")
    parser.add_argument("--hiring-only", action="store_true", help="Only include startups with live ATS open roles")
    parser.add_argument("--ai-only", action="store_true", help="Only include AI & Software raises")
    parser.add_argument("--out", default="clay_sec_form_d_leads.csv", help="Output CSV path")
    parser.add_argument("--json", action="store_true", help="Print JSON array to stdout instead of writing CSV")
    args = parser.parse_args()

    leads = filter_leads(fetch_cohort(), args.min_usd, args.hiring_only, args.ai_only)
    if args.json:
        print(json.dumps(leads, indent=2))
        return 0

    fields = [
        "companyName", "websiteDomain", "totalAmountSold", "amountFormatted",
        "roundBand", "sector", "city", "state", "filingDate",
        "openRolesCount", "atsProvider", "atsBoardUrl", "secFilingUrl",
    ]
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in leads:
            writer.writerow(row)

    print(f"Wrote {len(leads)} verified SEC Form D operating startups -> {args.out}")
    print("Need all 150+ weekly startups + SEC Officer Names? https://fundedthisweek.com/pricing/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
