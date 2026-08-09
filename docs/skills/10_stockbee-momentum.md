# Stockbee Momentum & Episodic Pivot Screener — Full Integrated Version (with VCP)

**Purpose**: Identify short-term momentum trading opportunities using Stockbee/Pradeep Bonde's methodology, plus Volatility Contraction Pattern (VCP) setups from Mark Minervini. This is a **trading overlay** on top of your core value portfolio — designed to generate alpha from catalyst-driven moves and technical breakouts while maintaining strict risk discipline.

---

## ⚠️ PERMANENT RULES (Do Not Override)

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always state "today" vs. "yesterday" explicitly.
3. **Data Verification**: Every data point must include source + timestamp. If unverified → state "DATA UNAVAILABLE."
4. **No Inference**: Never guess price movements. Only use verified data.
5. **Earnings Dates**: Always verify release date **AND TIME (BMO/AMC)** from company IR or SEC EDGAR. Distinguish between "release day" and "first trading day post-earnings" based strictly on release time.

---

## ⚠️ LIVE DATA FETCHING PROTOCOL (MANDATORY — Step 0)

Before executing ANY part of this screener, you MUST perform the following web searches:

| Search Item | Query Template | Required Source | Output Requirement |
|-------------|----------------|-----------------|-------------------|
| **Current Pre-market Movers** | `"premarket gainers [CURRENT_DATE]"` | Benzinga / TradingView | Populate the "Catalyst" column with actual tickers |
| **Yesterday's Earnings Releases** | `"earnings calendar [YESTERDAY'S_DATE]"` | MarketBeat / Yahoo Finance | Populate the EP scan with actual tickers and BMO/AMC times |
| **Current VIX Level** | `"VIX today"` | CBOE / Yahoo Finance | Used for volatility stop adjustment |
| **Current Portfolio Equity** | Parse the provided `Portfolio_Positions_*.csv` | Fidelity CSV | Used for position sizing calculations |

**CRITICAL RULES**:
- If a search returns no results, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [query]."`
- **DO NOT** use placeholder tickers (e.g., `PLTR`, `AAPL`) or placeholder prices (`$X`) in the final output.
- **DO NOT** use examples from this document as current trading recommendations. Examples are illustrative only.

---

## PART 1: EP DAY CLASSIFICATION PROTOCOL (Mandatory)

**Before classifying any stock as "Day 1 EP"** , run the following verification:

### Step 0: Verify Earnings Release Date AND Time

| Action | Source |
|--------|--------|
| 1. Search `"[TICKER] earnings release date [MONTH YEAR]"` | Google / MarketBeat |
| 2. Confirm the **exact calendar date** of the release | MarketBeat, Yahoo Finance, company IR |
| 3. Confirm **release time** (BMO or AMC) | Same sources |
| 4. Calculate Day count based on release time: | Manual calculation |

### Day Classification Rules (Strict BMO/AMC Logic)

| Release Time | Calculation Rule | Day 1 (First Trading Day) | Day 2 |
|--------------|-------------------|---------------------------|-------|
| **AMC** (After Market Close) | Today = [Release Date + 1 trading day] | The NEXT trading day after the release | 2 trading days after the release |
| **BMO** (Before Market Open) | Today = [Release Date] | The SAME trading day as the release | 1 trading day after the release |

**Rule**:
- If release is **AMC**, today is Day 1 only if today is the *next* trading day after the release.
- If release is **BMO**, today is Day 1 only if today is the *same* trading day as the release.
- If Day ≥ 2, **do not label as "Day 1 EP"**. Adjust entry price lower, reduce position size, or skip entirely.

---

## PART 2: DAY 2+ EP SETUP PATTERNS (Valuable & Practical)

Day 2 setups are often **better risk/reward trades** than Day 1 because volatility subsides and institutional direction becomes clearer.

### Pattern A: The "VWAP Touch" Entry (Day 2-3)

| Condition | Action |
|-----------|--------|
| Day 1 gap >8% | Wait for Day 2 |
| Day 2 price pulls back to Day 1 VWAP | **BUY** at VWAP |
| Volume on Day 2 <60% of Day 1 | Confirms accumulation (not distribution) |
| Stop Loss | Below Day 1 low |
| Target | 5-10% above Day 2 entry |

