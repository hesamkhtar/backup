---
name: ea-fc-serverless-bot
description: "Use when building EA FC serverless bots on Cloudflare."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [EAFC, UltimateTeam, Trading, Cloudflare, Serverless, Puppeteer, D1, Telegram]
    related_skills: [ea-fc-trading, ea-fc-pro-market-playbook]
---

# EA FC Serverless Trading Bot Architecture & Deployment

Comprehensive guide for building, deploying, and maintaining 24/7 autonomous EA Sports FC Ultimate Team transfer market bots using Cloudflare Workers, Cloudflare D1 (SQLite), Cloudflare Browser Rendering (@cloudflare/puppeteer), and Telegram Bot API.

## Procedure

### 1. Architectural Architecture & Free Tier Constraints
- **The Serverless Browser Rendering Engine:**
  - FUT.GG employs client-side React hydration and cryptographic token signing (`/api/fut/price-access/sign/`). Raw HTTP GET requests return unhydrated skeleton placeholder bars (`.animate-pulse`), and direct API calls return `HTTP 403 Forbidden`.
  - In Cloudflare Workers, bind Browser Rendering (`browser: { "binding": "MYBROWSER" }` in `wrangler.jsonc`) and dynamically import `@cloudflare/puppeteer` (`await import('@cloudflare/puppeteer')`).
  - Cloudflare Workers Free accounts include **10 minutes per day** of headless browser time. At ~5-8 seconds per check, a 2-hour scan cycle consumes ~1.5 to 2.0 minutes per day (<20% of free quota).
- **Navigation Timeout on Ad-Heavy Sites (domcontentloaded vs networkidle2):**
  - Never use `waitUntil: 'networkidle2'` on ad-supported platforms like FUT.GG. Continuous advertising streams, tracking beacons, and video players prevent network activity from ever dropping, causing `Navigation timeout of 35000 ms exceeded` and worker failures.
  - Always navigate with `waitUntil: 'domcontentloaded'` (resolves in 1-2 seconds) followed by explicitly waiting for the target DOM element (`waitForFunction(() => document.querySelector('.tabular-nums'))`).
- **UniConsent Cookie Backdrop Dismissal (Mandatory in Cloudflare Workers):**
  - Because Cloudflare Workers run in global/EU edge datacenters, European GDPR/TCF consent popups (specifically UniConsent with `#uniccmp`, `.unic-modal-container`, and `Agree and proceed` buttons) render across the entire viewport with a dark backdrop.
  - *Dual Failure Mechanism:*
    1. Screenshots capture the dark translucent backdrop obscuring the player card and live stats.
    2. Heuristic text search for `Lowest BIN` captures relative timestamp strings right below the header (e.g., `Lowest BIN - 6 seconds ago` returning `6` coins) instead of the actual card price.
  - *Execution Sequence in `page.evaluate`:*
    1. Click any button matching "agree and proceed" / "consent" / "accept all".
    2. Completely remove `#uniccmp`, `.unic-modal-container`, `.unic-bar`, and `[class*="unic-"]` elements from the DOM.
    3. Reset `document.body.style.overflow = 'auto'` and `document.documentElement.style.overflow = 'auto'`.
- **Targeting Lowest BIN vs Item Score (Grading Score Collisions):**
  - On FUT.GG card profiles, the SBC Item Score (`Grading Score`, e.g. `830` for 84s) renders inside a `.tabular-nums` div located higher in the DOM than Lowest BIN.
  - Generic selectors querying the first `.tabular-nums` >= 150 mistakenly extract the SBC Item Score (830) instead of the market price (950).
  - Explicitly locate the element with text `Lowest BIN`, traverse to its card container (`header.closest('.flex.flex-col')`), and extract specifically from `.text-2xl .tabular-nums` or `img[alt*="Coin"] ~ span`.
- **Cloudflare Workers Cron Trigger Ceiling (5 Crons Cap):**
  - Cloudflare Free accounts enforce an account-wide limit of **5 cron triggers** (API error `code: 10072: This account has reached the Workers Free limit of 5 cron triggers per account`).
  - Consolidate schedules into 3 core triggers (`0 */2 * * *`, `0 18 * * *`, `15 18 * * *`) and handle weekly events (Tuesday Marquee, Monday Audit) conditionally in code using `new Date().getUTCDay()`.
- **Flagged `workers.dev` Subdomain Bypass (Custom Domain Routing):**
  - If an account's `*.workers.dev` subdomain is edge-blocked (HTTP 500 / `error code: 1101`), attach a custom domain or subdomain in `wrangler.jsonc` via `routes: [{ pattern: "hostname", custom_domain: true }]`.

