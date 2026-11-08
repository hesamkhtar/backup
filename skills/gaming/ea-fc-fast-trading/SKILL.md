---
name: ea-fc-fast-trading
description: "Use when executing fast EA FC flips, sniping, and bidding."
version: 1.1.0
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

## Core Principle: Trading vs Investing
- **Investing:** Multi-hour to multi-day capital lockup anticipating a catalyst (SBC, promo, matchday). High profit percentage (+30% to +100%), lower velocity.
- **Fast Trading / Flipping:** Zero holding time. Buy right now via open bid or sniping, and IMMEDIATELY relist at higher market/lazy price. Velocity-driven: repeat 10-30 times an hour to compound coins without overnight price exposure risk.

## The 5 Core Fast Trading Categories

### 1. Bid-to-BIN Spread Arbitrage (شکارچی اختلاف بید تا بایناو - The Golden Spread)
- **The Concept:** The most profitable and rarest cards in FC 27 trading are cards whose live Lowest BIN has a wide gap (500 to 2,500+ coins) from where open bids regularly end.
- **Why It's Hard to Find for Humans:** Most players watch high-profile cards (where 50 people fight over every bid, leaving 0 margin) or pure discard fodder (where margin is only 50 coins). Golden Spread cards hide in:
  - *Niche Meta Golds (OVR 81-83):* Top-league cards with high pace/links that people need for SBCs or weekend teams, but aren't trendy enough to have bidding bots camping on them.
  - *Secondary-League / Women Specials (TOTW 80-84, Promo Cards 12k-30k):* Lowest BIN sits firmly at 18,000 coins, but open bids regularly expire at 12,500 - 14,000 coins due to low bidding density!
- **The Spread Formula:**
  $$\text{Net Spread} = (\text{Lowest BIN} \times 0.95) - \text{Winning Bid}$$
  When Net Spread $\ge$ 500 to 2,000+ coins, the card qualifies as a Golden Spread target.
- **Execution:**
  1. Win 3 to 10 cards uncontested via open bidding near the expiry mark.
  2. IMMEDIATELY relist at Lowest BIN (or Lowest BIN minus 100 coins for guaranteed 10-minute liquidation).
  3. Clear pure instant profit with zero multi-day market risk.

### 2. Mass Bidding (اوپن بید گروهی)
- **Target:** High-liquidity base cards (82-84 meta golds, in-demand SBC requirements, discard TOTWs).
- **Calculation Rule:**
  $$\text{Max Bid} = (\text{Lowest BIN} \times 0.95) - \text{Target Profit}$$
  Minimum target profit: 200 to 500 coins per card.
- **Execution:** Place maximum calculated bids across 20-40 cards simultaneously expiring within 5-10 minutes. Win rate typically 25% - 40%.
- **Exit:** Immediately relist won cards on a 1-hour cycle at exact live Lowest BIN (or +100 coins) for instant liquidation.

### 2. 59th-Minute Sniping (اسنایپ زیر قیمت مارکت)
- **Target:** Meta players or high-demand evolution candidates.
- **Filter Setup:** Set `Max Buy Now` at 15% to 25% below live Lowest BIN to cover EA 5% tax and lock in guaranteed margin.
- **Execution:** Fast cycle min-bid to refresh market results; purchase immediately on discovery.
- **Exit:** Immediately relist at Lowest BIN. Zero holding time.

### 3. Chemistry Style Arbitrage (فلیپ کمستری شادو و هانتر)
- **Target:** Meta CBs, fullbacks, CDMs (looking for `Shadow`) or meta STs/wingers (looking for `Hunter`).
- **Filter Setup:** Filter by player name + Chemistry Style: `Shadow` (or `Hunter`). Set `Max Buy Now` equal to the raw card's Lowest BIN.
- **Mechanism:** Casual users frequently list players with applied Shadow/Hunter at default un-styled price.
- **Exit:** Buy at raw floor, immediately relist at `Raw Lowest BIN + 1,200 to 2,000 coins`. Sells rapidly within 15-30 minutes.

### 4. Lazy Listing Arbitrage (فلیپ خریدار تنبل)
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
- **Holding Fast Flips Through Market Shifts:** Treating a fast flip as a long-term investment. If a card was bought for a quick flip, list it immediately. Holding invites price degradation.
- **Ignoring the EA 5% Transfer Tax in Fast Trades:** Fast trades have tighter margins (300-1,000 coins). Always compute $(\text{Sell Price} \times 0.95) - \text{Buy Price}$ before issuing the signal.
- **Overbidding in Mass Bids:** Getting caught in bidding wars above Max Bid. Set the firm cap and let contested cards go.
