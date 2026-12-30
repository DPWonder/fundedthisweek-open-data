#!/usr/bin/env python3
"""
FundedThisWeek MCP Server (Zero External Dependencies — Python 3.10+ Stdlib Only).

Exposes live daily verified U.S. SEC EDGAR Form D operating startup raises
directly inside Claude Desktop, Cursor, Windsurf, and OpenAI Agents via stdio MCP (JSON-RPC 2.0).

Run locally:
  python3 mcp/fundedthisweek_mcp.py
"""

from __future__ import annotations

import csv
import json
import sys
import urllib.request
from typing import Any

WEEKLY_URL = "https://fundedthisweek.com/data/newly-funded-this-week.json"
HEALTH_URL = "https://fundedthisweek.com/data/health.json"
UA = "FundedThisWeek-MCP/1.0 (+https://fundedthisweek.com)"


def fetch_json(url: str) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOOLS = [
    {
        "name": "get_weekly_funded_startups",
        "description": (
            "Return up to the top 10 newly funded U.S. operating startups from the public weekly preview JSON "
            "(derived from SEC EDGAR Form D filings with pooled funds & SPVs stripped; omits SEC corporate officer names), "
            "optionally filtered by sector, state, minimum amount sold USD, stealth first-time filings, or active ATS hiring."
        ),
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
        "inputSchema": {
            "type": "object",
            "properties": {
                "sector": {"type": "string", "description": "Optional sector substring filter (e.g. 'Technology', 'Biotech', 'Fintech')"},
                "state": {"type": "string", "description": "Optional 2-letter US state code or full name (e.g. 'CA', 'NY', 'California')"},
                "min_amount_usd": {"type": "integer", "description": "Optional minimum verified capital sold in USD (e.g. 1000000)"},
                "first_filing_only": {"type": "boolean", "description": "If true, return only first-time (stealth) Form D filings"},
                "hiring_only": {"type": "boolean", "description": "If true, return only startups with live open ATS roles detected"},
                "limit": {"type": "integer", "description": "Max rows to return (default 15, max 50)"},
            },
        },
    },
    {
        "name": "get_feed_status",
        "description": "Return FundedThisWeek live daily sync timestamp, filing window, total verified capital sold, and enrichment counts.",
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "get_feed_status":
        data = fetch_json(HEALTH_URL)
        return {"content": [{"type": "text", "text": json.dumps(data, indent=2)}]}
    if name == "get_weekly_funded_startups":
        doc = fetch_json(WEEKLY_URL)
        rows = doc.get("topOperatingRaises") or []
        sec = (args.get("sector") or "").lower().strip()
        st = (args.get("state") or "").lower().strip()
        min_amt = int(args.get("min_amount_usd") or 0)
        first_only = bool(args.get("first_filing_only"))
        hire_only = bool(args.get("hiring_only"))
        limit = max(1, min(10, int(args.get("limit") or 10)))

        out = []
        for r in rows:
            if sec and sec not in (r.get("sector") or "").lower():
                continue
            if st and st not in (r.get("state") or "").lower() and st not in (r.get("stateName") or "").lower():
                continue
            if min_amt and (r.get("totalAmountSold") or 0) < min_amt:
                continue
            if first_only and not r.get("isFirstFormD"):
                continue
            if hire_only and not (r.get("openRolesCount") or 0):
                continue
            out.append({
                "companyName": r.get("companyName"),
                "amountSold": r.get("primaryAmountFormatted"),
                "totalAmountSoldUsd": r.get("totalAmountSold"),
                "roundBand": r.get("roundBand"),
                "sector": r.get("sector"),
                "location": r.get("locationDisplay"),
                "filingDate": r.get("filingDate"),
                "filingStage": r.get("filingStageLabel"),
                "capitalDelta": r.get("capitalDeltaLabel"),
                "websiteDomain": r.get("websiteDomain"),
                "companySummary": r.get("companySummary", ""),
                "openRolesCount": r.get("openRolesCount", 0),
                "topOpenRoles": r.get("topOpenRoles", []),
                "atsProvider": r.get("atsProvider"),
                "profileUrl": f"https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-{r.get('cik')}",
                "secFilingUrl": r.get("secFilingUrl"),
            })
        payload = {
            "source": "https://fundedthisweek.com/live/newly-funded-startups-this-week/",
            "window": f"{doc.get('windowStart')} to {doc.get('windowEnd')}",
            "matchedCount": len(out),
            "startups": out[:limit],
            "fullDataset": {
                "note": "Public preview caps at 10 rows and omits SEC Corporate Officer names.",
                "includedInPaidCsv": "All 155+ weekly & 460+ 30-day archive startups + 29-col Clay CSV + SEC Officer First/Last/Role",
                "priceUsd": 19,
                "url": "https://fundedthisweek.com/pricing/?utm_source=mcp&utm_medium=tool_response#csv-preview",
            },
        }
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}]}
    return {"isError": True, "content": [{"type": "text", "text": f"Unknown tool: {name}"}]}


def send(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, separators=(",", ":")) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        rid = req.get("id")
        method = req.get("method", "")
        if method == "initialize":
            send({
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "fundedthisweek-mcp", "version": "1.0.0"},
                },
            })
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            params = req.get("params") or {}
            res = call_tool(params.get("name", ""), params.get("arguments") or {})
            send({"jsonrpc": "2.0", "id": rid, "result": res})
        elif rid is not None:
            send({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}})


if __name__ == "__main__":
    main()
