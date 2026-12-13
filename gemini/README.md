# Google Gemini Connected Apps — Wonder Watt

- **Apply for preview:** https://developers.google.com/connected-apps
- **Console:** https://connected.google.com/
- **Developer Mode:** https://gemini.google.com/devmode
- **Guide:** https://developers.google.com/connected-apps/gpc/perform-the-steps

## Step-by-step checklist

1. **Deploy backend & privacy updates first:**
   - Deploy `GridPickle-hetzner` (`PublicMcpController.cs`, `SolarRoiService.cs`, `WellKnownMcpChallengeController.cs`, `Program.cs`) and `WonderWatt.com` (`tos.md`).
   - Verify MCP `2025-11-25` live:
     ```bash
     python3 scripts/preflight.py --protocol 2025-11-25
     ```
2. **Preview access & app creation:**
   - Ensure your Google Connected Console account owner/admin has accepted the Connected Apps Program Agreement.
   - Choose **Create app → Connected app → MCP server**.
   - **Check category carefully** before creating (categories are immutable after creation).
   - Copy metadata from `portal-fields.json` and upload the official 512×512 Wonder Watt logo (`icon.png`).
3. **Domain verification (no code change needed):**
   - Download Google's actual challenge JSON from the console.
   - Set environment variable `McpVerification__GoogleConnectedAppsJson` on `app.wonderwatt.com` to that exact JSON string and restart/reload.
   - Verify `curl -i https://app.wonderwatt.com/.well-known/google-connected-apps` returns `HTTP/2 200` with `Content-Type: application/json` and no redirect.
   - Click **Verify domain** in the console.
4. **Cloudflare / WAF check:**
   - If Cloudflare Bot Fight Mode blocks automated fetchers on `/mcp` or `/.well-known/google-connected-apps`, allow Google's published user-triggered fetcher/agent IP ranges (`user-triggered-fetchers-google.json` and `user-triggered-agents.json`) on `app.wonderwatt.com/mcp` and `app.wonderwatt.com/.well-known/*`.
5. **Sync tools, test & submit:**
   - Set **Authorization** to `No` (all tools are public; no account required).
   - Run **Sync tools** and confirm all 4 tools appear (`send_uk_roi_report` with `destructiveHint: true`).
   - Target **GB** and **English (UK)**; enable **Gemini** first.
   - Add controlled Gmail testers, run all prompts in `docs/review-cases.json` in Gemini Developer Mode, then submit for review and publish after approval.
