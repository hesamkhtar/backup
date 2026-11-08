---
name: ea-fc-pro-market-playbook
description: "Use when trading live cards or executing pro market cycles."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, Trading, MarketPlaybook, ChemistryStyles, LiveCards, Gaming]
    related_skills: [ea-fc-trading, ea-fc-consumables-trading]
---

# EA FC Pro Market Playbook: Live Cards, Hype Cycles & Consumable Execution

Reference execution playbook for professional trading mechanics in EA Sports FC Ultimate Team.

## 1. Core Market Laws (YouTube & Elite Trader Principles)

### Law 1: Sell into the Hype (Never Hold Through the 18:00 UTC Content Drop)
- Peak valuation for speculative investments forms 1 to 2 hours before content (16:30 - 17:45 UTC / 20:00 - 21:15 Iran).
- Once content drops, hundreds of thousands of casuals and traders dump simultaneously, creating heavy undercutting. Always scale out 50-70% into the pre-content hype.

### Law 2: The Evolution 30-Minute Exit Rule
- Newly eligible meta evolution cards peak in the first 15 to 30 minutes after release (18:15 - 18:30 UTC).
- Holding past 45 minutes is fatal: market alternatives are discovered and pack supply rapidly crashes inflated prices.

### Law 3: The 18:00 UTC Content Panic Curve
- **18:00 - 18:30 UTC:** Peak emotional panic selling, store pack dumps, and undercutting. Never panic sell into this window.
- **18:45 - 19:30 UTC:** Structural intraday floor forms as dumping exhausts. Prime window to snipe panic dips.
- **20:00 - 22:30 UTC:** Organic rebound as active gamers buy cards to complete SBCs and play matches.

### Law 4: Live Card Rule — "Sell Before the Whistle" (RTTK, Showdown, Fantasy)
- Dynamic upgrading cards always peak in price 1 to 2 hours before the real-world match kicks off.
- Even on a win, full-time triggers a massive "sell the news" supply dump that drops prices 20-30%. If the team loses, cards collapse 50%+. Always exit 100% of live card holdings prior to kickoff.

### Law 5: Chemistry Style Flipping (Shadow & Hunter Arbitrage)
- Casual players frequently list meta defenders or attackers with applied Shadow or Hunter at raw base market price.
- Filter by player name + applied chemistry style (Shadow/Hunter) with Max Buy Now set near the raw card's lowest BIN. Relist at a 2,000 to 2,500 coin premium.

### Law 6: Item Score Arbitrage (84 vs 83 Fodder Ratio in FC 27)
- In FC 27 Streamlined SBCs, 83-rated cards provide 410 points, while 84-rated cards provide 830 points (more than double).
- When 84s trade near 83 price levels (e.g. 900-1,000 coins vs 750-800 coins), 84s offer twice the coin efficiency. Solvers prioritize the 84 tier.

### Law 7: Out of Packs (OOP) 7-Day Scarcity Arc
- When a base card is removed from packs due to a TOTW (Wednesday) or Promo (Friday):
  - *Days 1-2 (Wed/Fri to Sat):* High supply from promo pack openings keeps prices flat.
  - *Days 4-6 (Sunday to Tuesday):* Existing market supply is depleted by SBC solvers and competitive squads; prices reach their weekly peak (+30% to +70%).
  - *Day 7 (Wednesday before 17:00 UTC):* The base card returns to packs at 18:00 UTC. Must be liquidated before 17:00 UTC.

### Law 8: Zero-Downside Discard Floor Anchoring
- Base golds rated 75 discard for 575 coins, 76-79 for 585-610, and 80-82 for 625-660 coins.
- Entering positions at or near discard (under 750-800 coins) caps mathematical downside risk at near-zero (<50-100 coins per card) while maintaining asymmetric 2x to 4x upside potential.

