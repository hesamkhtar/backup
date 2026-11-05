---
name: ea-fc-trading-v4
description: "Use when trading EA FC Ultimate Team or analyzing market."
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, UltimateTeam, Trading, Futbin, FUTGG, Fodder, Investments, Gaming]
    related_skills: [product-price-monitor, blocked-page-recovery]
---

# EA FC Ultimate Team Trading & Market Analysis

Workflow for analyzing the EA Sports FC Ultimate Team transfer market, identifying investment opportunities, and generating actionable buy/sell signals for Console (PlayStation/Xbox) and PC.

## Procedure

### 1. Identify Context & Constraints
- **Trading vs Investing (Core Distinction):**
  - *Investing:* Multi-day to multi-week holding (e.g., fodder 83-88s, discard TOTWs, Marquee Matchups predictions, weekly consumable waves). Coins remain locked until SBC drops or real-world events unfold. Focus on supply/demand macro cycles.
  - *Trading / Flipping:* Short-window execution (minutes to hours). Coins never sleep; aim for continuous hourly velocity. Includes 59th-minute sniping, open bid wins during low-traffic hours, and chemistry style arbitrage.
- **Unified Card System:** In FC 27, the legacy Rare vs Non-Rare (Common) card split is completely removed. Base Gold, Silver, and Bronze cards are unified into a single card type per tier. Never advise buying "non-rares" or "rares" — refer to base gold/silver/bronze cards and their rating/position.
- **Holographic Cards (Regular & Pristine):** FC 27 introduces ultra-rare Holographic versions of special cards (TOTW, Icons, Heroes, Promos). They share the same in-game stats as standard items but carry animated foil visuals and massive progress value for the **FUT Gallery** (unlocking Gallery Tokens). Because supply is extremely limited, they trade at heavy coin premiums and offer high-margin flip opportunities for wealthy traders.
- **Platform:** Distinguish Console (shared PS/Xbox market pool) vs PC (independent market with lower supply, different pricing, and higher volatility). Never mix console and PC pricing.
- **Leak Verification & Recency Standards:**
  - NEVER report fan-made predictions or gaming blog speculation as confirmed leaks.
  - Only report player names as leaked when directly confirmed by top-tier dataminers (FutSheriff, Fut Scoreboard) or extracted from live game code/web app assets within the active 24-48h window.
  - Always tag category: `[لیک قطعی / Confirmed Leak]` or `[پیش‌بینی / حدس و تحلیل]`.
- **Primary Visual & Pricing Source (FUT.GG):**
  - Headless Chromium captures authentic, official web screenshots from FUT.GG directly. ALWAYS pass `--disable-gpu` to prevent headless Chrome from hanging on software rendering:
    ```bash
    /root/.hermes/tools/chromium-1208/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --virtual-time-budget=3000 --window-size=1000,700 --screenshot=/root/.hermes/cache/futgg_card.png "URL"
    ```
- **Daily Content Timing & UTC Conversion:**
  - EA Sports FC daily content drops strictly at **18:00 UTC** (Wednesday TOTW, Thursday Marquee Matchups, Friday Promos, Daily SBCs/Evos).
  - In Iran standard time (UTC+3:30 without DST), **18:00 UTC = 21:30 Iran Time** (strictly 21:30, NOT 20:30).
- **Strict Meta Screening for Player Evolutions (Attacking & Goalkeeper Mandate):**
  - When analyzing and issuing signals for evolutions (such as `ST MAX 80` or `GK Max 80`), NEVER recommend slow, sluggish, or clunky cards (e.g. Pace < 78, 3★ Weak Foot, low agility/balance like Martin Terrier) solely because their rating or sub-stats technically qualify them. Price explosions occur only when competitive players genuinely want to use the card.
  - *Mandatory Attacker Meta Screening Checklist:*
    1. *Pace Ceiling Proximity:* Pace must be within 3-4 points of the evo cap (minimum 80+ Pace, unless possessing a rare Lengthy physical profile with 5★ Weak Foot like Liam Delap).
    2. *Star Rating Threshold:* Minimum 4★ Weak Foot (ideally 4★/4★ or 5★ WF). 3★ WF attackers are universally avoided by competitive players.
    3. *Mobility & Acceleration Mechanics:* Must feature high Agility/Balance (78+) with `Explosive` or controlled sprint profiles.
    4. *Meta PlayStyles:* Must carry top-tier movement or shooting traits (e.g. `Rapid`, `Quick Step`, `Relentless`, `Finesse Shot`).
    5. *Top Meta League/Nation Links:* Premier League, Bundesliga, La Liga, Serie A, or top nations (Germany, France, Brazil, England). Cards like Benedict Hollerbach (83 PAC, 4★/4★, Rapid + Quick Step) represent ideal meta candidates.
  - *Mandatory Goalkeeper Meta Screening Checklist (`GK Max 80`):*
    1. *Height Dominance:* Height must be at least 190-193 cm (e.g., Andriy Lunin 193 cm, Marcin Bułka 199 cm). Sub-188 cm goalkeepers are unplayable in competitive meta.
    2. *Rating Ceiling Closeness:* Must sit directly on or 1 point below the evo rating cap (e.g. 79-80 OVR) to maximize final post-evo attributes into the mid-80s with 90+ Reflexes.
    3. *Tier-1 Club/Nation Links:* Real Madrid, Premier League top 6, Barcelona, Bayern, PSG for instant hybrid squad chemistry.
