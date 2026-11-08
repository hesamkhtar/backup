---
name: ea-fc-fast-trading
description: "Use when executing fast EA FC flips, sniping, and bidding."
version: 1.4.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, Trading, FastFlips, Sniping, MassBidding, ChemStyles, Gaming]
    related_skills: [ea-fc-trading, ea-fc-pro-market-playbook]
---

# EA FC Fast Trading, Sniping & Instant Flipping Architecture

Comprehensive operational methodology for executing short-window, high-velocity transfer market trades in EA Sports FC Ultimate Team (Console PS5/Xbox).

## When to Use
Use when:
- Executing intraday, short-window transfer market flips (under 15-30 minutes turnaround).
- Scouting and issuing Bid-to-BIN spread opportunities (net profit >= 250 coins).
- Running mass bidding on high-demand gold, silver, or consumable markets.
- Sniping mispriced 59th-minute listings, rare managers, or chemistry style arbitrage.
- Formatting signals specifically for Topic 5 (`🎯 ترید سریع و اسنایپ`, thread_id: 196).

## Core Principle: Trading vs Investing
- **Investing:** Multi-hour to multi-day capital lockup anticipating a catalyst (SBC, promo, matchday). High profit percentage (+30% to +100%), lower velocity.
- **Fast Trading / Flipping:** Zero holding time. Buy right now via open bid or sniping, and IMMEDIATELY relist at higher market/lazy price. Velocity-driven: repeat 10-30 times an hour to compound coins without overnight price exposure risk.

## The 7 Core Fast Trading Categories

### 1. Bid-to-BIN Spread Arbitrage (شکارچی اختلاف بید تا بایناو - The Golden Spread)
- **The Concept:** The most profitable and rarest cards in FC 27 trading are cards whose live Lowest BIN has a wide gap (500 to 2,500+ coins) from where open bids regularly end.
- **Why It's Hard to Find for Humans:** Most players watch high-profile cards (where 50 people fight over every bid, leaving 0 margin) or pure discard fodder (where margin is only 50 coins). Golden Spread cards hide in:
  - *Niche Meta Golds (OVR 81-83):* Top-league cards with high pace/links that people need for SBCs or weekend teams, but aren't trendy enough to have bidding bots camping on them.
  - *Secondary-League / Women Specials (TOTW 80-84, Promo Cards 12k-30k):* Lowest BIN sits firmly at 18,000 coins, but open bids regularly expire at 12,500 - 14,000 coins due to low bidding density!
- **The Spread Formula:**
  $$\text{Net Spread} = (\text{Lowest BIN} \times 0.95) - \text{Winning Bid}$$
  When Net Spread $\ge$ 250 to 2,000+ coins, the card qualifies as a Golden Spread target (minimum profit floor: 250 coins net after EA 5% tax).
- **Execution:**
  1. Win 3 to 10 cards uncontested via open bidding near the expiry mark.
  2. IMMEDIATELY relist at Lowest BIN (or Lowest BIN minus 100 coins for guaranteed 10-minute liquidation).
  3. Clear pure instant profit with zero multi-day market risk.

### 2. Content Panic Rebound Flips (فلیپ ریباند پنیک کانتنت ۲۱:۳۰ - VIP Rebound)
- **The Market Mechanics:** At 18:00 UTC (21:30 Iran), when big promos, pack lightning rounds, or hyped SBCs drop, casual players dump their valuable meta cards on panic open bids or underpriced BINs to quickly fund new packs.
- **The Golden Rebound Window (21:45 to 22:15 Iran / 18:15 to 18:45 UTC):** During this 30-minute panic selloff, high-demand meta cards drop 10% to 25% below their true market value due to temporary oversupply.
- **Execution:**
  1. Scan for popular meta cards (82-88 OVR) that experienced an abrupt -10% to -20% dip right after 21:30.
  2. Snatch them up at the panic trough via lowest BIN or expiring open bids.
  3. List immediately at the normal pre-content price (or hold 1-2 hours until midnight when the panic subsides and prices bounce back).
  4. Net margin: +15% to +30% pure rebound profit!

### 3. High-Spread Niche Sectors (سیلورها، مربی‌ها، کمستری و لیگ مربی)
- **The Highest ROI in FC 27 Trading:** These non-player and niche items have the highest percentage spreads because pack supply is low and casual players dump them at 150-200 coin minimum bid without checking prices:
  1. *Rare Nation Managers (مربی‌های نایاب):* Brazil, Netherlands, France, Colombia, Norway, Egypt. Open bids slip through at 150-300 coins while Lowest BIN is 1,500 to 5,000 coins (+500% to +1,500% ROI instant flip!).
  2. *In-Demand Silvers (سیلورهای کلیدی):* Top-5 league or high-pace silvers needed for Marquee Matchups or Evolutions. Bids sit at 150-300 coins, Lowest BIN at 1,200 - 3,500 coins.
  3. *Manager League Modifiers (لیگ مربی):* Premier League, LaLiga, Serie A. Bid at 200 coins, relist at 800 - 1,800 coins.
  4. *Raw Chemistry Styles (کمستری‌های پرمصرف):* Shadow, Hunter, Anchor. Bid 700-1,100 coins during low-traffic hours, relist at 1,800 - 3,000 coins during peak hours.