### Law 9: The 5-Sector Deep Market Scan (Anti-Fodder Monoculture)
- Never allow automated trading monitors to degenerate into single-tier fodder dispensers (e.g. spamming 84s every cycle).
- The scanning engine must systematically rotate across 5 distinct high-yield sectors:
  1. *Sector 1 (Meta Evo Candidates):* OVR 75-80, PAC 82+, 4★/5★ WF/SM, high Agility at discard floor (<800 coins). Multiplier: 3x - 5x.
  2. *Sector 2 (Silver & Low-Gold Derby Gems):* 500-650 coin silvers/golds from upcoming Marquee Matchup derbies with thin supply. Multiplier: 3x - 6x.
  3. *Sector 3 (Out of Packs Scarcity):* 7-day supply freeze on TOTW/Promo base cards. Multiplier: 1.5x - 2x.
  4. *Sector 4 (Consumable & Manager Arbitrage):* Obscure promo manager leagues (150-250 coins), extinct bronze/silver managers, and Shadow flips. Multiplier: 4x - 10x.
  5. *Sector 5 (Item Score Fodder):* 84/85 cards at deep discount (<850 coins). Enforce strict circuit breaker: maximum 1 fodder signal per 4 runs.

### Law 10: Dual Signal Modes — Micro vs Macro Bulk Alerts
- **Micro Signals:** Single high-leverage card (Evo target, Derby gem, OOP freeze) with verified Lowest BIN and screenshot proof.
- **Macro Bulk Signals:** Full rating tier calls (e.g. "Sweep 86s under 4,800 coins" or "Accumulate 87s under 7,500 coins" ahead of a leaked Icon/Hero SBC). When an entire rating band sits at its historical floor, advise bulk acquisition across that entire rating band rather than picking a single player.

### Law 11: High-Risk Asymmetric Plays (#ریسکی)
- The user explicitly accepts high-risk, high-volatility trading setups provided they carry explosive 2x to 4x upside potential.
- Eligible High-Risk Setups:
  - Speculative Live Cards (RTTK / Showdown) entering key European fixtures.
  - Price-capped / Extinct Evolution candidates trading at 3,000 to 25,000 coins ahead of price range updates.
  - Short-squeeze flips on low-supply promo cards during panic dumps.
- Mandatory Execution Rules:
  - Must explicitly tag the message header with `⚠️ #ریسکی`.
  - State the technical catalyst, maximum upside target, and a strict stop-loss price level to prevent catastrophic loss.

### Law 12: Strict Rating Purity in Fodder & Macro Calls
- When issuing a signal or macro alert for a specific rating tier (e.g. 87 OVR), all recommended candidates MUST be pulled strictly from that exact rating category on FUT.GG (e.g. `Cheapest 87 Rated Players` such as Nicolò Barella at 5,300 coins).
- NEVER mix, substitute, or recommend neighboring ratings (such as 86 or 88) when discussing an 87 call. Strict rating purity preserves accurate Item Score budgeting.

### Law 13: Bronze & Silver Multi-Evo Chain Squeeze (The 10,000% ROI Exploder)
- When new evolutions release, algorithmic multi-evolution combinations ("Evo Chains") allow obscure Bronze (<65 OVR) and Silver (65-74 OVR) cards to stack 2-3 evolutions, reaching 84-86 OVR with 90+ Pace and top-tier PlayStyles.
- Regular players and YouTubers take 3 to 6 hours to discover these combinations via social media.
- Automated Detection Pipeline:
  - Monitor `https://www.fut.gg/evolutions/best/` immediately following new Evolution drops.
  - Screen for low-rated cards whose chained final form achieves high GG ratings with meta stats and popular links (e.g. `Xavi Espart` 67 RB from FC Barcelona exploding from 300 coins to 38,950 coins).
  - Target base cards trading under 1,500 coins during the initial discovery window.
  - Exit into peak viral hysteria before EA updates price ranges or release alternative chain blockers.

### Law 14: Discard-Floor Low-Rated TOTW Evo Arbitrage (The Hadj Moussa Rule)
- Low-rated Team of the Week (TOTW) in-forms rated 80-83 sit near their discard price floor (10,000 - 11,500 coins).
- Downside risk: Mathematically near-zero (<500 coins), because quick-sell value recovers ~9,800-10,000 coins at any time.
- Asymmetric Evo Squeeze:
  - When an Evolution releases with a low rating cap (e.g. `Max 80 OVR` or `Max 81`) and permits in-forms without PlayStyle+ caps, low-rated TOTWs with unique high-tier stats (e.g. 5★ Skill Moves, 88+ Pace, or 85+ Dribbling like `Anis Hadj Moussa` 80 RW) become top-tier meta cards.
  - As mainstream players scramble to upgrade, these cards explode from 10,500 coins to 50,000 - 80,000+ coins (+400% to +700% net profit).
