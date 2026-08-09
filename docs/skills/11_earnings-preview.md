# Earnings Preview: Pre-Announcement Catalyst Analysis

**Skill Type**: TIER 2 | Deep Research (Due Diligence)

This skill analyzes a stock BEFORE its earnings announcement to assess expectations, risks, and potential trading opportunities around the event.

---

## ⚠️ MANDATORY LANGUAGE & DATA PROTOCOL

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always distinguish between "today" (current trading session) and "yesterday" (previous trading session) explicitly.
3. **Data Verification**: Every data point must include [value] + [source] + [timestamp]. If unverified → state "DATA UNAVAILABLE — SOURCE NOT FOUND."
4. **No Inference**: Never guess or infer price movements from "typical patterns." Only use verified data.
5. **Earnings Date Accuracy**: Always verify earnings release date from company IR website or SEC EDGAR. Distinguish between (a) earnings release date, (b) release time (BMO/AMC), and (c) the first trading day post-earnings.

---

## ⚠️ MANDATORY EARNINGS VERIFICATION PROTOCOL (Step 0)

Before generating ANY earnings preview, you MUST execute a web search for the company's specific earnings date and time:

| Search Item | Query Template | Source | Output Rule |
|-------------|----------------|--------|-------------|
| **Earnings Date** | `"[TICKER] earnings date"` | Nasdaq / Yahoo Finance / MarketBeat | Must include exact calendar date |
| **Release Time** | `"[TICKER] earnings time BMO AMC"` | Company IR / Yahoo Finance | Must be BMO or AMC |
| **Consensus Estimates** | `"[TICKER] earnings consensus"` | Yahoo Finance / MarketBeat | Revenue + EPS with source + timestamp |
| **Historical Beat Rate** | `"[TICKER] earnings surprise history"` | MarketBeat / TipRanks | Last 8 quarters |

**CRITICAL RULES**:
- **DO NOT** use placeholder values or historical examples from this document.
- **DO NOT** assume BMO/AMC — verify for EACH stock.
- If a search returns no results, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [TICKER] earnings date."`
- All data must include source + timestamp.

---

## 1. Data Sources

| Source | What It Provides | URL / Access |
| :--- | :--- | :--- |
| **Nasdaq.com** | Earnings preview articles, consensus estimates | nasdaq.com |
| **Zacks** | Sector‑level earnings growth projections | zacks.com |
| **TradingView** | EPS YoY%, Sales YoY% on earnings dates | tradingview.com |
| **MarketBeat / TipRanks** | Analyst estimates, surprise history | marketbeat.com |
| **Seeking Alpha** | Earnings preview articles, sentiment | seekingalpha.com |
| **SEC EDGAR** | Historical 10‑Q/K filings | sec.gov/edgar |

---

## 2. The Earnings Preview Checklist (10 Steps)

### Step 0: Oil & Geopolitical Sensitivity Scan (MANDATORY)

**Purpose**: Assess how oil prices and geopolitical events impact this specific company's earnings expectations.

| Sensitivity Factor | Assessment | Data Source |
| :--- | :--- | :--- |
| **Energy Cost as % of COGS** | [<5% / 5‑15% / >15%] | 10‑K, Management Discussion |
| **Revenue Exposure to Middle East** | [<5% / 5‑15% / >15%] | 10‑K geographic segment breakdown |
| **Supply Chain via Red Sea / Hormuz** | [None / Limited / Significant] | 10‑K supply chain risk disclosure |
| **Consumer Spending Sensitivity** | [Low / Medium / High] | Sector analysis, historical correlation |
| **Hedging Program in Place** | [Yes / No / Partial] | 10‑K derivative disclosures |

**Scoring Rule**:

| Total Sensitivity Score | Earnings Preview Adjustment |
| :--- | :--- |
| **Low** (0‑1 high‑risk factors) | No adjustment; proceed with normal EPS expectation |
| **Medium** (2 high‑risk factors) | **Reduce EPS expectation by 2‑3%** (oil price headwind) |
| **High** (3+ high‑risk factors) | **Reduce EPS expectation by 5‑8%** (significant oil/geopolitical drag) |
| **Oil Tailwind** (oil < $75 & company is consumer/tech beneficiary) | **Increase EPS expectation by 2‑3%** |