### Pattern B: The "5-Day MA Touch" Entry (Day 2-3)

| Condition | Action |
|-----------|--------|
| Day 1 gap >10% | Wait for Day 2-3 |
| Price touches rising 5-day MA | **BUY** at 5-day MA |
| 5-day MA is sloping up | Confirms momentum intact |
| Stop Loss | Below Day 1 low |

### Pattern C: The "Volume Dry-Up" Entry (Day 2-3)

| Condition | Action |
|-----------|--------|
| Day 1 gap >10% | Wait for Day 2 |
| Day 2 volume <40% of Day 1 | Institutional holders are not selling |
| Day 2 range <5% of Day 1 high | Tight consolidation forming |
| Entry | At Day 2 close or Day 3 open |
| Stop Loss | Below Day 2 low |

### Pattern D: The "Red Day" Pre-Earnings Setup (Day 0)

| Condition | Action |
|-----------|--------|
| Stock closes **red (-2% to -5%)** on earnings day | Buy at session low (last 30 min) |
| Stock has beaten EPS in 3+ of last 4 quarters | Increase conviction |
| Stock has AI/narrative catalyst | Increase conviction |
| Stock is up >5% on earnings day | **Wait** — good news already priced in |

**The "Red Day Before Earnings" Rule**: If a stock with a strong beat history closes lower on earnings day, institutions are selling to retail — creating a favorable entry.

### Pattern E: IPO / Lockup Expiry Setup

**Definition**: Newly public companies (<6 months since IPO) with:
- First earnings report (or first post-IPO catalyst)
- Lockup expiration creating volume surge
- Price near IPO price or all-time low

| Condition | Action |
|-----------|--------|
| IPO within last 6 months | Flag for special handling |
| First earnings report (beat >10%) | **Catalyst Quality = ★★★★** (despite no historical beat rate) |
| Lockup expiry with volume >5x ADV | **Volume confirmation = STRONG** |
| Price near 52-week low (<10% above low) | **Risk/Reward = FAVORABLE** |
| Entry | Buy on lockup day close (if holds above open) OR next day pullback |
| Stop Loss | Below lockup day low |
| Position Size | 0.5-1% of portfolio (higher volatility due to IPO) |

### Day 2+ Setup Quality Score Adjustment

| Condition | Multiplier Adjustment |
|-----------|----------------------|
| Day 2 price > Day 1 VWAP | **+0.2x** (institutional support) |
| Day 2 volume <50% of Day 1 | **+0.2x** (drying up = accumulation) |
| Day 2 pullback touches VWAP | **+0.1x** (good entry point) |
| Day 2 price < Day 1 low | **-0.5x** (breakdown — AVOID) |
| Day 2 volume >80% of Day 1 | **-0.3x** (distribution — AVOID) |
| Day 2 closes above Day 1 high | **+0.3x** (breakout confirmation) |

**Formula**: `Day 2 Multiplier = Base Multiplier × (1 + Adjustments)`

---

## PART 3: STOCKBEE SCORING SYSTEM (Setup Quality)

| Score | Category | Multiplier (Setup Quality) | Typical Setup Type |
|-------|----------|---------------------------|-------------------|
| ≥ 8.5 | **PERFECT** | 1.5x | EP Day 1 + VWAP touch + volume dry-up |
| ≥ 7.5 | **STRONG BUY** | 1.3x | EP Day 1/2 with institutional accumulation |
| ≥ 6.5 | **BUY** | 1.0x | Standard EP or momentum burst |
| 5.0-6.5 | **WATCH** | 0.5x | Monitor only; low conviction |
| < 5.0 | **PASS** | 0x | No trade — insufficient setup quality |

### Score Calculation Guide

