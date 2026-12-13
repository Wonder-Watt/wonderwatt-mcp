---
name: solar-battery-planning
description: Model Great Britain home solar and battery installation costs, payback and electricity tariffs with Wonder Watt. Use for homeowner energy planning and optional explicitly requested ROI reports.
---
# Solar and battery planning
Use the connected Wonder Watt MCP server for calculations. Inspect the actual tool schema and request only missing required inputs. Do not invent postcode, usage, tariff, export eligibility, costs or equipment. Use GBP and explicit kWh/kWp/kW units. Distinguish user-provided inputs from modelling assumptions.

- Use `estimate_uk_install_cost` for indicative installation costs.
- Use `estimate_uk_solar_battery_roi` for payback and scenario savings; present assumptions and uncertainties. Keep any report token out of the displayed reply.
- Use `compare_uk_solar_battery_tariffs` to compare eligible tariffs. Do not suggest that a tariff switch has occurred.
- Use `send_uk_roi_report` only when the user explicitly requests the detailed report, supplies a destination they control, and confirms that address and the send action. Use the token returned from the matching ROI calculation, never guess one. Do not send if the user declines. Do not enrol the recipient in marketing.

Do not claim estimates are guaranteed or that the tools can control batteries, access an energy account, switch tariffs or make purchases. Explain Great Britain scope. Avoid collecting a full street address or an email unless needed for the requested task. If a tool fails, explain the failure; do not invent results. Use the live tool output as the source for modelled figures.