---

### Step 1: Verify Earnings Date & Time

| Item | What to Confirm | Verified? |
| :--- | :--- | :--- |
| **Earnings Date** | Exact calendar date (e.g., August 3, 2026) | |
| **Release Time** | BMO (before market open) or AMC (after market close) | |
| **Conference Call Time** | Usually 4:30‑5:00 PM ET for AMC releases | |

**Why**: BMO releases trade on the open; AMC releases trade the next day. This affects your entry/exit strategy.

---

### Step 1.5: Oil Price Scenario Sensitivity Analysis

**Purpose**: Model the impact of different oil price scenarios on this company's earnings.

**Current Oil Price**: [Brent $X, WTI $Y] (as of [date/time EST])

| Scenario | Oil Price | Probability | EPS Impact | Commentary |
| :--- | :--- | :--- | :--- | :--- |
| **Deal Reached** | $65‑70 | 40% | **+2‑5%** | Tech/consumer spending rebound; lower input costs |
| **Current (Base)** | $75‑85 | 35% | **0%** | Status quo; market has priced this in |
| **Escalation (No Deal)** | $90‑100 | 20% | **‑3‑8%** | Higher energy costs, consumer spending contraction |
| **Hormuz Closure** | $110+ | 5% | **‑10‑15%** | Severe supply shock; global recession risk |

**Application to EPS Estimates**:

| Company Sensitivity | Base EPS (Source + Timestamp) | Deal Scenario | Escalation Scenario | Hormuz Closure |
|---------------------|----------|---------------|---------------------|----------------|
| **Low Sensitivity** | [LIVE CONSENSUS] | [+2-5%] | [-3-8%] | [-10-15%] |
| **Medium Sensitivity** | [LIVE CONSENSUS] | [+3-6%] | [-5-10%] | [-15-25%] |
| **High Sensitivity** | [LIVE CONSENSUS] | [+4-8%] | [-8-15%] | [-25-40%] |

**Decision Rule**: If the current oil price is above $80 AND the company is Medium or High sensitivity, **discount the consensus EPS estimate by 2‑3%** for the upcoming earnings preview.

---

### Step 2: Consensus Estimates

| Metric | Current Consensus | Prior Quarter | YoY Change | Implied Growth |
| :--- | :--- | :--- | :--- | :--- |
| **Revenue** | $X.XXB | $X.XXB | +X% | — |
| **EPS (GAAP)** | $X.XX | $X.XX | +X% | — |
| **EPS (Non‑GAAP)** | $X.XX | $X.XX | +X% | — |

**Sources**: Yahoo Finance, MarketBeat, TipRanks, company IR pages.

**Rule**: The size of the surprise drives the market's reaction. A 2% surprise is the minimum threshold for a meaningful move.

---

### Step 3: Historical Surprise & Reaction Pattern

| Quarter | Revenue Surprise | EPS Surprise | 1‑Day Price Reaction |
| :--- | :--- | :--- | :--- |
| Q1 2026 | +X% | +X% | +/- X% |
| Q2 2025 | +X% | +X% | +/- X% |
| Q3 2025 | +X% | +X% | +/- X% |
| Q4 2025 | +X% | +X% | +/- X% |

**Key Questions**:
- Does the stock tend to be bought into earnings or distributed? (Institutional behavior)
- What is the average 1‑day move? (Volatility expectation)
- Does the stock gap up/down and then fade, or continue the trend?

---

### Step 3.5: Historical Beat Rate (Critical Context)

| Metric | Beat Rate | Implication |
| :--- | :--- | :--- |
| **EPS Beat Rate (last 2 years)** | [X]% | If >80%, **high conviction** on beat |
| **Revenue Beat Rate (last 2 years)** | [X]% | If >80%, **high conviction** on beat |
| **Guide Raise Rate** | [X]% | If >50%, expect upside surprise |

**Example (NET)** : EPS beat rate 88%, Revenue beat rate 100% → **Extremely high conviction**

