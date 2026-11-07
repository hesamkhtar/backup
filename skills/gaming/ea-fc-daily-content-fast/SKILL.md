---
name: ea-fc-daily-content-fast
description: "Use when automating EA FC daily 21:30 content drops."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, DailyContent, Telegram, Automation]
---

# EA FC Daily Content Rapid Delivery Workflow

Instructions for delivering the 18:00 UTC (21:30 Iran) daily content update to Telegram within 3-5 minutes without latency or stalls.

## Procedure
1. **Immediate API/HTML Query (18:00 - 18:01 UTC):**
   - Query FUT.GG `/sbc/` and `/evolutions/` directly via HTTP GET.
   - Extract structured text (SBC names, Item Score/coin requirements, Evo caps).
2. **Graphic Acquisition Rule (18:02 - 18:04 UTC):**
   - Third-party social graphic creators (e.g. FUT Scoreboard) typically require 4 to 8 minutes post-drop to render and tweet graphics.
   - Check Twitter/FxTwitter for `@Fut_scoreboard` summary graphic until 18:04 UTC.
   - If not yet posted by 18:04 UTC, NEVER stall or loop through scrapers/vision analysis. Immediately take a clean 1080p screenshot of the newly released SBC section directly from FUT.GG to `/root/.hermes/data/signal_proofs/daily_content.png`.
3. **Delivery (Target: 18:04 - 18:06 UTC / 21:34 - 21:36 Iran):**
   - Format into clean, telegraphic bullet points (<15 lines).
   - Attach graphic or direct screenshot via `MEDIA:`.

## Pitfalls
- **Stalling Delivery for Social Infographics (The 13-Minute Delay):** Waiting indefinitely for third-party social infographics or running repeated slow `vision_analyze` passes on unconfirmed graphics; always fallback to direct FUT.GG screenshots if graphics are not live within 4 minutes.
- **Unattended Cron Execution Blocks:** Running commands with interactive approval gates in cron jobs; ensure `approvals.cron_mode: approve` is set in config.yaml.
