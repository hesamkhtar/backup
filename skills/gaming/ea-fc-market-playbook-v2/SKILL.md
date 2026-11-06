---
name: ea-fc-market-playbook-v2
description: "Use when trading EA FC 27 live cards or high-risk setups."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, Trading, MarketPlaybook, HighRisk, Gaming]
    related_skills: [ea-fc-trading, ea-fc-pro-market-playbook]
---

# EA FC Market Playbook v2: High-Risk Setups, Macro Alerts & Bot Architecture

Operational reference for live market trading in EA Sports FC Ultimate Team.

## 1. High-Risk Trading Protocol (#ریسکی)
- The user explicitly authorizes high-risk trades when asymmetric 2x to 4x upside potential is identified.
- Setup types:
  - Speculative Live Cards (RTTK / Showdown) entering key European fixtures.
  - Price-capped or extinct Evolution candidates (3,000 to 25,000 coins) ahead of PR updates.
  - Short-squeeze flips on low-supply promo cards during panic dumps.
- Mandatory Format:
  - Header must include `⚠️ #ریسکی`.
  - State the technical catalyst, realistic upside target, and a strict Stop-Loss price level.

## 2. Dual Signal Modes
- Mode 1 (Micro Single-Card): Targeted card with verified lowest BIN and hydrated screenshot proof.
- Mode 2 (Macro Bulk Alert): Whole rating tier call (e.g. sweep 86s under 4,500 coins ahead of an Icon/Hero SBC).

## 3. 5-Sector Anti-Monoculture Engine
- Prevent single-tier fodder fatigue by rotating across:
  1. High-Pace Meta Evo candidates (<800 coins, 82+ PAC, 4★/5★ WF/SM).
  2. Silver & Discard Derby Gems for Marquee Matchups (3x to 5x ROI).
  3. Out of Packs (OOP) base cards (7-day supply freeze).
  4. Manager League Modifiers & Consumables (EFL/MLS/ROSHN, extinct managers).
  5. Score Fodder (84s/85s) only during deep discounts (<850 coins). Maximum 1 fodder call per 4 scanner runs.

## 4. Bot Architecture (bot.json)
- Full production configuration, trading laws, schedules, and scanner sectors are defined in `/root/backup_repo/bot.json` and mirrored in `/root/.hermes/bot.json`, version-controlled and auto-synced to GitHub repo `hesamkhtar/backup`.