**Multiplier Effect**:
- Beat Rate >80%: **+0.2x** to setup quality multiplier
- Beat Rate 60‑80%: **0x** (neutral)
- Beat Rate <60%: **‑0.2x** (reduce conviction)

---

### Step 4: Options‑Implied Move

| Metric | Calculation | Meaning |
| :--- | :--- | :--- |
| **ATM Straddle Price** | (Call Premium + Put Premium) / Stock Price | Expected % move post‑earnings |
| **IV Rank / Percentile** | Current IV vs. 52‑week range | How expensive are options? |

**Rule**: If the implied move is 10% and the stock historically moves 5%, options are overpriced (sell volatility). If implied move is 5% and history shows 10%, options are cheap (buy volatility).

---

### Step 5: Pre‑Earnings Drift Pattern

| Pattern | Description | Signal |
| :--- | :--- | :--- |
| **Run‑Up** | Stock rises 5‑10% in the 2 weeks before earnings | Market expects a beat; positive sentiment |
| **Drift‑Down** | Stock falls 5‑10% before earnings | Market expects a miss or has priced in bad news |
| **Sideways** | Stock trades in a tight range | Uncertainty; high volatility expected post‑earnings |

**Why it matters**: A stock that has already run up into earnings has less upside on a beat (sell‑the‑news risk). A stock that has drifted down has more upside on a beat (buy‑the‑rumor, sell‑the‑news pattern).

---

### Step 6: Fundamental Expectations Check

Before earnings, review these key metrics and form your own expectation:

| Metric | Current Quarter Estimate | Your Expectation | Rationale |
| :--- | :--- | :--- | :--- |
| **Revenue Growth** | +X% | +/- X% | [based on industry trends, guidance, etc.] |
| **Gross Margin** | X% | +/- X% | [based on input costs, pricing power] |
| **Operating Margin** | X% | +/- X% | [based on opex trends, leverage] |
| **FCF / OCF** | $X | +/- $X | [based on working capital changes] |
| **Guidance (Next Quarter)** | $X | +/- $X | [based on pipeline, backlog, bookings] |

**The "Homework" Rule**: You should have your own expectation before you see the actual number. This prevents emotional reaction.

---

#### Oil Price & Management Commentary Tracker

**Purpose**: Track what management has said about oil prices in prior earnings calls and what to listen for in the upcoming call.

| Quarter | Oil Price (Avg) | Management Comment on Oil | Impact on Guidance |
| :--- | :--- | :--- | :--- |
| Q1 2026 | $73‑78 | "No material impact on our business model" | Guidance maintained |
| Q2 2026 | $75‑85 | "We are monitoring the situation closely" | Guidance cautious |
| Q3 2026 (Current) | $80‑90 | **Expect commentary on:** supply chain, energy costs, consumer demand | **Watch for:** guidance cut or maintained |

**Key Questions to Answer Post‑Earnings**:

| Question | Pre‑Earnings View | Post‑Earnings Answer |
| :--- | :--- | :--- |
| Did management mention oil prices? | [Yes/No] | |
| Did they quantify the impact? | [Expected $X] | |
| Did they adjust guidance based on oil? | [Yes/No] | |
| Did they mention hedging or mitigation? | [Yes/No] | |

**The "Hormuz Question"**: If management does NOT mention oil/geopolitical risk, it is a **yellow flag**. It suggests they are either (a) not paying attention, or (b) hiding the impact. Neither is good.

---

### Step 7: Key Questions to Answer Post‑Earnings

Prepare these questions in advance. After earnings, answer them:

| Question | Your Pre‑Earnings View | Post‑Earnings Answer |
| :--- | :--- | :--- |
| Did revenue growth accelerate or decelerate? | | |
| Did margins expand or contract? | | |
| Was guidance raised, maintained, or lowered? | | |
| Did management's tone change (bullish → cautious)? | | |
| What did analysts ask in Q&A? | | |

---

### Step 8: Pre‑Earnings Position Decision

#### Scenario‑Based Decision Table

