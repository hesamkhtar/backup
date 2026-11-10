---
name: ea-fc-leak-trading
description: "Use when verifying, broadcasting, and trading EA FC leaks."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, Trading, Leaks, Datamining, OOP, Evolutions, Gaming]
    related_skills: [ea-fc-trading, ea-fc-fast-trading]
---

# EA FC Leaks Verification, Dual-Topic Synchronization & Market Conversion

Procedures for validating, broadcasting, and trading verified datamined leaks in EA Sports FC Ultimate Team (Console PS5/Xbox).

## When to Use
Use when:
- Scraping, verifying, and monitoring real-time leaks from primary dataminers (FutSheriff, Fut Scoreboard, DetectiveFUT, fifa_romania).
- Synchronizing leak announcements with Topic 157 (`🚨 اخبار و لیک‌های قطعی`) and buy signals with Topic 6 (`📢 سیگنال‌های خرید`).
- Converting datamined evolutions, promos, or player SBCs into discard-floor market entries before mainstream hype.

## 1. Dual-Topic Synchronization Architecture
Whenever a fresh, confirmed leak is detected:
1. **Topic 157 Announcement (🚨 اخبار و لیک‌های قطعی):**
   - Immediately dispatch the verified leak with its official teaser/render image to Thread 157 via Telegram Bot API `sendPhoto`.
   - Never keep the dedicated leaks channel silent when a leak is discovered.
   - Required Format:
     ```markdown
     🚨 **اخبار و لیک‌های قطعی: [موضوع ایونت/اولوشن/SBC]**
     • منابع معتبر: `FutSheriff` / `DetectiveFUT`
     • وضعیت: قطعی و افشا شده
     • جزئیات: [خلاصه استتس، ریتینگ یا الزامات]
     💡 تحلیل مارکت: [اثر احتمالی روی کارت‌ها و فادرها]
     ```
2. **Topic 6 Buy Signal Conversion (📢 سیگنال‌های خرید):**
   - Translate the leak into 1 high-conviction buy signal:
     - *Big Player SBC:* Signal the corresponding drained fodder rating tier (84, 86, 87).
     - *Promo Squad:* Identify base cards leaving packs (Out of Packs - OOP) and signal the base card at discard floor.
     - *Evolution Leaks (The Sub-Stat Trap & Two-Stage Protocol):*
       - *The Sub-Stat Trap:* Early graphic leaks only reveal general criteria (e.g. `Max 80 OVR`, `CAM/CM`) without secondary ceilings (Max Pace, Max Dribbling, PlayStyle+ limits). NEVER issue buy signals on inflated meta cards during the early teaser phase; if EA sets a conservative Pace cap (e.g. 78 PAC), cards with 82+ Pace become disqualified, crashing their price.
       - *Stage 1 (Discard-Floor Stocking):* Recommend club-stocking 2-3 copies of super-meta cards trading strictly at discard floor (650-750 coins for golds) that comfortably fit conservative limits. Downside risk is 0 coins due to quick-sell floor.
       - *Stage 2 (Evo Rush & Chains at 21:30 Drop):* The moment exact in-game code and evolution chains (e.g. silver/bronze chains via active evos like `Underdog Run`) are finalized at 18:00 UTC (21:30 Iran), dispatch immediate sniping signals to Topic 196 (`🎯 ترید سریع و اسنایپ`) to front-run extinction.
   - Dispatch the buy signal with live Lowest BIN screenshot proof to Thread 6.

3. **Handling In-Group Q&A in Topic 157 (The Silent DM Rule):**
   Topic 157 is strictly a broadcast-only feed for verified datamined leaks. When a user asks strategic questions, requests card analysis, or initiates a conversation inside Thread 157 and asks to receive the answer in private:
   - Dispatch the comprehensive analytical response directly to the user's private Telegram chat ID via Telegram Bot API `sendMessage`.
   - Concurrently terminate the group turn with `[SILENT]` so Topic 157 remains 100% free of chat clutter.

## 2. Leak Verification & Recency Gates
- **Anti-Stale / In-Game Cross-Check:** Before broadcasting any leaked SBC, evolution, or promo card, verify against the live in-game database (`/sbc/`, active evolutions, and player profiles). If the challenge or card is already active in the game, it is live content, not an upcoming leak. Never broadcast previously released content as a new leak.
- **24-48h Recency Gate:** Only broadcast leaks verified within the preceding 24-48 hours. Residual or deprecated code strings from launch or previous campaigns must never be treated as upcoming content.
- **Source Verification:** Only cite tier-1 dataminers (`FutSheriff`, `Fut Scoreboard`, `DetectiveFUT`, `fifa_romania`). Never cite generic SEO blog predictions or fan concepts.
- **Anti-Hotlinking Asset Handling:** When downloading leak images from CDN endpoints (such as `futfc.gg`), pass the `Referer: https://futfc.gg/` header to bypass HTTP 403 Forbidden protections.

## Pitfalls
- **Treating Confirmed Leaks as Buy-Signal-Only Fuel While Leaving the Leaks Channel Silent:** Converting a leak into a buy signal for Topic 6 while omitting the actual leak announcement and graphic in Topic 157; this creates user disconnect where buy signals cite unverified leak claims. Always execute dual dispatch.
- **Reporting Live/Released Content as Upcoming Leaks (The Stale Article Trap):** Scraping blog or news sites and broadcasting cards as upcoming leaks without first checking the live in-game database (`/sbc/` and active packs); blogs retain articles from prior days whose SBCs have already dropped into the game.
- **Splitting Image and Caption into Two Dispatches:** Sending leak text and images as separate messages; always combine them into a single `sendPhoto` call with caption under 1024 characters.