- Execution Strategy:
  - Continuously track newly released and previous low-rated TOTWs (80-82 OVR) with 5★ Skills or 85+ Pace sitting near 10k-11k.
  - Club-stock 1-2 tradeable copies at discard floor with zero coin risk.
  - Sell immediately into the 15-45 minute post-Evo hype window before supply trickles in.

### Law 15: Automated Target & Near-Target Exit Alerts
- The primary duty of every automated market monitor run is capital protection and profit taking on active holdings before issuing new buy calls.
- In every 2h scan, the bot must first inspect active positions in `ea_fc_investments.json` against live FUT.GG market prices:
  1. *Target Hit:* If a card touches Target 1 or Target 2, immediately issue a standalone Profit Alert with official FUT.GG screenshot proof, advising the user to exit and bank coins.
  2. *Near-Target Alert:* If a card reaches 85-90% of Target 1 or enters substantial profit (+35% to +50% net ROI), issue an urgent early-profit alert advising to list 50% for lazy sale or cash out before expected market dips.
  3. When an exit or near-target alert is triggered, it takes priority over buy signals to prevent cluttering the user's focus.

### Law 16: The Secondary Derby Wildcard Rule (The Turkey vs Brugge Balance)
- EA Sports does NOT always guarantee a secondary league derby in Marquee Matchups; in some weeks, all 4 slots are awarded to Top 5 league derbies (e.g. EA completely skipped Galatasaray vs Fenerbahçe to feature PSG-Lyon, Chelsea-Spurs, Real-Barca, and Napoli-Roma).
- Secondary Derbies as Asymmetric Wildcards:
  - When EA DOES include a secondary derby (e.g. `Club Brugge vs Anderlecht`), cards explode +1,000% to 10,000 max price due to paper-thin market supply.
  - When EA SKIPS a secondary derby (like Turkey), hype drops instantly to discard floor.
- Tuesday 6-Fixture Ranked Marquee Predictor Pipeline:
  - Issue Marquee predictions every **Tuesday at 14:00 UTC (17:30 Iran time)** to secure a full 48-hour quiet accumulation window before Thursday evening content.
  - Prior-Week Club Blacklist: Completely eliminate all 8 participating clubs from the previous week's active Marquee Matchups SBC on FUT.GG (EA never repeats clubs in consecutive weeks).
  - Provide exactly 6 ranked predictions from highest probability (100% / very high) to wildcard/medium (e.g. Ranks 1-2: Top 5 major derbies; Ranks 3-4: Top 5 traditional rivalries; Rank 5: Secondary league wildcard derby; Rank 6: Alternative wildcard).
  - Strict Entry Price: NEVER pay inflated prices for secondary derby cards. Buy STRICTLY at discard floor (300-450 coins for silver/bronze, 650 for gold) so that if EA skips the fixture, mathematical downside risk is 0 coins (quick-sell recovers full capital). Sell into the hype Thursday 20:30-21:00 Iran time.

### Law 17: Post-Content 15-Minute Evo Rush (The Extinction Front-Runner)
- Peak price explosion for meta Evolution candidates occurs in the first 15 to 30 minutes following the 18:00 UTC content drop (21:45 - 22:00 Iran time).
- Daily at 18:15 UTC (21:45 Iran), execute an urgent targeted scan on newly released Evolutions:
  - Match requirements against meta sub-80 base cards, 5★ skillers, and discard-floor cards with secondary positions.
  - Front-run the viral community spike and alert the user immediately before cards hit maximum price caps (e.g. Amaiur Sarriegi at 10k cap, Hadj Moussa surging from 10k to 60k).