| Scenario | Recommended Action |
| :--- | :--- |
| **High conviction in a beat + stock not run up** | Consider adding position before earnings (50‑70% of desired size) |
| **High conviction in a beat + stock has run up** | Wait for post‑earnings pullback (sell‑the‑news risk) |
| **Low conviction / uncertain** | Sit out entirely; wait for post‑earnings clarity |
| **High conviction in a miss** | Consider hedging (puts) or reducing position |

---

#### Pre‑Earnings Position Rules (Enhanced)

| Condition | Action | Position Sizing |
| :--- | :--- | :--- |
| **Stock is down on earnings day** (red candle) | **Buy 50‑70% of desired size at session low** — market is pricing in pessimism, creating asymmetry | 50‑70% of target |
| **Stock has beaten EPS in 3+ of last 4 quarters** | **Increase pre‑earnings conviction** — serial beaters tend to beat again | +0.2x multiplier |
| **CEO has a compelling AI/narrative catalyst** | **Add +1 to catalyst quality score** — narrative drives multiple expansion | +0.2x multiplier |
| **Stock is up >5% on earnings day** | **Wait** — good news is already priced in | 0% pre‑earnings |
| **Stock is flat/sideways** | Monitor VWAP; buy if price > VWAP | 30% of target |

**The "Red Day Before Earnings" Rule**: If a stock with a strong beat history closes lower on earnings day, the probability of a positive post‑earnings move increases. Institutions are selling to retail, creating a favorable entry.

---

### Step 9: Share Count Calculation for Earnings Trades (Mandatory)

**Formula** (unified with `07_portfolio-construction.md`):
Shares to Buy = (Portfolio Equity × Risk Tolerance × Multiplier) / (Entry Price − Stop Loss)

**Component Definitions**:

| Component | Source |
| :--- | :--- |
| **Portfolio Equity** | Brokerage statement (e.g., $337,000) |
| **Risk Tolerance** | 0.5% – 0.8% for tactical earnings trades |
| **Multiplier** | Base 1.0x + Beat Rate adjustment + Catalyst adjustment + Macro/Geopolitical adjustment |
| **Entry Price** | Session low (red day) or VWAP (flat day) |
| **Stop Loss** | Below pre‑earnings support level (typically 3‑5% below entry) |

**Multiplier Calculation Table**:

| Factor | Adjustment |
| :--- | :--- |
| **EPS Beat Rate >80%** | +0.2x |
| **Revenue Beat Rate >80%** | +0.1x |
| **Structural Catalyst (new product/AI inflection)** | +0.2x |
| **Macro Regime (Risk‑On)** | +0.1x |
| **Macro Regime (Risk‑Off)** | -0.2x |
| **Geopolitical Overlay (Caution)** | -0.15x |
| **Geopolitical Overlay (Crisis)** | -0.3x |

**Example Calculation (NET, August 6 Pre‑Earnings)** :

| Variable | Value |
| :--- | :--- |
| Portfolio Equity | $337,000 |
| Risk Tolerance | 0.6% |
| Base Multiplier | 1.0x |
| EPS Beat Rate >80% | +0.2x |
| Structural Catalyst (AI Agentic) | +0.2x |
| Geopolitical Caution | -0.15x |
| **Total Multiplier** | **1.25x** |
| Entry Price (Session Low) | $285.00 |
| Stop Loss | $270.00 |
| Risk per Share | $15.00 |
| Dollar Risk | $337,000 × 0.006 × 1.25 = $2,527 |
| **Shares to Buy** | $2,527 / $15 = **~168 shares** |

---

### Step 10: Post‑Earnings Confirmation & Add Rules

| Scenario | Action | Position Sizing |
| :--- | :--- | :--- |
| **Earnings beat (+5%+ EPS surprise) + stock gaps up** | Add remaining 30‑50% at open (if gap is <15%) | Add to target |
| **Earnings beat + stock gaps up >15%** | Hold; do not add (risk of fade) | Wait for pullback |
| **Earnings beat + stock gaps up >20%** | **Take 50% profits immediately** | Trim |
| **Earnings miss** | **Sell entire pre‑earnings position immediately at market** | 0% |

---

## 3. Sector‑Level Earnings Preview (Macro Context)

Before analyzing individual stocks, check sector‑level trends:

