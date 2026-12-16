# DocXent Property Reports – MCP server & API

[![DocXent MCP connector](https://glama.ai/mcp/connectors/com.docxent/property-reports/badges/score.svg)](https://glama.ai/mcp/connectors/com.docxent/property-reports)
[![mcptry](https://mcptry.com/badge/com.docxent/property-reports)](https://mcptry.com/servers/com.docxent/property-reports)

DocXent (https://docxent.com, operated by Docxent Digital, Dhule, Maharashtra, India) produces automated **property verification reports for agricultural and rural land in Maharashtra, India**, built from public government records. One report covers one land parcel identified by district, taluka, village and gat / survey number (the 7/12 record). Reports are delivered as a web report and an A4 PDF, typically within minutes of the order.

This repository documents the public **MCP server** (for AI agents) and the **REST API** (for software). Both are hosted by DocXent; there is nothing to install.

| | |
|---|---|
| MCP endpoint | `https://docxent.com/api/mcp` (Streamable HTTP, stateless, JSON responses) |
| MCP Registry name | `com.docxent/property-reports` (version 1.2.0) |
| Server card | https://docxent.com/api/mcp/server-card · https://docxent.com/.well-known/mcp.json |
| Glama listing | https://glama.ai/mcp/connectors/com.docxent/property-reports |
| REST API | `https://docxent.com/api/v1` · OpenAPI 3.1: https://docxent.com/openapi.json |
| Docs | https://docxent.com/developers.html · https://docxent.com/api-docs/ |
| Full reference for language models | https://docxent.com/llms-full.txt |
| Catalogs | https://docxent.com/.well-known/ai-catalog.json · https://docxent.com/.well-known/api-catalog (RFC 9727) · https://docxent.com/agents.json |

---

## What a report contains

- **Ownership:** current holders and their shares, khata number, other land of the same holder in the district (village masked).
- **History:** mutation entries and registered deeds found online.
- **Encumbrances:** loan, charge and other-rights entries on the record.
- **Litigation:** court-case flags.
- **Government action:** Gazette of India and district land-acquisition notices that list the survey number (National Highways Act s.3A, Railways Act s.20A, RFCTLARR), with S.O. number, date and Act.
- **Tenure:** restricted or Class II tenure and other transfer restrictions.
- **Maps:** satellite, cadastral and road maps with the parcel boundary and neighbouring survey numbers.
- **Location:** about 25 parameters, including distance to highways, railway, towns and district headquarters, rivers, streams and canals, terrain and slope, land use.
- **Value:** the government ready-reckoner value for the parcel.
- **Cross-checks:** owner names compared with the MahaBhunakasha record for the same hissa.
- **Scores:** a Records & Legal score and a Location score, each with the reasons behind it.
- **Legal analysis:** rule-based findings that cite the Maharashtra Land Revenue Code, the Maharashtra Tenancy and Agricultural Lands Act, the fragmentation (tukdebandi) law, the Transfer of Property Act and the Registration Act as amended up to 2026, with remedies and an action plan.
- **For the advocate:** a cross-verification worksheet listing what to obtain and check.
- **Integrity:** verification link, QR code and document fingerprint.

A masked sample is at https://docxent.com/sample-report.html.

## Who uses it

- **Banks, NBFCs, housing finance companies and co-operative banks** – a dated pre-sanction screen of the collateral before the panel advocate's title search, a re-check before disbursal, and periodic re-checks of existing security.
- **Advocates and valuers** – ready material to start a search report or valuation.
- **Buyers and sellers** – a check before signing an agreement.
- **Auction bidders** – a check before bidding on a bank or court auction property.
- **Solar, infrastructure and land-aggregation teams** – screening many parcels for acquisition notices, tenure and encumbrances.
- **Lending software (LOS/LMS) and property platforms** – integration through the API or this MCP server.

## What it is not

Not a legal title opinion, not a valuation and not a certified copy. It screens public records and flags what to check; an advocate should review title before a purchase or loan. Urban flats and city-survey (CTS) property cards are covered only from a customer-supplied card. States other than Maharashtra are not live yet.

---

## MCP server (for AI agents)

```json
{
  "mcpServers": {
    "docxent": {
      "type": "http",
      "url": "https://docxent.com/api/mcp",
      "headers": { "Authorization": "Bearer dxk_live_YOUR_KEY" }
    }
  }
}
```

The `Authorization` header is only needed for the ordering tools. On `initialize` the server returns detailed instructions describing the product, prices and the tool flow.

### Free tools (no API key)

| Tool | What it does |
|---|---|
| `get_coverage` | What the report contains, where it is available, turnaround and limits |
| `get_pricing` | Price tiers in INR |
| `list_places` | Valid districts, talukas and villages (Maharashtra) |
| `search_acquisition_notices` | Land-acquisition notices by village: S.O. number, Act, date, survey numbers |
| `find_property` | Confirms a land record exists (by gat / survey number or owner name); returns area, masked holders and a `record_id` |
| `get_sample_report` | Link to a masked sample report |
| `get_business_case` | For an organisation evaluating DocXent: volume tier, price per report, monthly and annual cost for a stated monthly volume, what each report contains, where it fits in a lending workflow, limits; optional comparison with the current cost per property |
| `request_pilot_or_quote` | Opens a commercial conversation (free 20-property pilot, custom quote, RFP or vendor form). Needs organisation, contact name and a work email; returns a reference number and sends the vendor pack to that email |

### Tools that need an API key

| Tool | What it does |
|---|---|
| `order_property_report` | Order a report: district, taluka, village, gat / survey / CTS number (pass `record_id` from `find_property`). Charged only on delivery |
| `get_report_status` | Status; web report and PDF links when ready |
| `get_account` | Free reports left, prepaid credits, reports in progress |

Resources: `docxent://coverage`, `docxent://pricing`, `docxent://sample-report`. Prompt: `verify_property` (walks an agent through a full check and asks the user before ordering).

Limits: `search_acquisition_notices` 120 calls per day per IP; `find_property` 30 per day per IP and 60 per day across all callers; `request_pilot_or_quote` 6 per day per IP and 2 per day per email.

### Try it in 10 seconds (no key)

```bash
curl -s https://docxent.com/api/mcp -H 'Content-Type: application/json' -d '{
  "jsonrpc":"2.0","id":1,"method":"tools/call",
  "params":{"name":"get_business_case","arguments":{"monthly_properties":300}}}'
```

```bash
curl -s https://docxent.com/api/mcp -H 'Content-Type: application/json' -d '{
  "jsonrpc":"2.0","id":2,"method":"tools/call",
  "params":{"name":"search_acquisition_notices","arguments":{"village":"Dahiwadi","district":"Satara"}}}'
```

More in [`examples/`](examples/): a zero-dependency Node client and a Python client.

### Typical agent flows

**Check one property for a user**
1. `list_places` → exact district, taluka, village names
2. `find_property` → confirm the record, get `record_id`
3. `search_acquisition_notices` → is the survey number in a highway or railway notice?
4. Ask the user, then `order_property_report` → order number
5. `get_report_status` → report link and PDF

**Evaluate DocXent for an organisation**
1. `get_coverage` and `get_sample_report` → what is delivered
2. `get_business_case` with the expected monthly volume → cost and fit
3. `request_pilot_or_quote` → free 20-property pilot or a quote, sent to the organisation's work email

An agent cannot pay. Payment or wallet recharge is completed by a person through a Razorpay link.

---

## REST API

```bash
curl -X POST https://docxent.com/api/v1/orders \
  -H "Authorization: Bearer dxk_live_YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"reference":"LOAN-1042","properties":[{"district":"Dhule","taluka":"Dhule","village":"Sadgaon","survey_no":"Gat 112"}]}'
```

| Method | Path | Key | Purpose |
|---|---|---|---|
| GET | `/api/v1/pricing` | No | Price tiers |
| GET | `/api/v1/account` | Yes | Free reports left, credits, reports in progress, webhook URL |
| POST | `/api/v1/orders` | Yes | Order 1–10 properties |
| GET | `/api/v1/orders` | Yes | Last 100 API orders |
| GET | `/api/v1/orders/{order_no}` | Yes | Status; `report_url` and `pdf_url` when ready |
| POST | `/api/v1/recharge` | Yes | Wallet recharge payment link |
| GET | `/api/places` | No | District, taluka and village names |
| GET | `/api/acq` | No | Acquisition notices by village |
| POST | `/api/rfp` | No | RFP / pilot / quote request |

Order statuses: `processing`, `ready`, `needs_information`, `not_found`, `failed`. Only `ready` is charged. Rate limit: 120 requests per minute per account. There is no sandbox; use the 3 free reports and the `reference` field.

### Webhooks

Events: `report.ready`, `order.needs_information`, `order.failed`, `order.payment_required`, `wallet.recharged`. Body: `{event, created_at, data}`. Signature: `X-DocXent-Signature: sha256=<hex HMAC-SHA256 of the raw body>`. Up to 3 delivery attempts.

---

## Pricing (INR, per delivered report)

| Plan | Volume | Price |
|---|---|---|
| Single | 1 | ₹299 |
| Multi-property order | 2 or more in one order | ₹269 |
| Growth | 99–250 a month (wallet) | ₹255 |
| Business | 251–500 a month (wallet) | ₹239 |
| Corporate | 501+ a month (wallet) | ₹209 |

Charged only when a report is delivered; record not found means no charge. No setup fee, no minimum commitment. Free: 3 reports with a new developer API key, and a free pilot of 20 properties for organisations (https://docxent.com/bulk-upload/ or `request_pilot_or_quote`). Get an API key at https://docxent.com/account.html (Developer API tab).

## For procurement and vendor onboarding

- Vendor profile: https://docxent.com/vendor-profile/ (JSON: https://docxent.com/vendor-profile.json)
- Trust centre: https://docxent.com/trust-center/
- Security questionnaire: https://docxent.com/security-questionnaire/ (CSV: https://docxent.com/security-questionnaire.csv)
- Corporate pricing and RFP form: https://docxent.com/corporate-pricing/
- Cost calculator: https://docxent.com/cost-calculator/
- Status: https://docxent.com/status/
- Open data on acquisition notices: https://docxent.com/api/data/acq-summary

Company facts stated plainly: legal name Docxent Digital, Dhule, Maharashtra, India; not yet an incorporated company; no phone line is published; contact is by email and support ticket.

## Free web tools

Land acquisition check, village intelligence, stamp duty calculator, land unit converter, succession share calculator, tukdebandi checker, map area tool, buying checklist and a revenue glossary: https://docxent.com/tools/

## Contact

- General and orders: support@docxent.com
- Banks, advocates, valuers, platforms: partners@docxent.com
- API and integration: api@docxent.com
- Security: security@docxent.com
- Grievance officer: grievance@docxent.com
- Support tickets: https://docxent.com/support.html

Reports are information compiled from public and government records, not a legal opinion, valuation or title certificate.
