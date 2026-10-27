---
name: ea-fc-trading
description: "Use when trading EA FC Ultimate Team or analyzing market."
version: 1.7.0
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
  - *Investing:* Multi-day to multi-week holding (e.g., fodder 84-88s, discard TOTWs, Marquee Matchups predictions). Coins remain locked until SBC drops or real-world events unfold. Focus on supply/demand macro cycles.
  - *Trading / Flipping:* Short-window execution (minutes to hours). Coins never sleep; aim for continuous hourly velocity. Includes 59th-minute sniping, open bid wins during low-traffic hours, and chemistry style arbitrage.
- **Unified Card System:** In FC 27, the legacy Rare vs Non-Rare (Common) card split is completely removed. Base Gold, Silver, and Bronze cards are unified into a single card type per tier. Never advise buying "non-rares" or "rares" — refer to base gold/silver/bronze cards and their rating/position.
- **Holographic Cards (Regular & Pristine):** FC 27 introduces ultra-rare Holographic versions of special cards (TOTW, Icons, Heroes, Promos). They share the same in-game stats as standard items but carry animated foil visuals and massive progress value for the **FUT Gallery** (unlocking Gallery Tokens). Because supply is extremely limited, they trade at heavy coin premiums and offer high-margin flip opportunities for wealthy traders.
- **Hero Restructuring & FUT Gallery Roster (Hall of FUT vs Promoted Icons vs Removed Heroes):**
  - *Promoted to Icons:* Top legacy Heroes like `Lúcio` (90) and `Yaya Touré` (89) have been promoted to the official Icon roster and no longer exist as Hero cards.
  - *Shifted to Hall of FUT (FUT Gallery Token Store):* Former Heroes and iconic cult cards have been moved into the `Hall of FUT` category inside the FUT Gallery Token Store (unlocked via Gallery Tokens, non-market untradeable base items). Includes: `Victor Ibarbo` (84), `Seydou Doumbia` (84), `Gervinho` (84), `Micah Richards` (85), `Antonio Valencia` (85), `Fredy Guarín` (84), `Aiden McGeady` (84), `Hulk` (85), `Alexandre Pato` (85), `David Luiz` (85), `Mario Balotelli` (85), `Theo Walcott` (85), `Marouane Fellaini` (85), `Jakub Błaszczykowski` (85), `Adebayo Akinfenwa` (84), `Loïc Rémy` (84), `Emmanuel Emenike` (84), `Eljero Elia` (84), and `Giovani dos Santos` (84).
  - *Temporarily Hidden / Excluded from Launch Base Roster:* Certain fan-favorite Heroes from prior editions (`Tomas Brolin`, `Włodzimierz Smolarek`, `Sidney Govou`, `Lars Ricken`, `Mohammed Noor`, `Aleksandr Mostovoi`) are absent from the launch database. Their 3D starheads and assets remain in client files; EA holds them back to introduce via later seasonal Gallery Token Store updates or campaign promos.
- **Platform:** Distinguish Console (shared PS/Xbox market pool) vs PC (independent market with lower supply, different pricing, and higher volatility). Never mix console and PC pricing.
- **Leak Verification & Recency Standards:**
  - NEVER report fan-made predictions or gaming blog speculation (e.g., sportsdunia, clickbait blogs) as confirmed leaks.
  - Only report player names as leaked when directly confirmed by top-tier dataminers (FutSheriff, Fut Scoreboard) or extracted from live game code/web app assets.
  - **Verify Recency (24-48h Filter):** Never cite datamined evolution or promo strings without verifying they were extracted within the current active 24-48 hour window. Game clients frequently contain residual or deprecated strings from launch/previous months; presenting stale residual assets as imminent upcoming content leads to wasted capital.
  - **Always Explicitly Tag Category:** Every recommendation/signal must carry an unmistakable tag:
    - `[لیک قطعی / Confirmed Leak]` for verified datamined assets.
    - `[پیش‌بینی / حدس و تحلیل]` for market hypotheses, predictions, or community expectations, ensuring the user never mistakes speculation for a factual leak.
- **Security Guardrail on User Credentials & Web App Access:**
  - Never accept, request, or handle user account passwords, email logins, or EA Web App session tokens in chat.
  - When users request club, squad, or transfer list analysis, direct them to use **public shareable squad URLs** (e.g., FUT.GG or Futbin Share links) or direct camera screenshots. Never attempt to log into user accounts.
- **Closed Network & Discord Leaks Routing:**
  - Proprietary trading Discord channels (e.g. FutSheriff, Donk, RunTheFUTMarket VIP discs) are closed communities.
  - Leaked cards, SBC requirements, and Evo criteria originating in Discord cascade to Twitter/X feeds and Reddit within 1-3 minutes. Monitor high-frequency public reflection endpoints rather than attempting authentication into closed Discord servers.
- **Hall of FUT / Gallery Token Reward Card Analysis:**
  - Special player rewards unlocked via Gallery Tokens (e.g., `Base Hall of FUT` cards like Aiden McGeady) frequently feature novelty traits (e.g., 5★ Skill Moves, Trickster+, iconic animations).
  - Differentiate clearly between **Fun / Nostalgia / Rush Mode Meta** (high agility, 5★ skills, Trickster+) versus **Weekend League Competitive Meta** (requires 80+ stamina, elite shooting/defending, and physical presence).
- **Primary Visual & Pricing Source (FUT.GG):**
  - Unlike FUTBIN which blocks headless browsers with Cloudflare Turnstile, **FUT.GG** (`https://www.fut.gg/players/...`) renders without bot walls.
  - Headless Chromium captures authentic, official web screenshots from FUT.GG directly. ALWAYS pass `--disable-gpu` to prevent headless Chrome from hanging on software rendering:
    ```bash
    /root/.hermes/tools/chromium-1208/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --hide-scrollbars --virtual-time-budget=3000 --window-size=1150,720 --screenshot=/root/.hermes/cache/futgg_card.png "URL"
    ```
  - This captures the 100% genuine live page: authentic card, exact stats/playstyles, live Lowest BIN, recent sales history, and price momentum.
  - NEVER fabricate, simulate, or generate fake HTML cards. Always capture the real, authentic web page from FUT.GG.
- **Official FUT.GG Card Visual Delivery (Strict Anti-Fabrication Rule):**
  - Never fabricate, mock up, or simulate card images using custom HTML or scripts. The user strictly expects genuine, official screenshots directly from trusted database sources.
  - Send the real screenshot via Telegram native media syntax: `MEDIA:/root/.hermes/cache/futgg_card.png`.
- **Standalone Signal Delivery Rule (One Card Per Message):**
  - Never bundle multiple player investment signals into a single consolidated message unless the user explicitly requests an aggregate summary list.
  - Deliver each signal as its own dedicated standalone message.
- **Daily Content Timing & UTC Conversion (Avoid Timezone Miscalculations):**
  - EA Sports FC daily content drops strictly at **18:00 UTC** (Wednesday TOTW, Friday Promos, Daily SBCs/Evos).
  - Always dynamically check current UTC time against 18:00 UTC rather than relying on mental math.
  - In Iran standard time (UTC+3:30 without DST), **18:00 UTC = 21:30 Iran Time** (NOT 20:30). Miscalculating 18:00 UTC as 20:30 causes missed content drops and false countdowns.
- **Strict Day & UTC Time Programmatic Verification:**
  - Never guess the current day of the week or local time relative to content drops. Always verify the current UTC date and day programmatically via Python (`datetime.now(timezone.utc)`) before making claims about content release schedules or countdowns.
