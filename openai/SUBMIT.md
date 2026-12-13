# OpenAI (ChatGPT / Codex) — Wonder Watt Submission

- **Submission guide & dashboard:** https://developers.openai.com/plugins/deploy/submission
- **Upload file:** `wonderwatt-openai-upload-ready.zip` (portable Agent Plugins root: `plugin.json`, `mcp.json`, `assets/icon.png` 512×512, `assets/composer.png` 128×128, `skills/solar-battery-planning/SKILL.md`).

## Step-by-step checklist

1. **Deploy backend & privacy updates first:**
   - Deploy `GridPickle-hetzner` (`PublicMcpController.cs`, `SolarRoiService.cs`, `WellKnownMcpChallengeController.cs`, `Program.cs`) and `WonderWatt.com` (`tos.md`).
2. **Account & project prerequisites:**
   - Verify your OpenAI developer/business identity, select a global-data-residency project, and ensure Apps Management Write permissions.
3. **Upload the ZIP:**
   - Upload `wonderwatt-openai-upload-ready.zip` (NOT the master all-platforms ZIP).
   - Confirm category (`Lifestyle` is prefilled; adjust if OpenAI offers a closer Home/Energy category).
   - Confirm Great Britain (`GB`) targeting.
4. **Domain verification (no code change needed):**
   - Copy the exact plaintext challenge token from the OpenAI portal.
   - Set environment variable `McpVerification__OpenAiAppsChallenge` on `app.wonderwatt.com` to that exact token and restart/reload.
   - Verify `curl -i https://app.wonderwatt.com/.well-known/openai-apps-challenge` returns `HTTP/2 200` with `Content-Type: text/plain` and exact plaintext body (no redirect).
   - Note: If Cloudflare Bot Fight Mode blocks OpenAI's verifier/scanner on `/.well-known/openai-apps-challenge` or `/mcp`, add a WAF Skip rule for those paths.
5. **Scan tools & run all 8 prefilled review cases:**
   - Run **Scan Tools** in the dashboard; confirm all 4 tools, titles, and annotations (`send_uk_roi_report` has `destructiveHint: true`).
   - Run all 5 positive and 3 negative review cases prefilled in `plugin.json` (using a controlled mailbox for case 5).
6. **Record & attach walkthrough video:**
   - Follow `DEMO-SCRIPT.md` to record a short live walkthrough (synthetic postcode `CF10 1EP`, controlled mailbox, showing explicit confirmation before sending and declining a send).
   - Host at a reviewer-accessible URL and enter it in the portal (`review.demo_recording_url`).
7. **Submit & publish after approval.**
