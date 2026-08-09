# Premarket Session: Overnight Catalyst & Opening Bias Analysis

**Skill Type**: TIER 1 | Macro & Screening (Pre-Investment)

This skill analyzes the premarket session (4:00 AM – 9:30 AM ET) to identify overnight catalysts, institutional positioning, and the likely opening bias for the regular trading session.

---

## ⚠️ PERMANENT RULES (Do Not Override)

1. **Language**: All responses MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always differentiate between "today" (current trading session) and "yesterday" (previous trading session).
3. **Data Verification**: Every data point must include: [value] + [source] + [timestamp]. If data cannot be verified, output: "DATA UNAVAILABLE — SOURCE NOT FOUND."
4. **Prohibited**: Guessing, inferring, or using "typical patterns" to fill data gaps.
5. **Earnings Dates**: Always verify earnings release date from company IR website or SEC EDGAR. Distinguish between (a) earnings release date, (b) release time (BMO/AMC), and (c) the first trading day post-earnings.

---

## ⚠️ MANDATORY PREMARKET SCAN PROTOCOL

Before populating ANY premarket data, you MUST execute web searches:

| Time | Action | Search Query | Required Output |
|------|--------|--------------|-----------------|
| **4:00 AM ET** | Initial scan | `"premarket gainers [DATE]"` | Top 10 gainers with % + sources |
| **7:00 AM ET** | Mid-session re-scan | `"premarket gainers [DATE]"` | New movers since 4:00 AM |
| **8:30 AM ET** | Final scan | `"premarket gainers [DATE]"` | Final list for opening |

**CRITICAL RULES**:
- **DO NOT** use placeholder tickers (PLTR, AAPL) in the output.
- **DO NOT** use hard-coded percentages (e.g., +8.2%) — fetch live data.
- If a search returns no results, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for premarket movers [DATE]."`
- All data must include source + timestamp.

## 1. Premarket Data Sources (Free & Accessible)

| Source | What It Provides | URL / Access |
| :--- | :--- | :--- |
| **Catalyst Edge** | 300+ SEC filings scored by 4 AM — pre-market gap plays, squeeze radar, insider clusters, options activity. Updated before 4 AM ET every weekday. | catalystedge.io (free, no login) |
| **Benzinga Pro** | Real-time news, earnings calendar, premarket movers | benzinga.com |
| **TradingView** | Premarket high/low levels, volume analysis, custom scans | tradingview.com |
| **Moomoo** | Free streaming pre-market/after-hour quotes, AI-powered monitoring, stock screeners | moomoo.com |
| **AInvest** | Free AI-powered screener for pre-market gainers/losers | ainvest.com |
| **Charles Schwab API** | Official quotes, fundamentals, and movers (for developers) | developer.schwab.com |

---

## 2. The Premarket Analysis Checklist (7 Steps — UPDATED)

### Step 0: Earnings Release Time Verification (MANDATORY for all EP stocks)

Before calculating the "Day" for any earnings mover, confirm the release time:

| Release Time | Release Date (Example) | Day 1 (First Trading Day) | Day 2 |
| :--- | :--- | :--- | :--- |
| **AMC** (After Market Close) | Aug 6 (Wed) | **Aug 7 (Thu)** | Aug 10 (Mon) |
| **BMO** (Before Market Open) | Aug 6 (Wed) | **Aug 6 (Wed)** | Aug 7 (Thu) |

**Rule**: If released **AMC**, the *next* calendar trading day is Day 1. If released **BMO**, the *current* calendar trading day is Day 1. Never classify based on calendar days alone.

---

### Step 1: Overnight Market Context

| Check | What to Look For | Source |
| :--- | :--- | :--- |
| **Overnight Futures** | S&P 500 (+/- %), Nasdaq (+/- %), Dow (+/- %) | TradingView, CNBC |
| **Overnight News** | Major earnings beats/misses, geopolitical events, macro data | Benzinga, Catalyst Edge |
| **Global Markets** | Asia session (Nikkei, HSI), Europe session (DAX, FTSE) | Bloomberg, Reuters |

**Rule**: If futures are down >1% and there's no specific catalyst, the market is in "risk-off" mode. Adjust position sizing accordingly.

---

### Step 2: Premarket Movers Scan

| Filter | Criteria | Purpose |
| :--- | :--- | :--- |
| **Top Gainers** | % change > 5%, volume > 50K | Identify catalysts driving upside |
| **Top Losers** | % change < -5%, volume > 50K | Identify negative catalysts |
| **Most Active** | Dollar volume > $10M | Institutional interest |
| **Gap Up/Down** | Price vs. previous close | Opening bias indicator |