- **Marquee Matchup Investor Dumping & Loose Requirement Traps:**
  - *The Investor Oversupply Crash:* When a marquee fixture (such as El Clásico, Chelsea vs Spurs, or a major derby) is widely anticipated across the community, hundreds of thousands of traders hoard the exact same 81-82 rated base cards (e.g., Brahim Díaz, Pedro Neto, Kudus). Right at release (18:00 UTC), massive simultaneous dumping floods the market, creating extreme panic undercutting that drops prices by 15-35% in the first 1-2 hours.
  - *Loose Rating Requirements:* If EA sets loose team requirements (e.g., "Min. 2 players from club" but "Team Rating: Min. 75"), SBC solvers satisfy the club requirement with 75-77 discard filler, leaving 81-82 cards completely unbought.
  - *Execution Rule:* Sell Marquee Matchup investments *into the pre-content hype window* (1-2 hours before release), OR if held into the drop and dumped, strictly instruct the user NOT to panic-sell into the first 1-2 hours of peak undercut. Wait for the initial panic wave to clear or exit via discard/quick-sell if entered at discard floor.
- **Fodder Ratio Divergence & 84 vs 85 Spread Opportunities:**
  - *Mechanism:* When major promo SBCs heavily inflate high-tier fodder (86s to 5,500+, 87s to 7,500+, 88s to 13k+, 89s to 23k+), 84s frequently lag at discard floor (700-750 coins) due to immense Friday/Saturday promo pack openings. When 85s reach 2,800+ while 84s sit at 700 coins (a 4x spread), 84s become mathematically the single most cost-effective cards for score-based and rating-based repeatable SBCs (such as `81+ TOTW 1-6 Upgrade` or repeatable player picks).
  - *Execution:* Accumulate discard 84s (700-750 coins) during Saturday pack floods. As pack opening drops off and repeatable upgrade SBCs release across Sunday-Tuesday, the price disparity violently corrects, lifting 84s to 1,400-1,800 coins (+100% to +140% ROI) with zero downside.
- **Promo Base Out-of-Packs (OOP) Scarcity Trajectory (Cristiano Ronaldo Archetype):**
  - When an existing high-demand gold card receives an active special promo card in packs (e.g. Cristiano Ronaldo getting an 89 Ultimate Scream item), its base gold card leaves packs for the full 7-day campaign.
  - *Supply Cut Lag:* In the first 24 hours (Friday night to Saturday morning), mass pack openings and casual panic selling mask the supply cut, keeping base prices deceptively low (1,100-1,300 coins).
  - *Execution Rule:* Never sell an active promo OOP gold card on Friday night. The structural supply drought manifests between Sunday night and Tuesday as existing market inventory is depleted by daily SBCs and team builders. Hold for targets of +100% to +150% (e.g., 2,200-2,800+ coins).
- **Mid-Tier Active Promo Card Depreciation Trap (The 48-Hour In-Packs Bleed):**
  - *Trap:* Buying 84-86 rated active promo cards (e.g. Ultimate Scream 85 Emre Mor at 30k-37k) on Friday or Saturday under the assumption they will rise due to hype or agility stats.
  - *Mechanism:* Pack supply runs relentlessly through Saturday lightning rounds, Sunday 08:30 UTC Squad Battles rewards, and Sunday evening Weekend League reward claims. Supply for non-elite, non-top-5 league 85-rated promo cards in packs continuously expands, driving prices from 30k-35k down to 18k-22k by Monday/Tuesday.
  - *Execution Rule:* Never invest in active, non-extinct promo cards during their first 48 hours in packs. If a card possesses viral meta traits, wait strictly for the Sunday midnight / Monday morning supply trough before considering a flip entry.
