# DocXent Property Reports – MCP server & API

[![mcptry](https://mcptry.com/badge/com.docxent/property-reports)](https://mcptry.com/servers/com.docxent/property-reports)

DocXent is building India's property verification platform. A DocXent Property Report is compiled from government land records and screens a property on 45+ parameters: owners, mutation history, loans and charges, court cases, land acquisition notices, planning and zoning, maps and nearby risks (rivers, drains, canals, power lines). It gives two scores (Records & Legal, Location) and a plain-language legal analysis with an action plan. Live today for Maharashtra; more states are being added.

- Website: https://docxent.com
- Developer docs: https://docxent.com/developers.html
- OpenAPI: https://docxent.com/openapi.json
- MCP Registry name: `com.docxent/property-reports`

## MCP server (for AI agents)

Remote server, Streamable HTTP: `https://docxent.com/api/mcp`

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

### Free tools (no API key)

| Tool | What it does |
|---|---|
| `get_coverage` | What the report contains, where it is available, limits |
| `get_pricing` | Price tiers in INR |
| `list_places` | Valid districts, talukas and villages (Maharashtra) |
| `search_acquisition_notices` | Gazette of India land-acquisition notices by village: S.O. number, Act, date, survey numbers |
| `find_property` | Confirms a land record exists (by gat / survey number or owner name); returns area, masked holders and a `record_id` |
| `get_sample_report` | Link to a masked sample report |

### Tools that need an API key

| Tool | What it does |
|---|---|
| `order_property_report` | Order a report: district, taluka, village, survey/gat/CTS number (pass `record_id` from `find_property`) |
| `get_report_status` | Status; report and PDF links when ready |
| `get_account` | Free reports left, prepaid credits, reports in progress |

The server also exposes resources (`docxent://coverage`, `docxent://pricing`, `docxent://sample-report`) and a prompt, `verify_property`, that walks an agent through a full check.

Machine-readable server card: https://docxent.com/api/mcp/server-card · https://docxent.com/.well-known/mcp.json

### Try it in 10 seconds (no key)

```bash
curl -s https://docxent.com/api/mcp -H 'Content-Type: application/json' -d '{
  "jsonrpc":"2.0","id":1,"method":"tools/call",
  "params":{"name":"search_acquisition_notices","arguments":{"village":"Dahiwadi","district":"Satara"}}}'
```

More in [`examples/`](examples/): a zero-dependency Node client and a Python client.

### Typical agent flow

1. `list_places` → exact district, taluka, village names
2. `find_property` → confirm the record, get `record_id`
3. `search_acquisition_notices` → is the survey number in a highway or railway notice?
4. `order_property_report` → order number
5. `get_report_status` → report link and PDF

## REST API

```bash
curl -X POST https://docxent.com/api/v1/orders \
  -H "Authorization: Bearer dxk_live_YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"reference":"LOAN-1042","properties":[{"district":"Dhule","taluka":"Dhule","village":"Sadgaon","survey_no":"Gat 112"}]}'
```

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/v1/pricing` | Price tiers |
| GET | `/api/v1/account` | Balance |
| POST | `/api/v1/orders` | Order 1–10 properties |
| GET | `/api/v1/orders` | Last 100 API orders |
| GET | `/api/v1/orders/{order_no}` | Status and links |
| POST | `/api/v1/recharge` | Wallet recharge payment link |

You are charged only when a report is delivered. If a record cannot be found online, no credit is used.

## Webhooks

Events: `report.ready`, `order.needs_information`, `order.failed`, `order.payment_required`, `wallet.recharged`. Each request carries `X-DocXent-Signature: sha256=HMAC(secret, body)`.

## Pricing (INR, per report)

| Plan | Reports per recharge | Price |
|---|---|---|
| Single | 1 | ₹299 |
| Bulk | 2–98 | ₹269 |
| Growth | 99–250 | ₹255 |
| Business | 251–500 | ₹239 |
| Corporate | 501+ | ₹209 |

Limited-period offer prices, not a long-term contract. Get an API key at https://docxent.com/account.html (Developer API tab).

## Free web tools

- Land acquisition notice check: https://docxent.com/tools/land-acquisition-check.html
- Stamp duty calculator, land unit converter, buying checklist and more: https://docxent.com/tools/
- For lenders (collateral pre-check): https://docxent.com/lenders.html

## Support

support@docxent.com · https://docxent.com/support.html

Reports are information compiled from public and government records, not a legal opinion or title certificate.
