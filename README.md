# FundedThisWeek Open Data — Daily SEC Form D Operating Startup Raises

> **Live Web Terminal:** [https://fundedthisweek.com](https://fundedthisweek.com)  
> **Live Weekly Brief:** [https://fundedthisweek.com/live/newly-funded-startups-this-week/](https://fundedthisweek.com/live/newly-funded-startups-this-week/)  
> **SEC Form D Benchmark Report:** [https://fundedthisweek.com/research/sec-form-d-funding-benchmark/](https://fundedthisweek.com/research/sec-form-d-funding-benchmark/) · **Funded Startups Hiring:** [https://fundedthisweek.com/funded-startups-hiring/](https://fundedthisweek.com/funded-startups-hiring/) · **Sample 6:30 AM Alert:** [https://fundedthisweek.com/sample-alert/](https://fundedthisweek.com/sample-alert/)  
> **Clay GTM Playbook:** [https://fundedthisweek.com/clay-newly-funded-startups/](https://fundedthisweek.com/clay-newly-funded-startups/) · **Crunchbase Alternative:** [https://fundedthisweek.com/crunchbase-alternative/](https://fundedthisweek.com/crunchbase-alternative/) · **Form D Tracker Guide:** [https://fundedthisweek.com/sec-form-d-tracker/](https://fundedthisweek.com/sec-form-d-tracker/)  
> **Hugging Face Dataset:** [huggingface.co/datasets/fundedthisweek/sec-form-d-operating-startups](https://huggingface.co/datasets/fundedthisweek/sec-form-d-operating-startups) · **Glama MCP:** [glama.ai/mcp/servers/DPWonder/fundedthisweek-open-data](https://glama.ai/mcp/servers/DPWonder/fundedthisweek-open-data)  
> **Licenses:** Code ([`mcp/`](mcp/), [`examples/`](examples/)) under [MIT](mcp/LICENSE) · Datasets ([`data/`](data/), `llms.txt`, `openapi.json`) under [CC BY 4.0](LICENSE) (attribution: *FundedThisWeek, fundedthisweek.com*)

Daily, verified U.S. operating-company startup raises parsed directly from official **U.S. SEC EDGAR Form D & Form D/A** filings every morning at **6:00 AM ET**.

Raw SEC Form D is ~85% hedge funds, VC funds, statutory trusts, and real estate SPVs. **FundedThisWeek** strips pooled fund noise automatically, sums strictly verified closed capital sold (never `$0`-sold target offerings), computes capital deltas vs. prior SEC Form D filings, verifies company domains, checks public Greenhouse/Ashby/Lever hiring boards, and publishes **zero personal founder PII**.

---

## Latest Verified Cohort (`2026-12-14` to `2026-12-18`)

| Metric | Verified Value |
| --- | --- |
| Raw SEC Form D / D/A Filings Scanned | **1305** |
| Pooled Funds & SPVs Stripped | **1122 (86.0% noise removed)** |
| Verified Operating Startups (Closed Sales > $0) | **150** |
| Verified Capital Sold | **$788.3M** (`$788,339,175`) |
| Median Verified Closed Raise | **$473K** |
| First-Time Form D (Stealth) Filings | **92** |
| AI & Software Operating Raises | **72** |

---

## Top Verified Operating Raises (Updated Daily 6:00 AM ET)

| Company | Sold | Stage | Sector | HQ | Filed | Signal / Delta | Domain | Hiring | Filing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Forus Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002169092) | **$176.6M** | Growth | Technology & Software | New York, NY | 2026-12-16 | First-ever SEC Form D | `forus.com` | 53 (Ashby) | [SEC](https://www.sec.gov/Archives/edgar/data/2169092/000216909226000001/xslFormDX01/primary_doc.xml) |
| [Benevity Enterprise Ltd](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002037719) | **$61M** | Growth | Other | Vancouver, British Columbia, Canada | 2026-12-14 | Prior Form D: $90.1M sold (2025-12) | `benevity.com` | 20 (Ashby) | [SEC](https://www.sec.gov/Archives/edgar/data/2037719/000095017226000265/xslFormDX01/primary_doc.xml) |
| [Better Life Health, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002060240) | **$50M** | Growth | Biotech & Healthcare | Dover, DE | 2026-12-15 | Prior Form D: $500K sold (2025-11) | — | — | [SEC](https://www.sec.gov/Archives/edgar/data/2060240/000206024026000003/xslFormDX01/primary_doc.xml) |
| [Tractian Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002165237) | **$40M** | Series B | Technology & Software | Atlanta, GA | 2026-12-17 | Prior Form D: $106.4M sold (2026-11) | `tractian.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2165237/000216523726000002/xslFormDX01/primary_doc.xml) |
| [Electroflow Technologies, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002088806) | **$34.5M** | Series B | Other | San Bruno, CA | 2026-12-18 | Prior Form D: $12.8M sold (2025-10) | `eflowtech.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2088806/000208880626000001/xslFormDX01/primary_doc.xml) |
| [Medley Therapeutics, Inc](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001907867) | **$33.2M** | Series B | Biotech & Healthcare | Laguna Hills, CA | 2026-12-16 | +$3.1M vs prior (2022-01) | `medleytx.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/1907867/000190786726000002/xslFormDX01/primary_doc.xml) |
| [Avvio Medical, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001672651) | **$28M** | Series B | Biotech & Healthcare | San Francisco, CA | 2026-12-17 | +$20.9M vs prior (2024-11) | `avviomedical.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/1672651/000167265126000001/xslFormDX01/primary_doc.xml) |
| [Federated Biologics Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002130284) | **$26.8M** | Series B | Biotech & Healthcare | Alexandria, Australia | 2026-12-15 | Prior Form D: $2.5M sold (2026-05) | `federatedbiologics.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2130284/000213028426000003/xslFormDX01/primary_doc.xml) |
| [Pageport Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002170416) | **$24.1M** | Series B | Technology & Software | Lehi, UT | 2026-12-18 | First-ever SEC Form D | `pageport.com` | 3 (Ashby) | [SEC](https://www.sec.gov/Archives/edgar/data/2170416/000217041626000001/xslFormDX01/primary_doc.xml) |
| [Beacon Photonics Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002164417) | **$22.4M** | Series B | Technology & Software | Arlington, VA | 2026-12-15 | First-ever SEC Form D | `beaconphotonics.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2164417/000216441726000001/xslFormDX01/primary_doc.xml) |
| [Archer Lewis Group, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002159337) | **$22.1M** | Series B | Other | Chicago, IL | 2026-12-15 | +$9.7M vs prior (2026-10) | `archerlewis.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2159337/000215933726000002/xslFormDX01/primary_doc.xml) |
| [Immortal Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002094266) | **$21.7M** | Series B | Other | Los Angeles, CA | 2026-12-18 | Prior Form D: $20.5M sold (2025-11) | `immortal.software` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2094266/000209426626000001/xslFormDX01/primary_doc.xml) |
| [EdenRoc Sciences LLC](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001685567) | **$20.4M** | Series B | Biotech & Healthcare | Worcester, MA | 2026-12-18 | +$11.4M vs prior (2026-12) | `edenrocsciences.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/1685567/000168556726000002/xslFormDX01/primary_doc.xml) |
| [SYNDEVRX INC](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001455364) | **$13M** | Series A | Biotech & Healthcare | Cambridge, MA | 2026-12-17 | +$6.5M vs prior (2025-12) | `syndevrx.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/1455364/000145536426000001/xslFormDX01/primary_doc.xml) |
| [Tinfoil, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002165334) | **$12.5M** | Series A | Technology & Software | San Francisco, CA | 2026-12-16 | First-ever SEC Form D | `tinfoil.sh` | 3 (Greenhouse) | [SEC](https://www.sec.gov/Archives/edgar/data/2165334/000216533426000001/xslFormDX01/primary_doc.xml) |
| [Mundane Systems, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002171043) | **$11M** | Series A | Technology & Software | Palo Alto, CA | 2026-12-18 | First-ever SEC Form D | `mundane.co` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2171043/000217104326000001/xslFormDX01/primary_doc.xml) |
| [Circadian Health, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002123603) | **$10.9M** | Series A | Biotech & Healthcare | West Palm Beach, FL | 2026-12-15 | +$2.2M vs prior (2026-06) | `circadianhealth.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2123603/000212360326000004/xslFormDX01/primary_doc.xml) |
| [Archimedes Vascular, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002169698) | **$9.4M** | Series A | Biotech & Healthcare | Irvine, CA | 2026-12-14 | First-ever SEC Form D | `archimedesvascular.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2169698/000216969826000001/xslFormDX01/primary_doc.xml) |
| [EdenRoc Sciences LLC](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001685567) | **$9M** | Series A | Biotech & Healthcare | Worcester, MA | 2026-12-18 | Prior Form D: $20.4M sold (2026-12) | `edenrocsciences.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/1685567/000168556726000003/xslFormDX01/primary_doc.xml) |
| [Arrive Accounting, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002167472) | **$8.8M** | Series A | B2B & Business Services | Parkland, FL | 2026-12-15 | First-ever SEC Form D | `arrive.com` | 66 (Ashby) | [SEC](https://www.sec.gov/Archives/edgar/data/2167472/000216747226000002/xslFormDX01/primary_doc.xml) |
| [Beckley Clinical, P.B.C.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002134887) | **$8.6M** | Series A | Biotech & Healthcare | Nashua, NH | 2026-12-16 | Prior Form D: $2M sold (2026-12) | — | — | [SEC](https://www.sec.gov/Archives/edgar/data/2134887/000213488726000002/xslFormDX01/primary_doc.xml) |
| [Apogee Semiconductor, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0001938088) | **$8.5M** | Series A | Technology & Software | Plano, TX | 2026-12-16 | +$7M vs prior (2026-09) | — | — | [SEC](https://www.sec.gov/Archives/edgar/data/1938088/000193808826000003/xslFormDX01/primary_doc.xml) |
| [Mainstay Healthcare SunState Central, LLC](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002166538) | **$8.1M** | Series A | Industrial & Manufacturing | Auburndale, FL | 2026-12-18 | First-ever SEC Form D | — | — | [SEC](https://www.sec.gov/Archives/edgar/data/2166538/000216653826000001/xslFormDX01/primary_doc.xml) |
| [Acclaim Software, Inc.](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002165715) | **$7.4M** | Series A | Technology & Software | Austin, TX | 2026-12-16 | First-ever SEC Form D | — | — | [SEC](https://www.sec.gov/Archives/edgar/data/2165715/000216571526000001/xslFormDX01/primary_doc.xml) |
| [Two Daughters Entertainment Ltd](https://fundedthisweek.com/live/newly-funded-startups-this-week/#cik-0002001769) | **$6.3M** | Series A | Other | London, United Kingdom | 2026-12-18 | +$2.9M vs prior (2025-10) | `twodaughtersentertainment.com` | — | [SEC](https://www.sec.gov/Archives/edgar/data/2001769/000200176926000001/xslFormDX01/primary_doc.xml) |

*View all 150 verified operating startups, interactive filters, and clickable filing dossiers at [https://fundedthisweek.com/live/newly-funded-startups-this-week/](https://fundedthisweek.com/live/newly-funded-startups-this-week/).*

---

## Direct Files & Live Endpoints

- **Clay / Apollo / HubSpot CSV (24 columns):** [`data/clay-ready-operating-raises.csv`](data/clay-ready-operating-raises.csv) | Live: `https://fundedthisweek.com/data/clay-ready-operating-raises.csv`
- **Weekly JSON Benchmark + Raises:** [`data/newly-funded-this-week.json`](data/newly-funded-this-week.json) | Live: `https://fundedthisweek.com/data/newly-funded-this-week.json`
- **RSS 2.0 Live Feeds:** [`https://fundedthisweek.com/feed.xml`](https://fundedthisweek.com/feed.xml) (All Raises) · [`https://fundedthisweek.com/ai-feed.xml`](https://fundedthisweek.com/ai-feed.xml) (AI & Software)
- **OpenAPI 3.1 Spec (Custom GPTs & Agents):** [`https://fundedthisweek.com/openapi.json`](https://fundedthisweek.com/openapi.json)
- **Zero-Dependency MCP Server (Claude / Cursor / Windsurf):** [`mcp/fundedthisweek_mcp.py`](mcp/fundedthisweek_mcp.py)
- **Python Clay / Outbound Quickstart (stdlib only):** [`examples/clay_sec_form_d_quickstart.py`](examples/clay_sec_form_d_quickstart.py)
- **n8n Slack / Clay Workflow Template:** [`examples/n8n_sec_form_d_slack_workflow.json`](examples/n8n_sec_form_d_slack_workflow.json)
- **AI Agent Context:** [`llms.txt`](llms.txt) · [`llms-full.txt`](llms-full.txt)

### Quickstart: Plug Into Claude Desktop / Cursor (MCP Server)

Run directly with [`uv`](https://docs.astral.sh/uv/) (no clone required; queries the public top-20 weekly preview JSON and feed status):

```json
{
  "mcpServers": {
    "fundedthisweek": {
      "command": "uvx",
      "args": ["git+https://github.com/DPWonder/fundedthisweek-open-data"]
    }
  }
}
```

Or run the local stdlib script directly:

```json
{
  "mcpServers": {
    "fundedthisweek": {
      "command": "python3",
      "args": ["/path/to/fundedthisweek-open-data/mcp/fundedthisweek_mcp.py"]
    }
  }
}
```

### Quickstart: Load in Python (`pandas`)

```python
import pandas as pd

url = "https://fundedthisweek.com/data/clay-ready-operating-raises.csv"
df = pd.read_csv(url)
print(df[["Company Name", "Website Domain", "Amount Formatted", "Round Band", "Live Open Roles"]].head(10))
```

### Quickstart: Import into Clay (Free, 2 Minutes)

1. Download `https://fundedthisweek.com/data/clay-ready-operating-raises.csv` (or grab [`data/clay-ready-operating-raises.csv`](data/clay-ready-operating-raises.csv) from this repo).
2. In Clay, click **Create New Table → Import from CSV** and map `Website Domain` as your primary enrichment key.
3. Filter by `Capital Delta USD > 0`, `Filing Stage = First-Time Form D`, or `Live Open Roles > 0` before enriching decision-makers.

---

## Zero-PII & Compliance Guarantee

- **Included:** Public business-entity metadata only (legal company name, verified website domain, CIK, accession number, city/state/country, sector, verified capital sold, offering target, SEC filing delta, public ATS job count, and official EDGAR URL).
- **Never stored or published:** Personal executive/director names (`relatedPersonsList`), signatory blocks, residential street addresses, or personal phone numbers.
- **Want SEC Corporate Officer First & Last Names (29-col CSV) + 215+ Rolling 30-Day Archive CSV?** Grab the **\$19 one-time pack** or **$49/mo 6:30 AM ET Pro** at [https://fundedthisweek.com/pricing/](https://fundedthisweek.com/pricing/) — or compare vs legacy tools at [https://fundedthisweek.com/pitchbook-alternative/](https://fundedthisweek.com/pitchbook-alternative/), [https://fundedthisweek.com/harmonic-alternative/](https://fundedthisweek.com/harmonic-alternative/), and [https://fundedthisweek.com/crunchbase-alternative/](https://fundedthisweek.com/crunchbase-alternative/).