**Output Format**:

| Ticker | Premarket % | Volume | Catalyst (Source + Timestamp) | Bias Signal |
|--------|-------------|--------|----------|-------------|
| [POPULATE FROM LIVE SCAN] | [LIVE %] | [LIVE VOLUME] | [LIVE CATALYST — source + timestamp] | [Bullish/Neutral/Bearish] |

---

### Step 2.5: Pre-market Mid-Session Re-scan (NEW — MANDATORY at 7:00 AM & 8:30 AM)

**Purpose**: Capture stocks that launch AFTER the initial 4:00-6:00 AM scan.

| Time | Action | Filter |
|------|--------|--------|
| **7:00 AM** | Re-scan all pre-market movers | % change from 4:00 AM low > +5% |
| **8:30 AM** | Final pre-market scan | Price > pre-market VWAP + volume > 50K |

**Rule**: Any stock with a >5% reversal from pre-market low AND a verifiable catalyst MUST be added to the morning watchlist, regardless of its initial scan classification.

---

### Step 3: Catalyst Quality Assessment

Not all premarket moves are equal. Rate each catalyst:

| Catalyst Type | Quality Score | Expected Duration |
| :--- | :--- | :--- |
| **Earnings Beat ( >10% surprise)** | ★★★★★ | Full session + follow-through |
| **Product Launch / FDA Approval** | ★★★★ | 1-3 days |
| **M&A / Takeover** | ★★★★★ | Multiple sessions |
| **Macro Data (CPI, Jobs)** | ★★★ | Intraday (fades by close) |
| **Analyst Upgrade/Downgrade** | ★★ | 1-2 hours |
| **Speculative "Hype" News** | ★ | Fades within 30 minutes |

**Rule**: Only act on ★★★★+ catalysts. Ignore the rest.

---

### Step 4: Complete EP Scan — Yesterday's Earnings (MANDATORY — UPDATED)

> **⚠️ CRITICAL**: This step forces a full scan of ALL yesterday's earnings, regardless of direction or market cap. The **Release Time (BMO/AMC)** column is mandatory to calculate the correct trading day.

**Purpose**: Identify ALL stocks that reported earnings yesterday (or the previous trading day) — regardless of direction or market cap — and classify them for today's trading.

| Action | Source | Output |
| :--- | :--- | :--- |
| 1. Get list of ALL companies that reported earnings yesterday | MarketBeat / Yahoo Finance / Benzinga earnings calendar | Full list of tickers |
| 2. For EACH ticker, confirm **Release Time** (BMO or AMC) | Company IR / Yahoo Finance | BMO / AMC |
| 3. Calculate Day classification: If **AMC** → Today is **Day 1**. If **BMO** → Today is **Day 2**. | Manual calculation | Day 1 / Day 2 / Day 3+ |
| 4. Record after-hours price change (from regular close) | Yahoo Finance / TradingView | Gap % + direction |
| 5. Classify each as: Positive EP, Negative EP, or Neutral EP | Manual classification | Category |
| 6. For each Negative EP (> -10%), assess if the drop is: | Management commentary, 10-Q/K | Fundamental vs. Technical |

**Output Format (MANDATORY)** :

| Ticker | Day | Release Date | **Release Time (BMO/AMC)** | Gap % | Category | Catalyst Summary (Source + Timestamp) | Action |
|--------|-----|-------------|----------------------------|-------|----------|------------------|--------|
| [POPULATE FROM LIVE EARNINGS SCAN] | [CALCULATED] | [VERIFIED DATE] | [BMO/AMC — verified] | [LIVE %] | [Positive/Negative/Neutral] | [From earnings release — source + timestamp] | [Action] |

**Key Rule**: All Negative EP candidates with a drop >10% must be explicitly listed — either as a "Watch" candidate with entry parameters or a "Pass" with a clear rationale. No Negative EP can be silently ignored.

---

### Step 5: Dark Pool & Institutional Flow

Dark pools are private trading venues where large institutional orders are executed away from public exchanges. These price levels often act as strong support and resistance.

| Signal | What It Means | Action |
| :--- | :--- | :--- |
| **Large block trade above VWAP** | Institutional accumulation | Bullish bias |
| **Large block trade below VWAP** | Institutional distribution | Bearish bias |
| **Unusual options activity (calls)** | Smart money betting on upside | Watch closely |
| **Unusual options activity (puts)** | Smart money hedging or betting downside | Caution |