### 2. Workers AI Integration & Model Selection
- **Workers AI Binding:** Bind Cloudflare Workers AI natively via `"ai": { "binding": "AI" }` in `wrangler.jsonc`.
- **Model Selection for Telegram Chat (Avoid Reasoning Loops):**
  - Avoid reasoning/distilled models like DeepSeek-R1-Distill for interactive Telegram chat. In non-streaming serverless workers, they exhaust token limits generating internal `<think>...</think>` monologues and regurgitating system prompts.
  - Use fast, direct instruct models like `@cf/mistralai/mistral-small-3.1-24b-instruct` or `@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
- **Dynamic Clock & Market Phase Injection (Preventing Day Hallucinations):**
  - Models without runtime timestamps hallucinate arbitrary days of the week based on static prompt text.
  - Dynamically compute live UTC and Iran Standard Time (`now.getTime() + 3.5 * 3600 * 1000`), day of week in Persian, and current weekly market phase, and inject into the system prompt on every invocation.

### 3. Telegram Routing & 5-Topic Forum Architecture
- **Standard 5-Topic Hierarchy:**
  1. `📢 سیگنال‌های خرید` (Buy Signals)
  2. `💰 سود و خروج` (Profit & Target Exits)
  3. `⚡️ کانتنت روزانه و مارکت` (Daily 21:30 & Weekly Marquees)
  4. `💬 گپ و گفتگو` (Conversational AI Chat)
  5. `🚨 اخبار و لیک‌های قطعی` (Confirmed Leaks & Datamines)

### 4. Pro Trading Rules in Serverless Code
- **15-Minute Evo Rush (21:45 Iran / 18:15 UTC):**
  - Runs 15 minutes after content drop. Scans newly released evolutions on FUT.GG for sub-80 meta candidates (Pace >= 82, 4★ WF, discard floor), captures screenshot proof, and dispatches to Topic 1 before price cap extinction.
- **Weekly Consumables Wave (Sunday/Monday):**
  - Evaluates `Anchor` and `Shadow` chem style pricing. If Anchor touches weekly trough (<= 1,100 coins), issues Buy Signal and logs to D1. Liquidates Thursday/Friday into pre-Weekend League team assembly.
- **Fodder Item Score Arbitrage (84s vs 85s):**
  - In streamlined point SBCs, 84s yield 830 points (vs 410 for 83s). Accumulate 84s under 850 coins.
- **Law 20 Momentum / Early Exit:**
  - Check active positions every 2h. If Target 1 is hit OR net gain exceeds +35% to +50%, dispatch an Exit Alert to Topic 2 (`💰 سود و خروج`) with proof screenshot and update status to `WIN` in D1.

## Pitfalls
- **Using 'networkidle2' on Ad-Heavy Sites in Cloudflare Puppeteer:** Setting `waitUntil: 'networkidle2'` on platforms with persistent advertising scripts, tracking beacons, and video streams; network connections never drop to zero, causing a 35-second navigation timeout that halts worker execution. Always navigate using `waitUntil: 'domcontentloaded'` and wait specifically for the target DOM element.
- **Hardcoding Destination Chat ID on Webhook Command Responses:** Using static `env.TELEGRAM_CHAT_ID` for responding to incoming Telegram commands; if the bot is added to another group or messaged in DM, responses fail to deliver to the invoking chat. Always pass `message.chat.id` and `message.message_thread_id` dynamically to reply helpers.
- **UniConsent Cookie Backdrop Obscuring Cloud Screenshots & Capturing Timestamp Digits as Prices:** Failing to dismiss and strip UniConsent GDPR modals in cloud-rendered headless browsers; screenshots capture dark translucent overlays and regex parsers capture relative timestamp numbers (e.g. reporting 6 coins from "6 seconds ago") instead of the real coin price. Always click Agree, remove `#uniccmp` from the DOM, and enforce `parsed >= 150`.
- **Top-Level Static Import of `@cloudflare/puppeteer`:** Importing `@cloudflare/puppeteer` statically at the module top level instead of dynamic `await import(...)`; introduces unnecessary worker startup overhead and causes runtime crashes on non-browser endpoints.
- **Exceeding Cloudflare Free Plan 5 Cron Trigger Ceiling (Code 10072):** Adding individual cron schedules for every feature (2h monitor, daily content, evo rush, marquee predictor, weekly audit); Cloudflare Free accounts reject deployments exceeding 5 cron triggers across the account. Consolidate into 3 core schedules and evaluate day/hour in code.
- **Passing `message_thread_id` to Telegram Private DMs:** Appending forum topic IDs to `sendMessage`/`sendPhoto` when `chat_id` is a private user ID (`> 0`); Telegram rejects the payload with `Bad Request`. Only attach `message_thread_id` when targeting forum supergroups (`-100...`).
- **Seeding Historical Signal Logs into Fresh Bot Deployments:** Including past trade records in starter SQL files for a new user deployment; this causes `/status` to report dozens of historical trades and confuses the user into thinking the bot is running on a stale session. Always deliver clean empty tables on new deployments.
- **Stumbling on Cloudflare Error 1101 on Blocked workers.dev Subdomains:** Deploying workers to an account whose `*.workers.dev` subdomain has been flagged or blocked by Cloudflare (e.g. from prior proxy/VPN worker traffic), causing all requests to return HTTP 500 / Error 1101 before worker initialization; do not waste time debugging worker code. Bypass workers.dev entirely by configuring a custom domain in `wrangler.jsonc` via `routes: [{ pattern: "<hostname>", custom_domain: true }]`.
- **Exposing User Trading Bots via Public Repositories:** Scaffolding or pushing trading bots, scrapers, database seeds, or automation code to GitHub with default public visibility; this exposes sensitive investment databases, custom trading thresholds, and Telegram chat identifiers. When initializing or pushing repositories on behalf of the user, ALWAYS pass `"private": true` from the initial repository creation API call.