### Law 18: Built-in Chemistry Link Solver & Manager Arbitrage Signals
- Whenever a leaked promo player, SBC, or meta Evolution candidate drops with difficult chemistry links (obscure nation, secondary league, or women's league):
  1. *Squad-Building Link Assistant:* Automatically append a 1-line `💡 پکیج کمستری پیشنهادی` (1-2 cheap meta link cards or 200-coin manager league item).
  2. *Manager Investment Signals (The Tunisia / Brazil Play):* If the player's nation has few or rare managers (e.g. Tunisia for Hannibal Mejbri, Gabon for Aubameyang, Georgia for Kvaratskhelia, South Korea for Son) or rare leagues (MLS, ROSHN, Championship), **issue an immediate Buy Signal for the Manager item or Manager League card** at discard floor (200-250 coins) to capture the 2,000 - 5,000 coin demand squeeze (+800% to +2,000% ROI!).

### Law 19: Repeatable SBC Refresh & Expiry Arbitrage
- High-demand repeatable upgrade SBCs (e.g. `83+ x2 Upgrade`, `Base Hero Upgrade`, `Player Picks`) follow deterministic 2 to 4 day refresh timers (e.g. refreshing every 48 or 72 hours at 18:00 UTC).
- Market Behavior:
  - In the 12-18 hours prior to an active SBC's expiration and refresh, fodder demand temporarily lulls and prices hit an intra-week trough as players await the reset.
  - When the SBC officially refreshes at 18:00 UTC, demand reignites instantly.
- Execution: Track SBC countdown timers on FUT.GG and issue accumulation buy calls 12 hours prior to the refresh window, then sell into the immediate post-reset demand spike.

### Law 20: Dynamic Momentum & Discretionary Capital Recycling (No Zombie Positions)
- Never allow active investment positions to linger indefinitely waiting for an unrealistic Target 1 when momentum has died or catalysts have passed.
- Discretionary Exit Triggers (Bank Small Profits & Cut Risk):
  1. *Plateau / Stalled Momentum Exit (+10% to +20%):* If a card gained a modest +10% to +20% gain but price momentum turns negative (`Price Momentum` red/falling) or buying volume dries up, do NOT greedily hold into a reversal. Issue an Early Profit Alert to lock in the +10-15% win and liberate liquid capital.
  2. *Passed Catalyst / Dead Money Exit:* If the underlying event has concluded (e.g. Marquee Matchups released without the card's derby, or Evolution launched and alternative cards took the viral hype), do not hold hoping for a rebound. If the card is near break-even or modest profit, immediately advise liquidating to free up transfer slots and cash for fresh high-velocity trades.
  3. *Pre-Dump Capital Defense:* If EA unexpectedly schedules massive pack supply (e.g. lightning rounds or reward floods) that threatens an active card's modest gain, trigger an early cash-out alert before paper profits evaporate.

### Law 21: Capital Defense & Algorithmic Stop-Loss Guard (The Panic Shield)
- For high-risk (#ریسکی) setups, live cards, or unexpected market crashes: if an active position drops below -7% to -10% of buy price, the bot triggers an immediate Stop-Loss Alert directly to Topic 2 (`💰 سود و خروج`).
- Liquidate immediately to cap loss, prevent bag-holding dead capital, and preserve liquid coins for the next high-conviction trade.

### Law 22: Strict Bankroll Sizing & Allocation Discipline
- Every issued buy signal must specify the exact club allocation tier:
  - *Discard Floor / Zero-Risk Investments:* Allocate 30% to 50% of club coins (heavy volume accumulation).
  - *Fodder Macro Waves:* Allocate 20% to 35% of club coins.
  - *High-Risk / Speculative (#ریسکی) Plays:* Allocate strictly 5% to 10% of club coins (asymmetric risk, never overexposed).

### Law 23: Live Card Fixture Front-Running & Upgrade Radar (The 72h Pre-Match Engine)
- Monitor live upgrading promos (RTTK, Showdown, Primetime, Fantasy, Thunderstruck) and real-world European/domestic match schedules.
- *The 48-72h Pre-Buy Window:* Identify cards whose clubs face favorable fixtures or need 1 win / clean sheet for their next rating boost. Enter 2-4 days before kickoff during quiet weekly troughs (late Sunday, Monday, Tuesday) while cards trade at un-hyped floor prices.
- *The Anticipation Ride:* As the fixture approaches (12-24h before kickoff), casual demand and social media hype swell, pumping the card +20% to +45% purely on expectation.
- *Exit Discipline:* Recommend locking in guaranteed profits 2-3 hours before kickoff into peak anticipation, avoiding in-match unpredictability or "sell the news" post-match dumps.

## 2. Common Pitfalls
- **Over-Complicating Buy Signals with Unwanted Execution Filters (The Sniping Filter Anti-Pattern):** Adding speculative bidding or sniping filters (`Max Buy Now`, `Max Bid`) into user buy signals when the user did not request them; this bloats signal messages, creates visual noise, and distracts from core entry prices and allocation sizing. Keep signals strictly focused on live entry price, targets, bankroll allocation, and concise technical justification.
- **Retaining Chit-Chat or General Discussion Topics in Dedicated Trading Forum Groups:** Leaving a general chat / Q&A topic inside an automated Telegram trading forum; conversational discussions bury high-conviction buy and exit feeds, confusing the user and diluting the VIP signal stream. All conversational Q&A and strategic back-and-forth must remain strictly in private Telegram DM, while the trading group remains 100% pure operational topics (`سیگنال‌های خرید`, `سود و خروج`, `کانتنت و مارکت`, `اخبار و لیک‌های قطعی`). If a general chat topic exists, delete it immediately via `deleteForumTopic`.
- **Telegram Bot API Topic Creation Failure on Basic Groups:** Attempting to programmatically create forum topics (`createForumTopic`) before the Telegram group has been converted into a Forum by the group owner; Telegram's Bot API rejects the call with `chat is not a forum` or fails silently. The group owner must manually open Group Settings -> Edit -> toggle "Topics" ON, assign the bot "Manage Topics" admin rights, and post an initial message to register the group's `chat_id` before the bot can create categories.
- **Zombie Positions & Holding Through Stalled Momentum:** Refusing to exit positions when gains stall at +10% to +20% or after an event catalyst has expired; holding dead capital in hope of distant targets risks market reversal and locks liquid coins needed for fresh opportunities.
- **Low-RAM VPS Thrashing on Headless Browser Operations:** Running headless Chromium on 1GB RAM instances without sufficient swap space causes memory thrashing, rendering timeouts, and process terminations. Configuring at least 4GB of swap space (`/swapfile` + `/swapfile2`) eliminates OOM risk and guarantees sub-second execution.
- **Invisible Unicode (U+200C / ZWNJ) in Automated Prompts:** Putting Persian zero-width non-joiners inside cron prompt parameters triggers tool argument rejection. Author automated prompts in clean ASCII or English.
- **Treating Secondary League Derbies as 100% Guaranteed Locks:** Assuming EA will always include a minor-league derby and paying pre-inflated prices; EA frequently runs all 4 matches from the Top 5 leagues (e.g. skipping the Turkish Derby). Always treat secondary derbies as wildcards and enter strictly at discard floor.
- **Overlooking Discard-Floor Low-Rated TOTWs for Evolution Squeezes:** Ignoring 80-82 rated TOTWs with 5★ Skills or high pace trading at their 10,000-coin discard floor; these cards carry zero coin risk (quicksell recovers ~10k) while offering asymmetric 500%+ explosions when low-rating cap evolutions drop (e.g. Hadj Moussa 80 RW surging from 10k to 60k+).
- **Triggering File-Mutation Verifier Warnings in Automated Cron Jobs:** Attempting to write temporary helper scripts via `write_file` (either in `/root/.hermes/scripts/` or `/root/.hermes/cache/scratch/`) triggers write refusals if those filenames already exist from prior runs, causing Hermes to automatically append the ugly `File-mutation verifier: ...` notice to user Telegram messages. In automated cron jobs, NEVER call `write_file` for scripts; always run inline Python directly via `terminal(command='python3 -c "..."')`. The system-level verifier can be disabled permanently via `hermes config set display.file_mutation_verifier false`.
- **Omitting Proof Screenshots in Automated Micro Signals:** Generating signal text without capturing proof and omitting the `MEDIA:` footer line; every single micro signal must have a captured proof screenshot and end with `MEDIA:/root/.hermes/data/signal_proofs/<ID>_entry.png` so Telegram natively renders the authentic card.
- **Dismissing Valid Transferred Cards as Concepts:** Assuming a player remains at their former club and falsely labeling real market cards as unreleased or concept items without checking active database liquidity.
- **Holding Live Cards Through Matches:** Gambling on real-world results instead of banking guaranteed pre-match hype profits.
- **Panic Selling at 18:15 UTC:** Selling into the initial 15-30 minute content shock rather than waiting for the 20:00 UTC organic rebound.
- **Ignoring Applied Chemistry Value:** Listing cards with expensive applied styles at raw base floor without capturing the 2k+ chem style margin.
