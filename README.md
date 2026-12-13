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

| Tool | What it does |
|---|---|
| `get_pricing` | Price tiers in INR (no key needed) |
| `order_property_report` | Order a report: district, taluka, village, survey/gat/CTS number |
| `get_report_status` | Status; report and PDF links when ready |
| `get_account` | Free reports left, prepaid credits, reports in progress |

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

## Support

support@docxent.com · https://docxent.com/support.html

Reports are information compiled from public and government records, not a legal opinion or title certificate.
