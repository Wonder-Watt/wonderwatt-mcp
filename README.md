# Wonder Watt — UK Solar & Battery MCP Server

<p align="center">
  <img src="assets/icon.png" alt="Wonder Watt logo" width="128" height="128" />
</p>

Public, zero-auth **Model Context Protocol (MCP)** server for estimating solar panel and home battery installation costs, modelling realistic UK payback, and comparing Great Britain smart electricity tariffs directly inside **Claude**, **ChatGPT / Codex**, **Gemini**, or any Streamable HTTP MCP client.

- **Remote MCP Endpoint:** `https://app.wonderwatt.com/mcp`
- **Transport:** Streamable HTTP (JSON-RPC 2.0; MCP `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05`)
- **Authentication:** None (free public tools; no Wonder Watt account required)
- **Market Scope:** Great Britain (England, Scotland, Wales)
- **Documentation:** https://www.wonderwatt.com/tools/#mcp-server
- **Privacy & Terms:** https://www.wonderwatt.com/tos/#privacy-policy
- **Support:** https://www.wonderwatt.com/contact/ (`labs@wonderwatt.com`)

---

## Connect by Platform

### Claude (Claude.ai & Claude Code)
- **Claude.ai:** **Settings → Connectors → Add custom connector** → `https://app.wonderwatt.com/mcp` (no auth).
- **Claude Code:**
  ```bash
  claude mcp add --transport http wonder-watt https://app.wonderwatt.com/mcp
  ```
- **Directory submission assets:** [`claude/portal-fields.json`](claude/portal-fields.json), [`claude/icon.png`](claude/icon.png), [`claude/client-config.example.json`](claude/client-config.example.json).

### OpenAI (ChatGPT & Codex)
- **Portable Agent Plugin source:** [`openai/`](openai/) (`plugin.json`, `mcp.json`, `assets/icon.png`, `assets/composer.png`, `skills/solar-battery-planning/SKILL.md`).
- **Submission & demo guides:** [`openai/SUBMIT.md`](openai/SUBMIT.md), [`docs/DEMO-SCRIPT.md`](docs/DEMO-SCRIPT.md).
- **Domain verification:** `GET https://app.wonderwatt.com/.well-known/openai-apps-challenge` (configured via `McpVerification__OpenAiAppsChallenge`).

### Google Gemini (Connected Apps)
- **Console copy sheet & checklist:** [`gemini/portal-fields.json`](gemini/portal-fields.json), [`gemini/icon.png`](gemini/icon.png), [`gemini/README.md`](gemini/README.md).
- **Domain verification:** `GET https://app.wonderwatt.com/.well-known/google-connected-apps` (configured via `McpVerification__GoogleConnectedAppsJson`).

---

## Available Tools

| Tool | Read-only | Purpose |
|---|---|---|
| `estimate_uk_install_cost` | Yes | Instant (<5 ms) 2026 UK installed cost breakdown for solar-only, battery-only, or combined installs (0% UK VAT until 31 March 2027, Value/Mid/Premium tiers, scaffolding, MCS/IBG, G98 vs G99 DNO). |
| `estimate_uk_solar_battery_roi` | Yes | Half-hourly full-year payback replay (~10–20 s) using anonymised real UK home load profiles, local postcode weather, regional smart tariffs, Export MPAN uplift, DNO export limits, and Wonder Batt automation. Returns headline ROI plus a 6-hour `reportToken`. |
| `compare_uk_solar_battery_tariffs` | Yes | Ranks eligible Great Britain import and export smart tariffs (Octopus Agile, Flux, Intelligent Octopus Go, Cosy, E.ON Next Drive, Outgoing Octopus, etc.) for a postcode and system (~10–15 s). |
| `send_uk_roi_report` | No (sends email) | Optional transactional email delivering the detailed 15-year ROI breakdown report (year-by-year cashflow vs 4% Cash ISA, monthly solar/bill profile, tariff breakdown, DNO & buying checklist) only when explicitly requested by the user with their email address. |

---

## Example Prompts

- *"Estimate the cost of a 4 kWp solar system and 10 kWh home battery in Great Britain."*
- *"Model solar and battery payback for CF10 1EP, 3,500 kWh annual use, 4 kWp solar and a 10 kWh battery."*
- *"Compare electricity tariffs for a home in CF10 1EP with 4 kWp solar, a 10 kWh battery, and 3,500 kWh annual use."*

> Results are illustrative models based on historical weather and published tariff rates — not installer quotations, financial advice, or guaranteed savings.

---

## Verify Endpoint Locally

Run the included read-only preflight script (Python 3 stdlib only; never calls tools or sends email):

```bash
python3 scripts/preflight.py --protocol 2025-06-18
python3 scripts/preflight.py --protocol 2025-11-25
```

---

## Privacy & Data Handling

- No Wonder Watt account or email address is required to run cost, ROI, or tariff calculations.
- Full postcodes are resolved to coordinates and Great Britain pricing regions (`postcodes.io`), and only the postcode district (e.g. `CF10`) is logged or recorded with optional report requests.
- Optional emailed reports requested via MCP are strictly transactional — they do **not** enrol users in marketing/newsletters, and MCP inputs are never used for advertising or Meta audience matching.

See the full policy at https://www.wonderwatt.com/tos/#privacy-policy.