- **Single-Basket Risk in Secondary Derbies:**
  - EA regularly omits expected secondary derbies (e.g. skipping Süper Lig's Intercontinental Derby). Never allocate more than 20-30% of a portfolio to an unconfirmed secondary derby. Always anchor entries at discard floor (575-650 coins) so capital is 100% reclaimable via quick-sell if omitted.
- **Scraped Price Sanitization & Regex Trap on FUT.GG:**
  - Never parse raw `price:` tags from internal hydration scripts or minified JSON on FUT.GG player pages without verifying against the visible `Lowest BIN` or `cheapest-by-rating` tables. Internal script objects frequently hold stale cached ranges, alternate platform prices, or arbitrary IDs (e.g. reporting 1,500 coins on a 650-coin card).
  - *Sanity Gate:* If an SBC or catalyst has not dropped, discard cards CANNOT be up 150-250%.
- **Daily Content Visuals (FUT Scoreboard / Clean Infographics):**
  - For daily 21:30 Iran content drops (18:00 UTC), the user strictly prefers the official, clean summary graphics from **FUT Scoreboard (@Fut_scoreboard)** (which show the new SBCs, costs, and player picks in a compact graphical card format) rather than full-page browser screenshots.
  - Search Twitter/X or web for @Fut_scoreboard's latest daily graphic post and embed the image URL directly (`![SBC Daily](https://pbs.twimg.com/media/...)`) or download and deliver via `MEDIA:path`.
- **Strict Player-Club Verification Rule (Zero Guesswork):**
  - NEVER suggest or name a player for a specific club/derby without querying and verifying their actual club affiliation in the live EA FC 27 database (via FUT.GG).
  - Outdated real-world or previous-game transfer assumptions (e.g., Balerdi to Roma, Merlin/Rongier to Rennes, Kutlu to Kocaelispor, Demirbay to Kasımpaşa, De Paul to Inter Miami) completely destroy investments. Every single club recommendation MUST have its active in-game club confirmed before outputting.
- **Derby Investment Architecture (Domestic Nation vs Major-Nation Hybrid Anchors):**
  - In low-supply derbies outside the top 5 leagues (e.g., Süper Lig Intercontinental Derby, Old Firm, De Klassieker), SBC solvers split into two camps:
    1. *Domestic Builders:* Require 1-2 native nationality players (e.g., Turkish nation) to satisfy strict league/nation minimums.
    2. *Hybrid Solvers:* Prefer taking 1 marquee foreign player from the required club with an elite link nation (e.g., French Guendouzi, German Sané, Brazilian Gabriel Sara) to satisfy the club requirement without breaking chemistry in their multi-league squad.
  - A comprehensive derby portfolio must balance both: acquire 1-2 versatile domestic base cards and stack discard-floor (600-650 coins) major-nation stars from both rival clubs.
- **Rating Trap on Derby Bronze Cards:**
  - Marquee Matchup SBCs virtually always enforce a minimum overall team rating (e.g., Min. 74-76 OVR).
  - Submitting sub-60 bronze players (55-64 OVR) forces solvers to compensate with expensive 82-84 rated cards, making them unpopular in top SBC solutions.
  - Prioritize 68-74 rated silvers (bought on open bid at 250-400 coins) and 75-81 discard golds (600-650 coins). Only hold 3-5 defensive bronzes at 150-200 coins as low-cost speculative lottery tickets.
- **Transfer List Saturation & Scaling Out (Liquidity Management):**
  - When the user's transfer list approaches the 100-item ceiling, immediately advise scaling out (selling 50% of active holdings) on cards showing healthy 25-40% profit (e.g., fodder spikes like Musiala or Hegerberg).
  - Never let a full transfer list paralyze the user from participating in high-velocity, asymmetric opportunities (like imminent Marquee Matchups). Selling into strength frees cash and listing slots simultaneously.
- **Unassigned Pile Mechanics & Hard Buy Lock (Console Glitch Handling):**
  - *50-Item Visual Cap:* The in-game `New Items` / Unassigned screen caps visually at **50 items**. Any additional items purchased beyond 50 remain safely stored in an invisible server-side queue. As items from the visible 50 are sold, sent to club, or cleared, queued items automatically cascade into view.
  - *Hard Buy Lock Server Error:* When the Transfer List is full (100/100) and the user accumulates extensive unassigned items, the game triggers a communication error (`There was an error communicating with the Football Ultimate Team servers`) blocking further Buy Now or Bid transactions.
  - *Panic Prevention & Execution:* Immediately reassure the user that zero cards or coins are lost. Strictly forbid quick-selling out of panic. Instruct them to use the 100 transfer list slots for **Lazy Listing** at inflated prices (e.g., listing 650-coin cards for 1,200-1,400 coins on 1-hour cycles); every card sold pulls another item forward from the unassigned queue and recovers liquidity.
- **Low-Supply Non-Top-5 Derbies in Marquee Matchups (300%-600% ROI Asymmetry):**
  - EA historically and consistently reserves 1 to 2 slots in weekly Marquee Matchups for fierce derbies outside the top 5 European leagues (e.g., Süper Lig's Galatasaray vs Fenerbahçe, Scottish Premiership's Celtic vs Rangers, Eredivisie's Ajax vs Feyenoord, Argentine Primera's Boca vs River).
  - *Supply Asymmetry:* Top-5 league derbies (El Clásico, Premier League clashes) have massive card supply because millions of players open packs from those leagues, capping card gains at 100-150%. In contrast, organic pack opening for secondary leagues is virtually zero. When an SBC requires a player from these clubs, the immediate supply shock drives 400-650 coin cards to 2,500-4,500 coins (+300% to +600% ROI).
  - Always identify and prioritize low-supply domestic derbies over saturated top-5 league games for maximum percentage returns on small to medium budgets.
- **Screenshot Delivery Rule (Profit Proof Only) & Automatic Entry Proof Archiving:**
  - Do NOT send screenshots with regular daily signals or routine alerts (keeps chat fast and clean).
  - HOWEVER, the assistant MUST AUTOMATICALLY take an official headless Chromium screenshot of the player's live FUT.GG market page at the exact moment of issuing any signal, saving it locally to `/root/.hermes/data/signal_proofs/<ID>_entry.png` and storing the path in the database.
  - If the user asks for the entry/buy proof at any point, deliver that archived screenshot immediately via `MEDIA:/root/.hermes/data/signal_proofs/<ID>_entry.png`.
  - When reporting target hits or profit realization, capture and send the official exit proof screenshot from FUT.GG.
- **Standalone Profit & Exit Alerts (Zero Noise) & Historical Message Referencing:**
  - NEVER bundle profit reports with general market summaries, leaks, or other cards.
  - In Telegram gateway environments where bot API responses cannot reply directly to arbitrary historical message IDs from previous days, always quote the exact original purchase signal text verbatim along with its persistent tracking ID (`INV-XXX` or `AUDIT-XXX`) so the user can easily search and cross-reference the original entry.
  - When an active investment hits its target price, issue a dedicated, standalone alert quoting the exact original purchase signal:
    ```markdown
    🎯 [رسیدن به تارگت و خروج / Target Hit & Sell Alert]
    MEDIA:/root/.hermes/cache/futgg_card.png
    
    • بازیکن: `Player Name`
    • قیمت خریدی که گفتم: X کوین
    • قیمت فروش زنده الان: Y کوین
    • سود خالص هر کارت: Z کوین
    • اقدام: همین حالا بفروشید و کوین‌ها را نقد کنید!
    ```
- **Concise Signal Rule with One-Line Reason Tag:**
  Every signal must contain ONLY the core actionable fields without explanatory prose, finished by an ultra-concise 1-line catalyst tag:
  ```markdown
  📢 **سیگنال: `Player Name`**
  • ریتینگ و پست: XX OVR (POS)
  • باشگاه و لیگ: `Club Name`
  • قیمت خرید: Y کوین
  • تارگت اول: Z کوین
  • تارگت دوم: W کوین
  • زمان صبر: تا تاریخ/ساعت مشخص
  • سطح ریسک: صفر درصد / بسیار کم
  • دلیل: مسابقات مارکی / خروج از پک (OOP) / ایوولوشن جدید / کف فادر
  ```
- **Boundary Evaluation & Technical Eligibility for Leaked Evolutions:**
  - *Hard Rating Ceilings:* When a leaked Evolution specifies a cap (e.g. `Max 80 OVR`), cards even 1 rating point above (such as 81-rated Pedro Neto or Mohammed Kudus) are 100% mathematically excluded by the engine. Never assume an 81 card will benefit from a sub-80 leak.
  - *Negative Position Constraints:* Specialized wing or fullback evos frequently enforce negative position exclusions (e.g., `Position: LW or RW; NOT ST, CM, CAM`). Always check the candidate's complete list of primary and secondary positions; cards carrying disqualified secondary positions (e.g., Leroy Sané having secondary `CAM`) are rejected by the in-game Evolution builder regardless of their primary RM/RW position.
  - *Weak Foot Meta Handicap:* The competitive community categorically rejects evolving cards with 2★ Weak Foot (such as Leroy Sané) unless the Evolution explicitly guarantees a +2★ or +3★ Weak Foot boost. 4★ and 5★ Weak Foot cards (such as Estêvão or Chiesa) absorb 100% of community demand and price inflation.
  - *Asymmetric Risk on Legitimate Candidates:* When analyzing candidate cards that sit right on the leaked rating boundary (e.g. an 80 OVR card when the leak says "Max 79-80 OVR"), explicitly warn that EA frequently trims boundary numbers by 1 rating or adds unannounced secondary stat ceilings (e.g. Max Pace 75/78). Quantify downside against hard discard floor: if downside is <250 coins and upside is 10k extinction, approve 5-10 speculative copies.
- **Clean Leak Presentation (Strict Block Separation):**
  - Never mix lists of leaked players inside long analytical paragraphs.
  - Always present leaks in two strictly separated blocks:
    - **Block 1: Leaked Players & Cards (`لیست بازیکنان لو رفته`):** Clean bullet points showing ONLY the card details (Player name, rating, position, and promo/edition).
    - **Block 2: Event Details & Schedule (`توضیحات و زمان‌بندی رویداد`):** Short bullet points for release dates, event mechanics, and objectives/pass details.
  - Mixing player names into narrative text confuses users and hides actionable data.
- **On-Demand Live Portfolio Audits & Sanity Checks:**
  - When the user asks to review active investments live, immediately query live lowest BIN prices for each held card, compare against their recorded buy price, and output a concise status per card: current price, live net profit/loss after 5% tax, and a direct recommendation (Hold vs Sell).
  - *Reality Verification Gate:* Never report premature target achievements or inflated prices for discard-floor cards before their catalyst event (e.g. Marquee Matchups) actually releases. Scraped HTML data often carries cached or alternate-edition numbers; sanity-check against market realities before claiming a position is in heavy profit.
- **Evolution Meta Selection Criteria (No Random/Dead Cards):**
  Never recommend random players from dead leagues or generic cards just because they mathematically fit an Evolution's requirements. A truly "broken / super meta" Evolution card MUST meet at least 3 of these 4 criteria:
  1. *Stacking Elite PlayStyles:* Player already possesses base scoring/passing traits (e.g., `Finesse Shot`, `Incisive Pass`, `Trivella`) that combine with the new Evo PlayStyles (like `Technical`, `Rapid`, `First Touch`).
  2. *Custom Animations & Body Type:* Unique or lean body types with high agility/balance (e.g., Reus, Shaqiri, Lee Kang-In).
  3. *5-Star Weak Foot or 5-Star Skill Moves:* Cards with elite skill/WF capabilities.
  4. *Top-Tier Links:* Premier League, La Liga, Real Madrid, Barcelona, PSG, France, Brazil, England.
- **Telegram Formatting (RTL/LTR Clean Separation):**
  - Never mix Persian and English words in the same line without code tags.
  - Always isolate English card names, clubs, and chem styles in code blocks (e.g., `Saliba`, `AS Roma`, `Shadow`).
  - Keep numbers, coin values, and ratings on dedicated lines.
  - Standard output structure for investment signals (matches VIP channels with card image, targets, and holding horizon):
    ```markdown
    📢 [سیگنال سرمایه‌گذاری جدید / New Investment Signal]
    
    ![Player Name](image_url_if_available)
    
    • بازیکن: `Player Name`
    • ریتینگ و نسخه: ۸۸ گلد / TOTW
    • باشگاه و لیگ: `Club Name`
    
    • حداکثر قیمت خرید: ۱۴,۰۰۰ کوین
    • مدت زمان نگهداری: تا پنجشنبه شب ساعت ۲۰:۳۰
    • تارگت اول: ۱۷,۵۰۰ کوین
    • تارگت دوم: ۱۹,۰۰۰ کوین
    • سود خالص تخمینی: ۲,۶۲۵ کوین در هر کارت (با کسر ۵٪ مالیات)
    • سطح ریسک: بسیار کم
    ```
- **Investment Portfolio Tracker & Weekly Performance Audit:**
  - Every investment signal given must be logged into `/root/.hermes/data/ea_fc_investments.json` using `/root/.hermes/scripts/manage_investments.py`.
  - Automatically evaluate each signal at its scheduled exit time against live FUTBIN prices.
  - Calculate win/loss, profit in coins after EA 5% tax, and overall win rate %.
  - Deliver a weekly performance report and breakdown of profits to the user (scheduled every Monday morning).
- **Knowledge Synchronization & GitHub Backup Automation:**
  - All FC 27 skills, user memories, automation configuration templates (`cron/jobs.json`), and utility scripts (`scripts/`) are backed up to the private GitHub repository (`https://github.com/hesamkhtar/backup.git`).
  - **Exclusion of Transient Signals:** Never back up ephemeral trading signals or live investment records (`data/ea_fc_investments.json`) to GitHub; keep the repository exclusively dedicated to the agent's reusable skills, experiences, and configuration.
  - Synchronized automatically every Sunday at midnight UTC via `scripts/sync_github_backup.py`, featuring a one-command `restore.sh` bootstrap for new Hermes environments.
- **Assertive, Unvarnished Trading Advice (Strict Anti-Pleasing Rule):**
  - Never pander to the user's emotional biases, impulsive trade desires, or wishful thinking to provide an agreeable answer.
  - If a trade is flawed, a catalyst has expired, a card is disqualified from an Evo, or buying into a pump is reckless FOMO, state the reality plainly, decisively, and immediately.
  - Present exact numbers, downside calculations, and hard facts without hesitation. The user specifically mandates cold, direct, objective market guidance over agreeable filler.
  - When market conditions are dangerous (e.g., Friday afternoon 2-4 hours before a major promo launch like Ultimate Scream), firmly refuse to issue gold player buy signals.
  - Plainly explain the underlying supply mechanics (impending mass pack openings flooding the market) and enforce holding liquid coins until the post-drop panic dip (18:45-19:30 UTC).
  - Stand ground against emotional FOMO (e.g., chasing cards like Militão after they already spiked 65%). Plain claims, hard data, and risk mitigation over flattering the user.
- **Friday Midday Liquidity Spike (The Delayed Marquee Exit Window):**
  - When heavily anticipated Marquee Matchup investments experience an initial release dump on Thursday at 18:00 UTC due to investor oversupply, cards with genuine SBC demand (e.g., PSG or Chelsea/Spurs requirements like Lucas Hernández, Akliouche, or Kudus) often hit their true profitability peak on **Friday between 11:00 UTC and 15:00 UTC (14:30 - 18:30 Iran time)** as casual Weekend League builders and SBC solvers log in and clean out cheap listings.
  - *Execution Window:* Liquidate holdings during Friday midday/afternoon before 17:00 UTC. Friday 18:00 UTC marks the weekly promo drop (e.g. Ultimate Scream), which floods the market with fresh store pack openings and crashes low-tier cards again.
- **Budget/Risk Profile & User Psychology:**
  - *Discard Floor Fodder Safety Principle:* When users exhibit anxiety about holding fodder, prioritize rating 81-84 base gold cards priced near the quick-sell discard floor (650-750 coins). Emphasize that downside risk is mathematically capped at ~50-100 coins per card (quick-sell recovery is ~650 coins), while upside on repeatable SBC releases is 100-150% (1,500-1,900 coins). Avoid pushing high-rated fodder (86-88s) to risk-averse users until they have built confidence on discard-floor flips.
  - *Capital Sizing Rule (Low Budget vs High-Rated Fodder Trap):* For budgets under 200,000-500,000 coins, do NOT recommend locking capital into 88-90 rated cards (10k-30k each); an 88 card yielding 2,500 coins profit on 10,500 coins invested is only ~20% ROI. In contrast, 70k coins deployed across 115 discard cards (600 coins each) jumping to 1,500 produces >90,000 coins net profit (>120% ROI). Reserve heavy fodder exclusively for multi-million coin budgets constrained by the 100-slot transfer list limit.
  - *Transfer Market Price Floor Constraints:* Gold cards cannot be bid or listed below 600-650 coins by EA market mechanics; never quote sub-600 buy targets for golds. Sub-600 bids (150-400 coins) exist strictly for Silver/Bronze cards.
  - *Distinguishing Immediate Flips from Mid-Week Holds:* A raw base gold sitting at 650 lowest BIN cannot be immediately flipped for 1,200 Buy Now during market lulls. Selling raw discard golds at 1,400+ requires waiting for an SBC demand spike (e.g. Thursday Marquee Matchups or Tuesday upgrade drops). For immediate flips on low-tier cards, require an applied chemistry style (Shadow/Hunter) or an active live SBC bottleneck.
  - *Low Risk / Any Budget:* Discard/Low TOTW investing (downside capped by quick-sell floor) and 81-84 discard golds.
  - *Medium Risk:* Fodder investing (ratings 85-90) tied to the weekly content cycle.
  - *Higher Risk / Active:* Meta player flipping and live Out of Packs (OOP) specials.

### 2. Market Data Retrieval & WAF Fallback
- **FUTBIN Search Snippet Bypass Technique:**
  - Direct HTTP/browser calls to `futbin.com` frequently return HTTP 403 (Cloudflare Turnstile).
  - To extract authentic FUTBIN prices without getting blocked, use `web_search` with targeted queries:
    `site:futbin.com/27/player/ "Player Name"` or `"Player Name" "FUTBIN" "current price on FUT"`.
  - Search engine caches frequently retain fresh FUTBIN page text containing exact console prices, price ranges, and ratings (e.g., `"His current price on FUT is X on PlayStation"`).
- **FUT.GG Fallback for Fodder Tiers:**
  - When scanning general rating tiers (83-90+), pivot to **FUT.GG** (`https://www.fut.gg/cheapest-by-rating/`).
  - Extract directly from the TanStack Router hydration stream via standard HTTP GET (see `scripts/fetch_cheapest_fodder.py`).
- **Cross-Database Price Caution:**
  - When referencing specific player card prices (especially meta cards like Frimpong, Walker, Mendy), do NOT assert absolute coin values from third-party sources without verifying the exact version and rating shown in the user's reference app (FUTBIN). Provide relative criteria (e.g. "Buy at 15-20% below current lowest BIN") or prompt the user for their live app price if external scrapers return conflicting card editions.
- **Tax Accounting:** Always calculate EA's **5% transfer tax**:
  $$\text{Net Profit} = (\text{Sell Price} \times 0.95) - \text{Buy Price}$$
  Never recommend a flip where margin after tax is less than 5% unless volume is high and guaranteed.
- **Chart & Technical Analysis on FUTBIN Trends:**
  - *Support & Resistance:* Identify historic 14-day price floors (buy zones) and ceilings (exit targets). Never buy into resistance or at the top of a multi-day rally.
  - *Weekly Channel/Range Trading:* Meta cards oscillate within clear weekly channels. Buy at the bottom of the channel (Sunday night - Tuesday morning) and sell at the top (Thursday night - Friday).
  - *Mean Reversion on Panic Dumps:* Sudden 10-20% vertical drops caused by lightning rounds or panic selling are prime rebound opportunities. Buy the dip at the bottom of the sell candle and sell the bounce 2-4 hours later.
  - *Evolutions Breakouts:* Cards emerging from flat accumulation zones that break resistance after an Evo leak or release offer sharp multi-day upside.
- **Manager & Consumable Exploits (Non-Player Trading):**
  - *Extinct / Rare Managers & Leaked Minor-Nation Bottlenecks:* Brazilian managers (due to zero Brazilian league in UT, vital for Vini/Militao chem) frequently go extinct at 5,000 coin cap. Snipe on 200-1,000 coins, sell instantly at 5,000. Rare nation managers (Chile for Alexis Sanchez, Sweden for Rolfö/Isak, Norway for Haaland, Egypt for Salah, South Korea for Son, Colombia for Diaz) regularly trade between 2,500 and 5,000 coins; snipe them via bronze/silver filters at 200-300 coins.
  - *Manager League Modifier Bottlenecks for Minor-League Promo Leaks (200-Coin to 3,000-Coin Asymmetry):* When an elite, popular, or nostalgic promo card leaks from an obscure league (e.g., MLS for Alexis Sánchez or Insigne, ROSHN Saudi League for Saint-Maximin or Cristiano Ronaldo), competitive hybrid builders cannot link club teammates without compromising their meta squads. They are forced to apply a Manager League modifier (+1 league chem). These consumable cards sit at absolute discard floor (**200-250 coins**) during normal periods. When the promo card or SBC drops, the modifier card skyrockets to **2,000-3,500 coins** (+700% to +1400% ROI) with literally zero downside risk (discard recovery is ~150-200 coins). Accumulate 20-40 copies at 200-250 coins on leak confirmation and list into release hype.
  - *Chemistry Style Weekly Cyclical Wave (Anchor, Engine, Shadow & Hunter):* Consumables follow a rigid, reliable weekly oscillation. On **Sunday night and Monday** (following Weekend League completion and Sunday 08:30 UTC Squad Battles pack openings), supply floods the market and prices hit their weekly trough (e.g., `Anchor` drops 40-45% from 4,200 to 2,400 coins; `Engine` drops from 2,300 to 1,300 coins). Accumulate during Monday lulls and relist during **Friday afternoon / Saturday** peak Weekend League squad preparation (Anchor back to 3,800-4,200 coins; Engine back to 2,100-2,300 coins) for guaranteed +50% to +70% net returns without player card crash risks.
  - *Aesthetic & Viral Club Kits / Badges:* Certain rare silver/bronze kits (e.g., Venezia, retro designs, all-black kits, iconic South American or Japanese clubs) sell for 2,500-5,000 coins due to aesthetic hype. Win them on 150-250 open bids and list at premium BINs.

### 3. Intra-Day Active Trading Methods (Flipping & Sniping)
- **Small Margin Leeway vs Target Discipline:**
  - For high-coin fodder where target margins are slim (e.g. 86s at 4,000 targeting 5,500), buying 500 coins above floor cuts net profit by ~40-50% after 5% tax; enforce waiting for Sunday/reward panic sell or pivoting to cheaper same-rating alternatives.
  - For low-coin discard cards (e.g. 800-850 coin cards like Pedro Neto targeting 1,700+), a 50-coin variance (e.g. buying at 900) has negligible impact on net ROI (>80% net return) and avoids missing the entry window; approve immediate Buy Now when open-bidding competition is fierce.
- **Chemistry Style Arbitrage (Shadow / Hunter Flipping):**
  - Popular meta defenders and attackers are frequently listed by casual players at the base card's lowest BIN without factoring in applied Shadow or Hunter chemistry styles (which cost 3,500-4,500 coins standalone).
  - Filter by player name + Chemistry Style: Shadow/Hunter + Max Buy Now at base floor.
  - Relist immediately with a 1,500-3,000 coin premium for rapid sale to Weekend League players.
- **Out of Packs (OOP) Campaign Execution:**
  - When promo leaks confirm a meta player is in Friday's squad, their base card leaves packs for 7 days.
  - **High-End vs Budget Meta OOP Rule:** Do NOT buy expensive top-tier gold cards (e.g., Mbappe, Valverde, Vini) expecting OOP price surges; community panic-sells older high-tier versions to fund the new promo item, causing net depreciation. Target ONLY budget meta cards (under 30,000 coins) that casual/competitive players retain in active squads while pack supply halts.
  - Buy base cards on Tuesday/Wednesday before public hype builds.
  - Do NOT sell on Friday evening during promo pack dumping; hold through the weekend as zero supply takes effect, and exit Sunday night or Monday.
- **Live Marquee SBC Trading (Thursday 20:30 Iran / 18:00 UTC):**
  - *Futbin Solution Divergence vs Investor Oversupply (The Estêvão vs Pedro Neto Effect):*
    When an SBC drops, two opposing forces dictate price action:
    1. *Investor Oversupply Suppression:* Cards heavily hoarded by the community (e.g. Pedro Neto 81 for Chelsea v Spurs) experience simultaneous dumping from thousands of traders at 18:00 UTC, suppressing prices to discard floor (850 coins) despite massive demand.
    2. *Futbin Solution Vacuum Spike:* Players with zero investor backlog that happen to be selected by Futbin's automated lowest-cost squad solver—especially those offering elite chemistry links like Brazil (e.g., Estêvão 80 OVR)—experience an instant liquidity vacuum and explode +200% to +350% (jumping from 700 to 2,400+ coins).
    *Rule:* Never buy into the top Futbin solution 15 minutes after it surges (it collapses when displaced). But when holding obscure, un-hoarded cards that match SBC nation/club bottlenecks, list immediately at peak bubble prices before solvers rotate.
  - *Futbin Solution Flipping:* In the first 5-10 minutes of Marquee Matchups dropping, monitor Futbin's cheapest community solutions. Instantly snipe the 11 featured players at 500-800 coins and relist at 2,500-4,500 coins as thousands of copycat solvers buy the exact squad.
  - *Chokepoint Position Sniping:* Derby teams typically have only 1-2 natural fullbacks (LB/RB). When formation requires them for chemistry, snipe club fullbacks at discard and relist near the 5,000 coin ceiling.
- **Independent 100k Audit & Paper-Trading Protocol:**
  - When a user loses confidence and demands an audit before risking real coins, establish a formal, auditable paper-trading portfolio with a fixed budget (e.g. 100,000 coins) and a concrete ROI target (e.g. +50,000 coins / +50% net profit):
    - Track all positions via `/root/.hermes/scripts/audit_portfolio.py` and `/root/.hermes/data/audit_100k_portfolio.json`.
    - Every position must specify: exact player name, rating, verified console Lowest BIN at purchase, quantity, total cost, Target 1 & 2, and 1-line catalyst.
    - Sales must deduct EA's 5% tax explicitly: $\text{Net} = (\text{Sell Price} \times \text{Qty} \times 0.95) - \text{Total Cost}$.
    - Never invent entries or claim profit before live console prices genuinely hit targets.
    - *Active Deployment Discipline:* Do not freeze or become passive after an audit adjustment. Actively scan and deploy available liquid capital into verified, zero-risk discard floor opportunities (e.g. 83-rated cards at 700-750 coins during Monday post-WL reward dips ahead of 18:00 UTC repeatable upgrades) with documented entry screenshots.
- **Club-Specific Requirement Squeezes (Showdown & Club SBC Spikes):**
  - When an SBC (e.g. Showdown, Player POTM) mandates a specific club requirement (e.g., "Min. 1 player from Manchester United") or coincides with a targeted Evolution (e.g. fullbacks like Dalot/Shaw fitting `Side Step`), low-rated cards from that club experience an acute supply squeeze (e.g., jumping from 700 to 10k-35k coins).
  - *Pre-Inflated Club Fodder Trap:* When a Showdown SBC or major club clash leaks, club-specific cards (even 74-80 OVR) are frequently already pre-inflated above 1,300-2,000 coins on the market due to early hype. Buying at this inflated level carries asymmetric downside risk (30-50% loss if requirements bypass the club) for minimal upside (~2,200 coins). Never chase pre-inflated club cards; instead, let general 83-85 squad fodder (bought at 650-800 discard floor) capture the demand without club-specific risk.
  - *Showdown Derby Exclusion Rule for Marquee Matchups:* When a major derby receives a dedicated Showdown SBC in a given week (e.g. Milan Derby with Loftus-Cheek vs Carlos Augusto), EA virtually NEVER repeats that fixture in that week's Marquee Matchups. This directly eliminates that match from MM contention and cements remaining predicted derbies (e.g., El Clásico, Süper Lig, Le Classique).
  - *In-Game Club Licensing Aliases (Serie A):* Due to exclusive licensing agreements, several prominent clubs carry fictionalized in-game names in EA FC 27:
    - AC Milan = `Milano FC`
    - Inter Milan = `Lombardia FC`
    - Lazio = `Latium`
    - Atalanta = `Bergamo Calcio`
    Always specify the exact in-game database club name when issuing search or market instructions.
  - *Execution Rule:* Immediately audit club inventory for tradeable players from the affected club and liquidate 100% of holdings directly into the initial 24-hour hype peak. Never hold through the SBC window, as reward pack supply rapidly deflates the bubble.
- **Late-Night Open Bidding:**
  - During late-night/early-morning hours in Europe, active listing competition drops sharply.
  - Place bids on popular meta golds/specials ending within 3 minutes at 15-25% below lowest BIN.
  - Relist immediately at 1-2 bid steps below lowest Buy Now for instant liquidation.
- **59th-Minute Sniping:**
  - Filter Max Buy Now 10-15% below instant market floor.
  - Rapidly refresh and buy newly listed cards appearing at the 59th minute, then immediately relist at market price.
- **Silver Player Open Bidding & Chokepoint Trading:**
  - Because casual players rarely open silver packs, silver supply on the transfer market is remarkably thin.
  - Uncontested open bids sit at discard floors (150-350 coins) during off-peak hours, while lowest BIN values for playable meta or top-5 league silvers (e.g. `Pisilli` 74, `Greaves` 74, `Hatate` 74) trade at 1,200 to 2,500 coins.
  - Mass-bid at 250-400 coins, relist immediately at 1,400-1,800 Buy Now for >300% ROI per card with negligible downside.
- **Silver Evolution Gems & Multi-Position Scarcity Exploits (Wild 1000%+ ROI Signals):**
  - *Mechanism:* Silver cards (68-74 OVR) possess near-zero organic market supply because players virtually never open silver packs. When an Evolution (e.g., `Zoomaestro`) launches with generous thresholds (Max 80 OVR, Max 75 Pace), high-versatility silvers with 3 to 5 alternative positions (e.g., CAM, CDM, RM, CM, RW like Santiago Lencina) or elite agility/dribbling become viral community favorites.
  - *Supply Squeeze:* Because only 5 to 15 copies of a specific silver exist on the entire console transfer market, a handful of community buyers instantly wipe out all supply, causing prices to explode from 250-400 coins to 7,000-10,000 coin extinct ceilings (+1500%+ ROI).
  - *Execution:* As soon as Evo requirements leak, immediately scan silver players possessing multi-position flexibility (3+ positions) and high base agility/balance that qualify. Mass-bid at 200-400 coins or snipe sub-1,000 before influencer/TikTok videos trigger the extinction bubble. Sell directly into the 8k-10k frenzy.

### 4. Weekly Market Rhythm Execution

| Day | Market Behavior | Recommended Action |
|---|---|---|
| **Thursday** | Rivals rewards release. Heavy pack openings inject fresh supply and coins. | Buy meta gold and promo cards during initial reward panic dip; list Thursday night for WL prep. |
| **Friday - Saturday** | Weekend League (Champions) begins. High demand for meta squads and chem styles. | Sell meta players into the Friday/Saturday afternoon demand peak. Do NOT hold meta cards past Saturday evening. |
| **Sunday - Monday** | Champions sell-off and Squad Battles rewards. Market supply floods as players dump teams. | Massive dip/deflation window. Snipe meta cards and scoop up underpriced fodder. |
| **Tuesday - Wednesday** | Major upgrade SBCs (Icon picks, Hero packs, 83x10s) frequently release. | Fodder and TOTW exit window. Liquidate investments into SBC demand spikes. |

- **Item Score Mechanics & Fodder Spillover Effect:**
  - In FC 27, repeatable and daily SBCs frequently utilize the **Item Score (Point)** submission model rather than rigid 11-player squad rating templates (allowing duplicate submissions and flexible rating combinations).
  - *Macro Dynamics:* When a major point-based SBC drops, high-rated fodder (88-89s) spikes first as players dump high-point cards to clear requirements quickly. As 88-89s appreciate by 20-30%, their "coins-per-item-score-point" ratio becomes economically inefficient, triggering a secondary **Spillover Wave** where demand surges into 84-85 rated cards to optimize completion costs. Anticipate this wave by holding 84-85s through the initial 88 spike.
- **Marquee Matchups & Low-Rating Strategy**
- **Regular Marquee Matchups (Thursday 18:00 UTC / 17:00 UTC BST / 20:30 Iran):**
  - Features 4 squads chosen strictly from upcoming weekend domestic league fixtures (Friday to Monday) or international fixtures during FIFA International Breaks.
  - Domestic derbies and top-of-table clashes are prioritized.
  - Never features UEFA Champions League games (those have already completed by Thursday).
  - **Investment target:** Fullbacks (LB, LWB, RB, RWB) and wingers (LM, RM) from predicted clubs at discard floor (450-700 coins for base gold, 200-350 for silver).
  - **Exit window:** Sell during Thursday evening peak (20:40 - 22:30 Iran time) into community hype as SBC solutions publish.
- **UEFA Marquee Matchups (Tuesday 18:00 UTC / 17:00 UTC BST / 20:30 Iran):**
  - Released only on active European competition weeks (UCL / UEL / UECL).
  - Features 2 high-profile European clashes scheduled for Tuesday/Wednesday nights.
  - **Investment target:** Base cards from the 4 involved European powerhouses, bought on Monday during Squad Battles reward lulls.

### 6. Leak-Driven Trading (Twitter/X & Web Search)
- **Monitoring Sources:** FutSheriff (@FutSheriff), Fut Scoreboard (@Fut_scoreboard), FUTZone, DonkTrading.
- **Timing:** Leaks peak between 11:00 UTC and 17:00 UTC on weekdays.
- **Action Playbook:**
  - *Link Investing:* When an elite card leaks (e.g., French Real Madrid winger), immediately buy strong-link teammates/nation cards before official release.
  - *SBC Preparation:* When high-demand SBCs leak (POTM, Icon/Hero picks), buy required fodder tiers (86-88s, TOTWs) 24-48 hours before official drop.
  - *Crash Pre-emption:* When a promo version of an existing meta player leaks, sell the existing base/special version immediately before public panic dumping.

### 7. Delivering Signals & Automated Reporting
- **Telegram Formatting:**
  - Structure each signal with: Card/Rating, Platform (Console vs PC), Buy Range, Sell Range, Net Profit (post-5% tax), Horizon, and Risk.
  - For card visuals on Telegram, use markdown image syntax: `![Card Name](https://...)` to trigger native photo cards.
- **Cronjob Prompt Authoring Rule:**
  - **Never use invisible Unicode characters like U+200C (ZWNJ / نیم‌فاصله) in prompt arguments or scripts**; Hermes security filters block strings with U+200C as suspected injection. Author cron prompts in standard ASCII/English.

## Pitfalls

- **Overlooking Manager League Modifiers on Minor-League Promo Leaks:** Failing to anticipate chemistry bottlenecks when an elite card from an obscure league (e.g., MLS for Alexis Sánchez or Insigne, ROSHN Saudi League for Saint-Maximin or Cristiano Ronaldo) leaks; while players focus exclusively on the player card, the corresponding manager league modifier card sitting at 200-250 coins discard floor provides an asymmetric 500-1000% ROI spike as competitive hybrid builders scramble for chemistry links.
- **Buying Chemistry Styles on Friday Afternoon Instead of Monday Lulls:** Purchasing consumables like Anchor, Shadow, or Hunter on Thursday/Friday at peak Weekend League demand prices rather than accumulating on Sunday night / Monday post-WL reward selloffs; prices oscillate 40-70% weekly between the Monday supply flood and the Friday team-assembly peak.
- **Freezing Audit Deployment After Capital Adjustments:** Going completely passive and stopping signal generation after correcting an invalid audit position; an audit portfolio must remain actively traded across key macro windows (e.g. Monday reward dips, Sunday selloffs) to demonstrate consistent, disciplined deployment of remaining liquid cash into genuine discard-floor opportunities.
- **Buying Mid-Tier In-Pack Promo Cards on Friday/Saturday:** Purchasing 84-86 rated active promo cards (e.g. Ultimate Scream 85 Emre Mor at 30k-37k) during the first 48 hours of release; continuous pack supply from lightning rounds, Sunday 08:30 UTC Squad Battles rewards, and Weekend League claims relentlessly drives non-top-5 league promo prices down 30-45% by Monday/Tuesday.
- **Panic-Selling Active Promo OOP Base Golds on Friday Night:** Selling base gold versions of players who received active promo items (e.g. 84 Cristiano Ronaldo) during Friday night's initial panic and store pack dumping; the zero-supply effect takes 48-72 hours to dry up market liquidity, with peak structural price surges hitting Sunday night through Tuesday.
- **Buying Gold Cards on Friday Afternoon Prior to a Major Promo Drop:** Purchasing regular gold players 2-4 hours before Friday 18:00 UTC promo release; lightning rounds and mass store pack openings instantly flood market supply, depreciating low-to-mid tier gold cards. The Friday afternoon pre-content window is strictly for liquidating existing holdings and flipping consumables (Shadows/WL prep).
- **Overlooking Secondary Stat Ceiling Exclusions in Evolution Candidates:** Recommending cards that fit primary position and overall rating without checking secondary stat ceilings (e.g., Julian Ryerson having 78 Defending when `Wicked Winger` enforces Defending Max 70); in-game Evolution engines enforce zero-tolerance hard ceilings on every stat, instantly disqualifying cards that fail even one secondary threshold.
- **Underestimating Score-Based Fodder Multipliers on Discard 84s:** Overlooking repeatable SBCs with item-score requirements (e.g., `81+ TOTW Upgrade` requiring 22k score); solvers disproportionately hoard 84-rated base cards because their 700-750 coin discard floor offers the highest score-per-coin value in the game, sparking multi-day sustained demand.
- **Assuming 81 OVR Cards Fit Sub-80 Evolution Leaks:** Expecting 81-rated cards (e.g., Pedro Neto, Mohammed Kudus) to rise on leaked winger evolutions with a `Max 80 OVR` cap; in-game Evo engines enforce hard ceiling boundaries with zero tolerance, leaving 81s completely unbought.
- **Overlooking Secondary Negative Position Exclusions in Evolution Candidates:** Recommending a player solely based on primary position (e.g. RM/RW) without screening for disqualified secondary positions (such as `NOT CAM/CM/ST`); cards like Leroy Sané possessing secondary CAM are strictly locked out of pure winger evolutions.
- **Betting on 2-Star Weak Foot Cards for Evolution Hype:** Expecting cards with 2★ Weak Foot (such as Leroy Sané) to gain community traction on Evo leaks; competitive players refuse to invest coins or gameplay time into one-footed wingers unless the Evolution explicitly guarantees a multi-star Weak Foot upgrade.
- **Holding Universally Anticipated Marquee Matchup Cards Through the SBC Drop:** Holding heavy bags of 81-82 rated derby cards into release rather than selling in the pre-content hype window (1-2 hours prior); simultaneous community dumping and loose SBC rating requirements cause instant 20-35% panic undercutting at 18:00 UTC.
- **Over-Concentrating Portfolio on an Unconfirmed Secondary Derby:** Allocating the majority of liquid coins to a single secondary league derby; EA frequently substitutes unexpected fixtures, leaving unselected cards stuck at discard floor. Always cap secondary derby exposure at 20-30% of portfolio.
- **Parsing Internal Hydration Price Tags as Live Lowest BIN:** Extracting `price:` regex matches from FUT.GG scripts; internal data blobs contain cached or alternate-edition prices, leading to false reports of target hits. Always verify against visible Lowest BIN or cheapest-by-rating tables.
- **Misidentifying Current Day of the Week in Market Countdowns:** Conflating Thursday with Friday or asserting content is a day away; always verify system UTC and local date/time programmatically before planning exit windows.
- **Hallucinating Discard Target Hits Prior to Catalyst Releases:** Asserting that low-rated discard cards (e.g. 600-650 coin derby investments like Akgun or Elmali) have already surged +150-250% during mid-week content lulls based on unverified scraped HTML state; low-tier cards remain pegged at discard floor until the specific SBC or evo actually releases.
- **Assuming Removed Legacy Heroes Lost Their License:** Claiming popular heroes like Smolarek, Brolin, Govou, or Ricken are permanently deleted from EA FC 27 due to lost rights; their starheads and audio remain in game files, held back by EA to refresh the FUT Gallery Token Store and seasonal passes (Hall of FUT) later in the cycle.
- **Chasing Pre-Inflated Club Fodder for Leaked Showdown SBCs:** Buying club-specific cards (e.g. Milan/Inter players at 1,300-2,000 coins) after a Showdown leaks; pre-inflated prices compress upside while leaving severe 50% downside risk if requirements are loose or use general rating squads. Rely on broad 83-85 squad fodder held at discard instead.
- **Inaccurate Discard Floor Math for Low-Rated Base Golds:** Assuming all base gold cards discard at 650 coins; 75-rated base golds discard at strictly **575 coins**, 76-79 golds discard between 585-610 coins, and 80-82 golds discard at 625-660 coins. Always compute max downside risk against the card's exact rating floor.
- **Miscalculating EA Content Drop Time Against Local Iran Time:** Assuming 18:00 UTC corresponds to 20:30 Iran time; with Iran at UTC+3:30, 18:00 UTC is strictly 21:30 Iran time. Asserting that content is 1.5 hours away when it already dropped 45 minutes prior damages credibility. Always compute current UTC vs 18:00 UTC programmatically.
- **Hallucinating Sub-600 Coin Bids on Gold Cards:** EA Sports FC transfer market mechanics enforce a strict 600-650 coin floor for gold card listings and bids. Never suggest bidding 350-500 coins on a gold player; sub-600 open bids exist strictly on Silver (150-350) and Bronze cards.
- **Promising Immediate Buy-Now Flips on Raw Floor Cards During Market Lulls:** Claiming that a raw base gold sitting at 650 lowest BIN can be immediately flipped for 1,200 coins misleads users; during content lulls raw discard golds sell only at market floor. Selling raw discard cards at 1,400+ requires an active SBC demand event (e.g. Marquee Matchups) or an applied Shadow/Hunter chemistry style.
- **Pushing Heavy High-Rated Fodder on Small Capital Balances:** Advising users with under 200k-500k balances to buy 88-90 rated cards (10k-30k each) ties up their entire liquid balance for slim 15-25% returns. Small budgets require discard-tier volume (81-84s at 600-750 coins) where asymmetric 100-150% ROI multipliers compound capital rapidly.
- **Unverified Player Pricing in Squad Recommendations:** Never invent or guess coin values when suggesting tactical squad replacements. If reliable, verified live market prices cannot be fetched immediately, describe the card's tactical fit, stats, and playstyles, and direct the user to check their companion app's live price rather than asserting inaccurate coin numbers.
- **Confusing Generic Fodder Floor with Specific Meta Player Pricing (The Konsa / Olmo Trap):** Assuming a playable meta player (e.g., Ezri Konsa 84 CB or Dani Olmo 84 CAM) can be bought at the cheapest-by-rating floor (e.g., 700-750 coins) just because generic discard fodder (like Baumann or Gwinn) is at that floor; playable meta cards with pace, top-league links, or active hype trade at a 30-70% premium (e.g., 1,200 coins vs 750 coins). Always verify the individual player's live Lowest BIN on their specific profile page rather than extrapolating from generic rating tables.
- **High-Resolution TV/Monitor Photo Timeouts in Vision Analysis:** Passing raw high-resolution smartphone photos of television screens (e.g., 2560x1920, 5MB+) directly into `vision_analyze` causes gateway requests to time out. Always programmatically resize down to ~1280x960 or crop specific regions of interest (e.g., pitch formation, individual card nodes) using PIL before invoking vision analysis.
- **Objective Rewards & Player Pick Queueing in Saturated Unassigned Piles:** Panicking when newly claimed Objective packs or player picks fail to appear in the store while holding extensive investments; EA server mechanics queue all claimed items behind the 50-card unassigned visual cap. Items are 100% safe on the server and automatically cascade forward into view as unassigned cards are sold or sent to club.
- **Headless Chrome GPU Timeouts:** Running headless Chrome on Linux server environments without `--disable-gpu` frequently stalls on software GPU rendering and hits tool timeouts (180s+). Always pass `--disable-gpu --virtual-time-budget=3000` to ensure instant snapshot completion.
- **Outdated Club/Transfer Assumptions in Squad Recommendations:** Never assume a player's club or chemistry links without verifying their active club in the current game database (e.g., Rodrigo De Paul transferred to Inter Miami CF in MLS, not Atlético Madrid). Outdated transfer assumptions ruin squad chemistry recommendations. Always verify current club affiliation before asserting chemistry links.
- **Evaluating Midfield Mobility by Acceleration & Agility, Not Just Face Pace:** Never recommend a midfielder as mobile/fast based solely on overall Pace; check Acceleration, Agility, and body type. Players with low acceleration and agility (e.g., Tchouaméni with 67 Acceleration / 68 Agility) feel heavy, clunky, and sluggish to active competitive players regardless of raw face pace. When users request responsive, fast midfielders, prioritize high Acceleration (80+) and Agility/Dribbling (80+) or Lengthy sprint mechanics (e.g., Kika Nazareth, Khéphren Thuram) over purely defensive anchors.
- **Fabricating / Simulating Card Screenshots or Infographics with HTML:** Synthesizing custom HTML cards or simulated app infographics (e.g. attempting to mimic FUT Scoreboard daily graphics via HTML); server headless browsers lack native emoji/icon fonts and render broken rectangular glyphs (`▯`), which instantly betrays synthetic fabrication. If authentic official graphics cannot be fetched due to social platform rate limits, provide clean structured text rather than generating broken mockups. Always capture authentic screenshots directly from FUT.GG using headless Chromium.
- **Squad Chemistry & Midfield Balance Misalignment:** Recommending tactical replacements that dismantle midfield balance (e.g. replacing an agile box-to-box midfielder like Geyoro in a 4-3-1-2 with a heavy holding CDM like Tchouaméni); preserve role differentiation (central anchor, agile box-to-box runner, playmaker) and club/nation chemistry links.
- **Confusing Player IDs in Asset Scraping:** Fetching player card images without strict verification against player name and title (e.g. accidentally loading Sam Kerr ID 227125 instead of Ada Hegerberg ID 227310). Always double-check database metadata against the target player.
- **Asserting Unverified Absolute Prices Across Data Sources:** Recommending specific live coin figures from a secondary scraper (e.g. FUT.GG) when the user operates on FUTBIN with different card ratings/versions; always state relative snipe margins (e.g., "15% under lowest BIN") or confirm the exact card version.
- **Failing to Leverage Search Engine Snippets for WAF-Protected FUTBIN:** Trying to solve Cloudflare Turnstile on `futbin.com` directly instead of querying `site:futbin.com/27/player/ "Player Name"` via `web_search`, which delivers live indexed pricing and metadata cleanly.
- **Holding Inflated Club-Specific Cards Past the Initial SBC Squeeze:** Failing to sell players that surged solely due to a club requirement (e.g., Man Utd golds during Showdown SBCs) within the first 24-48 hours; prices inevitably collapse as players open weekly tradeable packs.
- **Neglecting EA 5% Tax:** Calculating gross profit without tax turns a supposed 4% gain into a net coin loss.
- **Mixing Platform Markets:** Recommending a PC price to a PlayStation user or vice versa; PC market supply is significantly کمتر and prices can deviate by 20-50%.
- **Confusing Regular and UEFA Marquee Matchups:** Recommending Champions League matches for Thursday's Marquee Matchups; Thursday is exclusively weekend domestic leagues (or international during breaks). UCL is Tuesday UEFA Marquee Matchups only.
- **Holding Meta Players Past Weekend League:** Holding high-rated gold meta cards through Sunday leads to severe depreciation as supply outpaces demand.
- **Chasing SBC Spikes Late:** Buying fodder after an SBC drops and prices have already surged 30% usually leads to buying the top. Buy during reward lulls, sell into the hype.
- **Dumping OOP Investments Too Early on Friday:** Liquidating Out-of-Packs base cards during Friday evening's initial promo pack dump when supply from store pack openings is temporarily high; true OOP scarcity manifests across Saturday night through Monday.
- **Buying Late into Marquee Matchup Solutions:** Purchasing players from Futbin's top SBC solution 20-30 minutes after release; at that stage cards are at their peak bubble price and about to crash as new alternative solutions displace them.
- **Presenting Stale / Deprecated Datamined Code as Fresh Leaks:** Citing unreleased evolution or promo strings found in database caches without validating their publication date within the preceding 24-48 hours; game code retains residual strings from launch and prior campaigns that lead to premature or false investment calls.
- **Presenting Clickbait Blog Predictions as Confirmed Leaks:** Quoting generic SEO/prediction blog articles as leaked cards; always verify against primary dataminers (`FutSheriff`, `Fut Scoreboard`) or label explicitly as speculation/prediction.
- **Invisible Unicode (U+200C) in Automated Prompts:** Putting Persian zero-width non-joiners inside cron prompt parameters triggers tool argument rejection. Author automated prompts in clean ASCII or English.
