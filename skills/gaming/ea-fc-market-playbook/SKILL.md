---
name: ea-fc-market-playbook
description: "Use when trading EA FC market or automating content."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, UltimateTeam, Trading, Market, Investments, Gaming]
---

# EA FC Market Trading & Content Playbook

Operational guidelines, timing mechanics, and presentation standards for EA Sports FC Ultimate Team market trading and automated content reporting.

## Key Rules & Workflows

### 1. Daily Content Timing (UK Seasonal Clock Shift)
- EA Sports FC daily content drops strictly at **6:00 PM UK Time** (18:00 UK).
- **Seasonal UTC / Iran Time Conversion:**
  - *British Summer Time (BST - late March to late October):* 6:00 PM UK is **17:00 UTC**, which corresponds exactly to **20:30 Iran Time (UTC+3:30)**.
  - *Greenwich Mean Time (GMT - late October to late March):* 6:00 PM UK is **18:00 UTC**, which corresponds to **21:30 Iran Time (UTC+3:30)**.
- Setting daily content cron jobs to 18:00 UTC during summer/autumn delays the report by 1 hour past the 20:30 Iran drop. Always check active UK daylight savings when scheduling content tasks.

### 2. Daily Content Visual Presentation
- The user strictly requires clean, compact summary graphics (like FUT Scoreboard `@Fut_scoreboard` format or tightly cropped cards showing new SBCs, costs, and player picks) instead of wide uncropped full-page website screenshots with navigation bars.
- When social media feeds are restricted, capture `https://www.fut.gg/sbc/` with headless Chrome and crop the active SBC cards container using Python PIL before sending via `MEDIA:/path`.

### 3. Strict Player-Club Verification
- Never recommend a player for a club-specific SBC (e.g. Marquee Matchups or Showdown) without querying their active club in the live EA FC 27 database (via FUT.GG).
- Outdated real-world or previous-game transfer assumptions (e.g., Balerdi to Roma, Merlin/Rongier to Rennes) ruin investments.

### 4. Grounding Automated Predictors
- Scheduled prediction jobs (e.g., Marquee Matchups predictor) run in isolated sub-environments.
- Prompts must instruct the agent to inspect `/root/.hermes/data/ea_fc_investments.json` and verify actual upcoming weekend football fixtures to prevent generating contradictory or irrelevant matches.

### 5. Out of Packs (OOP) Timing on TOTW Inclusions
- When a popular, low-tier base gold card (e.g., Pedro Neto 81 OVR at 800-850 coins) is named in TOTW, its base card is removed from packs for 7 days.
- Do not liquidate on Wednesday evening; supply takes 48-72 hours to dry up in the market. Sell into peak scarcity between Friday evening and Sunday/Monday.

### 6. Unassigned Pile Mechanics & Hard Buy Lock
- The console `New Items` / Unassigned screen visually caps at 50 items. Additional items remain safely in the server queue and cascade into view as cards are sold or moved.
- When Transfer List is 100/100 and unassigned is full, the game blocks new purchases with a server communication error. Use Lazy Listing on the transfer list to rotate items out and recover liquidity.