- **Strict 4-Step Pre-Send Analysis Pipeline:**
  1. *Step A (Identity & In-Game Club):* Query and verify the exact player name, rating, in-game club, and positions in FC 27 via FUT.GG.
  2. *Step B (True Live Lowest BIN):* Extract the exact visible Lowest BIN on PlayStation from the player's specific profile page.
  3. *Step C (Mathematical Risk & Minimum +50% Target ROI):* Verify that entry is anchored near discard floor (575-750 coins for golds) with at least a 3:1 reward-to-risk ratio.
  4. *Step D (Automatic Entry Proof Archiving):* Capture a headless Chromium screenshot of the verified page and save it locally to `/root/.hermes/data/signal_proofs/<ID>_entry.png`.
- **Standalone Signal Delivery Rule (One Card Per Message):**
  - Never bundle multiple player investment signals into a single consolidated message unless the user explicitly requests an aggregate summary list.
- **Consumables Trading Cycles & Strict Pre-Content Profit Securing:**
  - *Chemistry Style Weekly Wave (Anchor, Engine, Shadow & Hunter):* Accumulate during Sunday night / Monday reward selloffs and relist during Thursday afternoon through Friday peak Weekend League squad preparation.
  - *Strict Pre-Content Scaling-Out Rule (The Anchor Crash Lesson):* When weekly consumables hit their primary target range (+40% to +50% ROI, e.g., Anchor rising from 2,000 to 2,800-2,900 coins) right before the 18:00 UTC daily content drop, NEVER hold 100% of the position hoping for extreme peaks. Unannounced repeatable consumable upgrade SBCs (such as `1 of 4 Chemistry Styles Pick`) instantly spark panic selling and crush paper gains by 40-50%. Always scale out at least 40-50% into pre-content strength to secure principal and locked profit.

### 2. Delivering Signals & Automated Reporting
- **Telegram Formatting Standards:**
  - Never mix Persian and English words in the same line without code tags. Always isolate English card names, clubs, and chem styles in code blocks (e.g., `Saliba`, `AS Roma`, `Shadow`).
  - Keep numbers, coin values, and ratings on dedicated lines.
- **Concise Daily Content Announcement Format (Telegram Channel Style):**
  When announcing live content drops at 18:00 UTC (21:30 Iran), deliver strictly ultra-concise, bite-sized bullet points without narrative prose:
  ```markdown
  📢 **محتوای رسمی امشب (تاریخ):**

  🔹 **اس‌بی‌سی‌ها (`SBCs`):**
  • `Challenge Name` (توضیح کوتاه تک‌خطی)
  • `Challenge Name` (توضیح کوتاه تک‌خطی)

  🔹 **ایوولوشن (`Evolution`):**
  • `Evolution Name` (توضیح کوتاه و شروط ورودی)
  ```
- **Concise Signal Structure:**
  ```markdown
  📢 **سیگنال: `Player/Item Name`**
  • ریتینگ و پست: XX OVR (POS)
  • باشگاه و لیگ: `Club Name` / `League Name`
  • قیمت ورود زنده (کنسول): Y کوین
  • تارگت اول: Z کوین
  • تارگت دوم: W کوین
  • افق زمانی: [Time Horizon]
  • سطح ریسک: صفر درصد / بسیار کم
  • دلیل: [1-line concise reason tag]
  ```

## Pitfalls
- **Recommending Clunky / Non-Meta Candidates for Attacking Evolutions (The Terrier Trap):** Selecting an evolution candidate solely because their rating and sub-stats fit the technical entry requirements without screening for in-game meta feel (e.g. recommending a 73-pace, 3★ weak foot card like Martin Terrier); competitive players completely avoid clunky cards in evolutions regardless of nominal stat boosts, leaving their market price frozen at discard floor. Always enforce strict meta criteria: Pace within 3-4 of cap (80+ Pace), minimum 4★/4★ or 5★ Weak Foot, high Agility/Balance (78+), explosive/lengthy sprint profiles, and meta playstyles (Rapid, Quick Step).
- **Failing to Secure +45% Chemistry Style Profits Before 18:00 UTC Daily Drops (The Anchor Crash):** Holding 100% of an unhedged consumable position through the 18:00 UTC content drop after hitting target profit (+40% to +50% ROI, e.g. Anchor reaching 2,900 coins from 2,000); unannounced repeatable consumable upgrade SBCs (like '1 of 4 Chemistry Styles Pick') instantly spark panic selling and compress paper gains by 40-50%. Always scale out and bank at least 30-50% into pre-content strength.
- **Ignoring Goalkeeper Height and Rating Cap in GK Evolutions:** Recommending goalkeepers under 190 cm or low-rated cards (e.g. 75 OVR) for `GK Max 80` evolutions; short goalkeepers let long finesse shots in regardless of stat upgrades, while low-rated cards do not reach the 84+ threshold. Always select goalkeepers with >=193 cm height who sit right at the 80 OVR cap with top-tier club links (e.g. Andriy Lunin at Real Madrid).