**Free Tool**: Catalyst Edge provides pre-market gap plays and squeeze radar before 4 AM ET.

---

### Step 6: Technical Levels for Opening Range

| Level | Definition | Trading Implication |
| :--- | :--- | :--- |
| **Premarket High** | Highest price during premarket (4:00-9:30 AM ET) | Resistance level; breakout above = bullish |
| **Premarket Low** | Lowest price during premarket | Support level; breakdown below = bearish |
| **Premarket VWAP** | Volume-weighted average price | "Fair value" reference for opening |
| **Previous Day Close** | Regular session closing price | Gap fill magnet |

**The Premarket Range Rule**: The premarket high and low often act as magnets for price during regular hours. If price breaks above premarket high with volume, expect continuation. If it breaks below premarket low, expect further downside.

---

### Step 7: Daily Trading Plan

Before the bell, finalize your plan:

| Item | Your Answer |
| :--- | :--- |
| **Stocks to Watch** | (List 3-5 tickers from premarket scan + EP scan) |
| **Entry Levels** | (Price points with rationale) |
| **Stop Loss** | (Price level where thesis is invalidated) |
| **Position Size** | (% of portfolio / dollar amount) |
| **Catalyst to Monitor** | (Earnings, economic data, news) |

---

### Step 8: Planned Exits — Stop-Loss & Trailing Stop (MANDATORY)

Before market open, review **ALL open positions** for exit triggers:

| Ticker | Current Price | Stop Type | Stop Price | Trigger Action |
|--------|--------------|-----------|------------|----------------|
| PLTR | $152 | Technical | $138 | Alert if breach |
| LASR | $59 | **Structural** | **Sell immediately** | Thesis broken |
| WDC | $460 | Soft Stop | $420 | Alert if breach |

**Mandatory Checks**:
- [ ] Has thesis changed? → Structural stop
- [ ] Is there a new negative catalyst? → Structural stop
- [ ] Is this a normal pullback? → Technical stop (soft)
- [ ] Is VIX > 25? → Volatility stop (wider buffer)

**Rule**: Every position must have a defined stop-loss before market open.

---

## 3. Premarket "Red Flag" Signals

| Red Flag | What It Means | Action |
| :--- | :--- | :--- |
| **Gap up on no news** | Likely manipulation or low-float squeeze | Avoid chasing |
| **Premarket volume < 50K** | Illiquid; price can collapse at open | Avoid |
| **Insider selling coinciding with gap up** | Insiders using hype to exit | Sell / Avoid |
| **Stock is up >20% premarket** | Extreme move; risk of "fade at open" | Wait for pullback |
| **Multiple competing catalysts** | Conflicting signals; unclear direction | Sit out |

---

## 4. The "Retail Trader's Disadvantage"

Retail traders often experience latency disadvantage in pre-market. Institutional traders with colocation or dark-pool access see order imbalances minutes before they appear on public feeds. By the time a retail trader notices a pre-market move, the bulk of the institutional positioning is already complete.

**Mitigation**: Don't chase premarket spikes. Wait for the first 15-30 minutes of regular trading to see if institutions validate the move.

---

## 5. Execution Output

When you ask me to run this skill, I will produce:

## Premarket Session Report — [Date]

### 1. Overnight Context
- Futures: S&P [X]%, Nasdaq [X]%
- Key Overnight News: [summary]
- Global Markets: [summary]

### 2. Premarket Movers (Top 5)
| Ticker | Price | % Change | Volume | Catalyst | Quality |
|--------|-------|----------|--------|----------|---------|

### 3. Complete EP Scan — Yesterday's Earnings (MANDATORY)
| Ticker | Day | Release Time | Gap % | Category | Catalyst Summary | Action |
|--------|-----|--------------|-------|----------|------------------|--------|

### 4. Institutional Flow Signals
- Dark Pool Prints: [summary]
- Unusual Options Activity: [summary]

### 5. Opening Range Levels
| Ticker | Premarket High | Premarket Low | VWAP | Previous Close |
|--------|---------------|---------------|------|----------------|

### 6. Daily Trading Plan
- Stocks to Watch: [3-5 tickers]
- Entry Levels: [prices]
- Stop Loss: [prices]
- Position Size: [recommendation]

### 7. Verdict
- Opening Bias: Bullish / Bearish / Neutral
- Recommended Action: [Buy / Hold / Wait / Sell]