| Sector | Expected Earnings Growth | Key Drivers |
| :--- | :--- | :--- |
| Energy | +128% | Oil prices, production |
| Technology | +92.8% | AI spending, cloud growth |
| Basic Materials | +53.1% | Commodity prices |
| Finance | +21.5% | Net interest margins, trading revenue |

**Rule**: A stock in a high‑growth sector has tailwinds. A stock in a low‑growth sector needs company‑specific catalysts to outperform.

---

## 4. Earnings Season Calendar (Weekly Prep)

During earnings season, build a weekly watchlist:

| Day | Companies Reporting | Your Focus Stocks |
| :--- | :--- | :--- |
| Monday | PLTR, AMD, etc. | PLTR |
| Tuesday | ... | ... |
| Wednesday | ... | ... |
| Thursday | ... | ... |
| Friday | ... | ... |

**Also monitor**: Economic releases (jobs data, CPI, Fed speeches) that can trigger sharp intraday momentum.

---

## 5. Execution Output (Unified Template)

When you ask me to run this skill, I will produce:

## Earnings Preview — [Ticker] — [Quarter/Year]

### 0. Geopolitical & Oil Sensitivity
- Sensitivity Score: [Low/Medium/High]
- EPS Adjustment: +/- X%
- Scenario Analysis: [table]

### 1. Event Details
- Date: [Date]
- Time: [BMO / AMC]
- Current Price: $XX.XX

### 2. Consensus Estimates
| Metric | Consensus | Prior Quarter | YoY Change |
|--------|-----------|---------------|------------|

### 3. Historical Surprise & Reaction
| Quarter | EPS Surprise | Revenue Surprise | 1‑Day Move |
|--------|--------------|-----------------|------------|

### 3.5. Historical Beat Rate
- EPS Beat Rate (last 2 yrs): [X]% → [High/Medium/Low] Conviction
- Revenue Beat Rate: [X]%
- Guide Raise Rate: [X]%
- **Multiplier Adjustment**: [+0.2x / 0x / -0.2x]

### 4. Options‑Implied Move
- Implied Move: +/- X%
- Historical Average Move: +/- X%
- Verdict: Options are [Cheap / Fair / Expensive]

### 5. Pre‑Earnings Drift
- 2‑Week Performance: +/- X%
- Pattern: [Run‑Up / Drift‑Down / Sideways]

### 6. My Expectation vs. Consensus
- Revenue: Consensus X, My Expectation X
- EPS: Consensus X, My Expectation X
- Guidance: Consensus X, My Expectation X

### 7. Pre‑Earnings Position Decision
- Setup Type: [Red Day / Green Day / Flat]
- Entry Price: $[X] (Session Low / VWAP)
- Stop Loss: $[Y]
- Risk Per Share: $[Z]
- Multiplier: [X]x
- Shares to Buy: [Calculated Number]
- Dollar Risk: $[Calculated Amount]
- Position % of Portfolio: [X]%

### 8. Post‑Earnings Plan
- If Beat + Gap <15%: Add [X] shares at open
- If Beat + Gap >15%: Hold; no add
- If Beat + Gap >20%: Take 50% profits immediately
- If Miss: Sell all immediately at market

### 9. Post‑Earnings Checklist (To Answer After Release)
| Question | Answer |
|----------|--------|
| Revenue beat/miss? | |
| EPS beat/miss? | |
| Guidance raised/lowered? | |
| Management tone? | |
| Did they mention oil/geopolitics? | |
| Was guidance adjusted for oil prices? | |

## 6. Final Verdict: Geopolitical Adjustment
After completing the standard earnings review, apply a geopolitical overlay to the final verdict:

Original Verdict	Geopolitical Adjustment	Revised Verdict
Beat	Oil > $80 & High Sensitivity → downgrade	In‑Line
In‑Line	Oil < $75 & Low Sensitivity → upgrade	Beat
Miss	Oil > $90 & High Sensitivity → hold	Wait (blame macro)
Beat	Oil < $75 & Low Sensitivity → upgrade	Strong Beat

**Current Application**: [POPULATE FROM LIVE EARNINGS SCAN AND GEOPOLITICAL DATA]