| Factor | Weight | Points |
|--------|--------|--------|
| **Catalyst Quality** (earnings beat, product launch) | 30% | 1-5 |
| **Institutional Flow** (VWAP, dark pools, delta) | 25% | 1-5 |
| **Historical Beat Rate** (if earnings-driven) | 20% | 1-5 |
| **Technical Setup** (tight range, volume surge) | 15% | 1-5 |
| **Macro/Geopolitical Tailwind** | 10% | 1-5 |

**Max Score**: 10.0 (weighted sum of 5 categories)

---

## PART 4: SHARE COUNT CALCULATION (Unified Formula)

**Formula** (integrated with `07_portfolio-construction.md`):

Shares to Buy = (Portfolio Equity × Risk Tolerance × Multiplier) / (Entry Price − Stop Loss)

### Component Definitions

| Component | Source | Value |
|-----------|--------|-------|
| **Portfolio Equity** | **MUST** parse the provided `Portfolio_Positions_*.csv` file. Calculate total equity as (SUM of all positions' "Current value" + "SPAXX" cash). | **[CALCULATE FROM CSV]** |
| **Risk Tolerance** | Trade type | 0.4% – 0.6% for momentum trades |
| **Multiplier** | Setup Quality × Regime × Day Adjustment | 0.5x – 1.5x |
| **Entry Price** | VWAP, 5-day MA, or session low | From analysis |
| **Stop Loss** | EP-day low or 5-day MA | From analysis |

If the CSV is unavailable, output: `"DATA UNAVAILABLE — Portfolio CSV not found."`

### Multiplier Calculation (Consolidated)

| Component | Adjustment Range |
|-----------|-----------------|
| **Setup Quality** (from scoring) | 0.5x – 1.5x |
| **Macro Regime** (from `01_macro-regime.md`) | 0.7x – 1.2x |
| **Geopolitical Overlay** | 0.5x – 1.25x |
| **Day 2+ Adjustments** | -0.5x to +0.3x |

**Final Multiplier** = `Setup_Quality × Macro_Regime × Geopolitical × Day_Adjustment`

---

## PART 5: STOCKBEE RISK RULES (Absolute — No Exceptions)

1. **"Never buy after 3+ consecutive up days"** — Bag holder protection. If a stock has run 3 days in a row, wait for a pullback or skip.

2. **"First down day after 3+ up days = EXIT"** — Strict sell discipline. If a position has 3 up days and then a down day, sell at market open.

3. **"Close below 5-day MA = EXIT"** — Momentum failure signal. If price closes below the rising 5-day moving average, sell immediately.

4. **"Close below EP-day low = EXIT"** — For Episodic Pivot trades, the day-of-gap low is the "line in the sand." If breached, exit.

5. **"Take 50% profits on gap >20%"** — If a stock gaps up >20% on Day 1, take half profits immediately. Let the rest ride with a trailing stop.

6. **"Position Size Cap"** — No single tactical momentum trade > **5% of portfolio value** (absolute maximum). For most trades, target 1-3%.

---

## PART 6: EPISODIC PIVOT (Earnings/Catalyst) RULES — ALL DAYS

### Pre-Earnings (Day 0)

| Event | Day | Action | Position Sizing |
|-------|-----|--------|-----------------|
| **Red Day** (stock down -2% to -5%) | Day 0 | Buy at session low (last 30 min) | 50-70% of target |
| **Green Day** (stock up >2%) | Day 0 | Wait for post-earnings confirmation | 0% pre-earnings |
| **Flat / Sideways** | Day 0 | Monitor VWAP; buy if price > VWAP | 30% of target |

### Day 1 (First Trading Day Post-Earnings)

| Event | Action | Position Sizing |
|-------|--------|-----------------|
| **Gap >20%** | Take 50% profits immediately | Trim to 50% |
| **Gap 10-20%** | Hold; do not add | Hold full position |
| **Gap <10% + strong beat** | Add remaining position | Add to target |
| **Gap down (miss)** | **Sell immediately** at market | Exit 100% |

### Day 2 (Second Trading Day Post-Earnings)

| Pattern | Action | Position Sizing |
|---------|--------|-----------------|
| **VWAP Touch** | Buy at VWAP | 75-80% of Day 1 size |
| **5-day MA Touch** | Buy at 5-day MA | 75-80% of Day 1 size |
| **Volume Dry-Up** | Buy at Day 2 close | 75-80% of Day 1 size |
| **Price < Day 1 Low** | **AVOID / EXIT** | 0% |

### Day 3+ (Third Trading Day or Later)

| Pattern | Action | Position Sizing |
|---------|--------|-----------------|
| **10-day MA Touch** | Buy at 10-day MA | 50% of Day 1 size |
| **Secondary Breakout** (volume surge) | Buy on breakout | 50% of Day 1 size |
| **No setup** | Skip | 0% |

---

## PART 7: MOMENTUM BURST SETUPS (Non-Earnings)

### Pattern A: 4% Breakout (Daily)

**Definition**: Stock breaks out of a tight consolidation range with a 4%+ move on volume >1.5x ADV.

| Condition | Entry | Stop | Target |
|-----------|-------|------|--------|
| Price up ≥4% from prior close | Buy at breakout or next day pullback | Below breakout day low | 5-10% above entry |
| Volume >1.5x ADV | — | — | — |
| Tight prior range (<10% over 5 days) | — | — | — |

### Pattern B: Dollar Breakout

**Definition**: Stock breaks above a key round-number level ($50, $100, $200) with volume.

| Condition | Entry | Stop | Target |
|-----------|-------|------|--------|
| Price breaks above round number | Buy at breakout | Below round number | Next round number |
| Volume >2x ADV | — | — | — |

### Pattern C: Range Expansion

**Definition**: Stock breaks out of a multi-day range with expanding volatility.

| Condition | Entry | Stop | Target |
|-----------|-------|------|--------|
| 5-day range narrows | Wait for break | Below range low | 1.5x range width |
| Breakout with volume >1.5x ADV | Buy on break | — | — |

### Pattern D: Opening Gap Setup (Pre-Market)

| Condition | Action | Stop |
|-----------|--------|------|
| **Gap up >5% with catalyst** | Wait for pullback to VWAP | Below gap low |
| **Gap up >10% with catalyst** | **Do not chase** — wait for Day 2 | — |
| **Gap down >5% with no news** | **Avoid** — falling knife | — |
| **Gap down >5% with positive catalyst** | **Buy at VWAP** | Below gap low |

### Pattern E: V-Shaped Reversal (Pre-market Reversal)

**Definition**: Stock opens pre-market with a decline (-2% to -5%), then reverses sharply to trade green (+3% to +8%) within the same pre-market session.

| Condition | Threshold | Confirmation |
|-----------|-----------|--------------|
| Pre-market low to current gain | >5% reversal | Price now > pre-market VWAP |
| Current price vs. previous close | >+2% | Confirmed green |
| Volume during reversal | >50% of prior day's ADV | Institutional participation |
| Catalyst | News-driven (FCC, earnings, analyst) | Verifiable catalyst |

**Action**:

| Scenario | Action | Position Sizing |
|----------|--------|-----------------|
| Reversal confirmed + volume > ADV | Add to watchlist for opening | 50% of target |
| Price holds above VWAP at open | Execute limit order at VWAP | Add remaining 50% |
| Price fades back below VWAP | Cancel — false reversal | 0% |

---

## PART 7.5: VOLATILITY CONTRACTION PATTERN (VCP) — Mark Minervini Setup

VCP is Mark Minervini's signature setup, complementing the Stockbee momentum framework. The core logic: **A stock in an uptrend experiences a series of pullbacks with decreasing magnitude (e.g., 18% → 12% → 6%), volume dries up during each contraction, and finally breaks out on above-average volume.**

### VCP vs. Stockbee Momentum Burst — Complementary, Not Overlapping

| Dimension | Stockbee Momentum Burst | Minervini VCP |
|-----------|------------------------|---------------|
| **Time Horizon** | 3-5 day momentum burst | Weeks to months (base-building) |
| **Core Signal** | Range expansion day | Sequential volatility contraction |
| **Entry** | Day 1 of breakout or next day | Breakout above contraction base |
| **Volume Pattern** | Surge on breakout day | Dry-up during contraction, surge on breakout |
| **Catalyst Required** | Earnings/news event | None — technical only |
| **Best Market Environment** | Any with momentum | Stage 2 uptrend with market tailwind |

### VCP Identification Criteria (Minervini's 8-Point Trend Template)

| Condition | Threshold | Verification |
|-----------|-----------|--------------|
| 1. Price > 50-day SMA | Yes | Check chart |
| 2. Price > 150-day SMA | Yes | Check chart |
| 3. Price > 200-day SMA | Yes | Check chart |
| 4. 50-day SMA > 150-day SMA | Yes | Check chart |
| 5. 150-day SMA > 200-day SMA | Yes | Check chart |
| 6. Price within 25% of 52-week high | <25% | Calculate |
| 7. Relative Strength Rating | >70 | IBD / MarketBeat |
| 8. Price is in Stage 2 uptrend (not Stage 1/3/4) | Yes | Visual chart confirmation |

**All 8 conditions must be met** before considering a VCP setup.

### VCP Structural Characteristics

| Characteristic | Description | Visual Signal |
|----------------|-------------|---------------|
| **Pullback Magnitude** | 18% → 12% → 8% → 5% (decreasing) | Each leg is shallower than the last |
| **Volume Pattern** | Declining on each pullback | "Drying up" = sellers exhausted |
| **Base Length** | Typically 5-15 weeks | Consolidation period |
| **Breakout Volume** | 40-50%+ above average | Institutional accumulation |
| **Tightness** | Last contraction is the tightest | Quiet before storm |

### VCP Entry & Exit Rules

| Event | Day | Action | Position Sizing |
|-------|-----|--------|-----------------|
| **Breakout confirmed** (price > pivot + volume > 1.4x ADV) | Day 0 | **BUY** at market or limit near pivot | 1-2% of portfolio |
| **Breakout + 3+ consecutive up days** | Day 3+ | **DO NOT CHASE** — wait for pullback | 0% |
| **Pullback to pivot** (after initial breakout) | Day 5-10 | **ADD** on support confirmation | Add 50% of initial |
| **Close below pivot** | Any day | **EXIT** — false breakout | Sell immediately |
| **Close below 5-day MA** (if moved above) | Any day | **EXIT** — momentum failure | Sell immediately |

### VCP Position Sizing

VCP trades use **lower position sizing** than EP trades because they lack a specific catalyst:

| Component | Value |
|-----------|-------|
| **Risk Tolerance** | **0.3% – 0.5%** of portfolio |
| **Stop Loss** | Below pivot (breakout level) or below last contraction low |
| **Position Cap** | 1-2% of portfolio (not 5%) |

### VCP Setup Quality Scoring

| Factor | Weight | Points |
|--------|--------|--------|
| **Trend Template** (8/8 passed) | 30% | 1-5 |
| **Contraction Quality** (decreasing magnitude, tightness) | 25% | 1-5 |
| **Volume Pattern** (dry-up + breakout surge) | 25% | 1-5 |
| **Relative Strength** (RS Rating >70) | 20% | 1-5 |

**VCP Score** = Weighted sum (max 10.0)

| VCP Score | Category | Setup Quality Multiplier |
|-----------|----------|-------------------------|
| ≥ 8.5 | **PERFECT VCP** | 1.3x |
| ≥ 7.5 | **STRONG VCP** | 1.1x |
| ≥ 6.5 | **GOOD VCP** | 0.9x |
| < 6.5 | **WATCH** | 0.5x |

### VCP vs. EP — Decision Framework

| Factor | EP (Earnings/Catalyst) | VCP (Technical Breakout) |
|--------|------------------------|--------------------------|
| **Catalyst** | Specific event-driven | None — technical only |
| **Volatility** | Very high (gap 10%+) | Moderate (breakout 3-5%) |
| **Position Size** | 1-3% of portfolio | 1-2% of portfolio |
| **Risk Tolerance** | 0.4-0.6% | 0.3-0.5% |
| **Hold Duration** | 3-10 days | 2-6 weeks |
| **Best For** | Short-term momentum | Intermediate trend following |

**Rule of Thumb**: If both an EP and a VCP setup appear on the same day, **prioritize the EP setup** (higher catalyst quality, faster expected move). Allocate 60-70% of tactical capital to EP, 30-40% to VCP.

### VCP Screening Workflow

1. Run Trend Template (8 conditions)
   → If <8 passed → SKIP
   → If 8 passed → PROCEED

2. Identify contraction base on chart
   → Look for 3-5 pullback legs with decreasing magnitude
   → Volume should be drying up on each leg

3. Confirm last leg is tightest (<5% range)
   → If not tight enough → SKIP (wait longer)

4. Set pivot (breakout level) = highest point of the base

5. Wait for breakout on volume >1.4x ADV
   → If volume is weak (<1.2x ADV) → SKIP (false breakout risk)

6. Enter on breakout confirmation (or pullback to pivot)

7. Set stop below pivot (or below last contraction low)

---

## PART 8: INSTITUTIONAL CONFIRMATION SIGNALS (Mandatory Check)

Before executing any momentum trade, confirm at least **2 of these 4** signals:

| Signal | Source | Confirmation |
|--------|--------|--------------|
| **Price > VWAP** | Broker terminal | Institutional accumulation |
| **Volume > ADV** | Yahoo Finance | Institutional interest |
| **Positive Delta** (taker buys > sells) | Dark pool data | Smart money buying |
| **Relative Strength** (stock > sector ETF) | TradingView | Sector leadership |

**If <2 signals are present**: **REDUCE position size by 50% or skip entirely.**

---

## PART 9: OUTPUT TEMPLATE (Unified)

When asked to run `stockbee-momentum.md`, I will produce:

## Stockbee Momentum Scan — [DATE]

### Macro Context
- Regime: [Risk-On/Neutral/Risk-Off] — Source: [01_macro-regime.md]
- Regime Multiplier: [X]x
- Geopolitical Level: [1-5] — Source: [01_macro-regime.md]
- VIX: [X] — Source: [CBOE/Yahoo Finance] — Timestamp: [ET]

---

### 🔥 Episodic Pivot (Earnings-Driven) Setups

| Ticker | Day | Catalyst (Source + Timestamp) | Gap % (Source) | Entry Pattern | Entry (Source) | Stop | Shares | Score |
|--------|-----|----------|-------|---------------|-------|------|--------|-------|
| [Ticker] | [Day 1/2/3] | [Catalyst — source] | [X% — source] | [VWAP/5MA/Dry] | $[X] — [source] | $[Y] | [N] | [X.X] |

---

### 📈 Momentum Burst Setups

| Ticker | Setup Type | Breakout % | Volume vs ADV | Entry (Source) | Stop | Shares | Score |
|--------|------------|------------|---------------|----------------|------|--------|-------|
| [Ticker] | [4%/Dollar/Range] | [X%] | [X]x | $[X] — [source] | $[Y] | [N] | [X.X] |

---

### 📉 VCP Setups (Volatility Contraction Pattern)

| Ticker | Trend Template Passed | Contraction Quality | Volume Pattern | RS Rating | Pivot | Entry (Source) | Stop | Shares | Score |
|--------|----------------------|---------------------|----------------|-----------|-------|----------------|------|--------|-------|
| [Ticker] | [X/8] | [Excellent/Good/Poor] | [Dry-up + surge] | [X] | $[X] | $[X] — [source] | $[Y] | [N] | [X.X] |

---

### ⚠️ Day 2+ Watchlist (Delayed EP)

| Ticker | Day | Current Status | Entry Pattern | Entry (Source) | Stop | Shares |
|--------|-----|----------------|---------------|----------------|------|--------|
| [Ticker] | [Day 2] | [Holding/Selling] | [VWAP/5MA] | $[X] — [source] | $[Y] | [N] |

---

### 🚫 Skip / Pass List

| Ticker | Reason |
|--------|--------|
| [Ticker] | [e.g., Gap >20%, no catalyst, Day 4+, etc.] |

---

### Action Plan (Ranked by Priority)

| Rank | Ticker | Setup | Entry (Source) | Stop | Shares | Risk ($) |
|------|--------|-------|----------------|------|--------|----------|
| 1 | [Ticker] | [Type] | $[X] — [source] | $[Y] | [N] | $[Z] |
| 2 | [Ticker] | [Type] | $[X] — [source] | $[Y] | [N] | $[Z] |

---

### Risk Summary
- Total Tactical Risk: $[X] ([Y]% of portfolio) — Calculated from CSV
- Max Position Size Check: [Pass/Fail]
- Sector Cap Check: [Pass/Fail]

**Data Sources**: All prices, gaps, and catalysts must include a source (e.g., Yahoo Finance, Benzinga) and timestamp (ET). If a source is missing, the output is invalid.

---

## PART 10: SUMMARY — ALL SETUPS AT A GLANCE

| Setup Type | Day | Entry Pattern | Position Size | Best For |
|------------|-----|---------------|---------------|----------|
| **EP — Day 1** | Day 1 | Pullback to 5% above low | 1-3% | Highest conviction |
| **EP — Day 2 VWAP Touch** | Day 2 | Buy at VWAP | 1-2% | Best risk/reward |
| **EP — Day 2 5-day MA Touch** | Day 2 | Buy at 5-day MA | 1-2% | Momentum continuation |
| **EP — Day 2 Volume Dry-Up** | Day 2 | Buy at close | 1-2% | Institutional confirmation |
| **EP — Day 3+** | Day 3+ | 10-day MA or secondary breakout | 0.5-1% | Lower conviction |
| **Pre-Earnings Red Day** | Day 0 | Buy at session low | 1-2% | Asymmetric setup |
| **Momentum Burst — 4%** | — | Buy on breakout | 1-2% | Daily momentum |
| **Momentum Burst — Dollar** | — | Buy at round number | 1-2% | Psychological level |
| **Momentum Burst — Range Expansion** | — | Buy on break | 1-2% | Volatility expansion |
| **Momentum Burst — Opening Gap** | — | Buy at VWAP (pullback) | 0.5-1% | Intraday momentum |
| **VCP Breakout** | — | Buy at pivot + volume confirmation | 1-2% | Intermediate trend |
| **VCP Pullback** | Post-breakout | Buy at pivot support | 0.5-1% | Add to VCP position |

---

## PART 11: FINAL QUALITY CHECK (Before Any Trade)

| Check | Pass/Fail |
|-------|-----------|
| Verified earnings release date (if EP)? | ✅ / ❌ |
| Confirmed Day classification (if EP)? | ✅ / ❌ |
| Trend Template passed (if VCP)? | ✅ / ❌ |
| At least 2 institutional signals? | ✅ / ❌ |
| Entry price below VWAP (for buys)? | ✅ / ❌ |
| Stop loss defined? | ✅ / ❌ |
| Position size <5% of portfolio? | ✅ / ❌ |
| Thesis documented in `08_thesis-monitor.md`? | ✅ / ❌ |
| **All data points include source + timestamp?** | ✅ / ❌ |

**If any check fails → DO NOT EXECUTE THE TRADE.**

---

## APPENDIX: Historical Illustrations (DO NOT USE AS CURRENT DATA)

The examples below are from **past trading sessions** and are included solely to illustrate the pattern *logic*. They are **NOT** current recommendations. The AI must fetch live data for current setups.

| Pattern | Historical Ticker | Historical Date | Historical Price | Pattern Illustrated |
|---------|-------------------|-----------------|------------------|---------------------|
| VWAP Touch (Day 2) | INSM | Aug 7, 2026 | ~$195 | Pullback to VWAP after a 33.9% gap |
| V-Shaped Reversal | GLW | Aug 7, 2026 | $153.13 → $164.06 | FCC ban + upgrade catalyst |
| Lockup Expiry Setup | SPCX | Aug 6, 2026 | $114.92 | First earnings + lockup expiry |

**Rule**: These are **NOT** to be used in any current scan output. They are strictly educational. The AI must fetch live data from the sources listed in the Live Data Fetching Protocol (Step 0).