### 4. Mass Bidding (اوپن بید گروهی)
- **Target:** High-liquidity base cards (82-84 meta golds, in-demand SBC requirements, discard TOTWs).
- **Calculation Rule:**
  $$\text{Max Bid} = (\text{Lowest BIN} \times 0.95) - \text{Target Profit}$$
  Minimum target profit: 250 coins net per card.
- **Execution:** Place maximum calculated bids across 20-40 cards simultaneously expiring within 5-10 minutes. Win rate typically 25% - 40%.
- **Exit:** Immediately relist won cards on a 1-hour cycle at exact live Lowest BIN (or +100 coins) for instant liquidation.

### 5. 59th-Minute Sniping (اسنایپ زیر قیمت مارکت)
- **Target:** Meta players or high-demand evolution candidates.
- **Filter Setup:** Set `Max Buy Now` at 15% to 25% below live Lowest BIN to cover EA 5% tax and lock in guaranteed margin.
- **Execution:** Fast cycle min-bid to refresh market results; purchase immediately on discovery.
- **Exit:** Immediately relist at Lowest BIN. Zero holding time.

### 6. Chemistry Style Arbitrage (فلیپ کمستری شادو و هانتر روی بازیکن)
- **Target:** Meta CBs, fullbacks, CDMs (looking for `Shadow`) or meta STs/wingers (looking for `Hunter`).
- **Filter Setup:** Filter by player name + Chemistry Style: `Shadow` (or `Hunter`). Set `Max Buy Now` equal to the raw card's Lowest BIN.
- **Mechanism:** Casual users frequently list players with applied Shadow/Hunter at default un-styled price.
- **Exit:** Buy at raw floor, immediately relist at `Raw Lowest BIN + 1,200 to 2,000 coins`. Sells rapidly within 15-30 minutes.

### 7. Lazy Listing Arbitrage (فلیپ خریدار تنبل)
- **Target:** Highly demanded SBC fodder (83, 84, 85) or popular squad-building meta cards.
- **Execution:** Buy at the exact Lowest BIN (or winning bid).
- **Relist Strategy:** Immediately list for 1 hour at +10% to +15% above Lowest BIN. Casual companion app users and players sorting by remaining time frequently purchase these lazy listings.

## Telegram Output Format for Topic 196 (🎯 ترید سریع و اسنایپ)

Header: ⚡️ **سیگنال ترید سریع و اسنایپ (Fast Flip - PS5/Xbox)**
• کارت: `Player Name` (Rating OVR - Post)
• متد ترید: [اسپرد بید تا بایناو (Golden Spread) / ماس بیدینگ / اسنایپ ۵۹ / فلیپ کمستری / لیزی فلیپ]
• قیمت خرید هدف (بید یا اسنایپ): X کوین
• قیمت فروش فوری (Relist): Y کوین
• اختلاف / سود خالص هر کارت: +Z کوین (پس از کسر ۵٪ مالیات)
• سرعت نقدشوندگی: زیر ۵ تا ۱۵ دقیقه
• دستور اجرا: [دستور کوتاه بید زدن تا سقف X و لیست فوری روی بایناو Y]

## Pitfalls
- **Excluding Non-Player and Consumable Markets from Fast Flips:** Restricting fast bidding/sniping solely to gold players; rare nation managers, in-demand silver cards, chemistry styles, and manager league modifiers frequently offer 300% to 1,500% net spreads with zero bidding competition.
- **Enforcing Arbitrary 500+ Coin Spread Floors on High-Velocity Flips:** Rejecting 250-400 coin spread cards; on high-volume bidding cycles, 250 coins net after tax compounds to 5,000-10,000 pure coins per hour with instant liquidation.
- **Conflating Fast Flips with Multi-Day Investments in Signal Delivery:** Posting fast flips or execution filters into the core buy signal topic (Topic 6); fast flips belong strictly in Topic 196 (`🎯 ترید سریع و اسنایپ`), while Topic 6 remains dedicated to multi-hour/multi-day catalyst investments.
- **Holding Fast Flips Through Market Shifts:** Treating a fast flip as a long-term investment. If a card was bought for a quick flip, list it immediately. Holding invites price degradation.
- **Ignoring the EA 5% Transfer Tax in Fast Trades:** Fast trades have tighter margins. Always compute $(\text{Sell Price} \times 0.95) - \text{Buy Price} \ge 250$ before issuing the signal.
- **Overbidding in Mass Bids:** Getting caught in bidding wars above Max Bid. Set the firm cap and let contested cards go.
