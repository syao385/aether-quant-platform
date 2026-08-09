# Macro Regime Assessment

**Purpose**: Determine the current macro environment before making any stock-level decision. No stock analysis happens in a vacuum.

---

## ⚠️ MANDATORY DATA FETCH PROTOCOL

Before generating ANY macro assessment, you MUST execute web searches for current data:

| Metric | Search Query | Source | Output Rule |
|--------|--------------|--------|-------------|
| **Fed Funds Rate** | `"current fed funds rate"` | Federal Reserve / CNBC | Must include source + timestamp |
| **10-Year Treasury Yield** | `"10 year treasury yield today"` | Treasury.gov / CNBC | Must include source + timestamp |
| **VIX** | `"VIX today"` | CBOE / Yahoo Finance | Must include source + timestamp |
| **Brent Crude** | `"Brent crude price today"` | Investing.com / Reuters | Must include source + timestamp |
| **WTI Crude** | `"WTI crude price today"` | Investing.com / Reuters | Must include source + timestamp |
| **Geopolitical News** | `"Strait of Hormuz news [DATE]"` | Reuters / BBC / CNBC | Summarize current status |

**CRITICAL RULES**:
- **DO NOT** use the placeholder values below. They are historical examples only.
- If any data cannot be verified, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [metric]."`
- All data points must include source + timestamp.

## Mandatory Pre-Analysis

Before any stock research, answer these 3 questions:

### 1. Where are we in the rate cycle?
- Fed Funds Rate: [current]
- 10-year Treasury yield: [current]
- Yield curve (2s10s): [inverted / normal / steepening]
- **Implication**: Growth stocks vs. value stocks bias

### 2. What's the liquidity environment?
- Fed balance sheet trajectory: [expanding / shrinking / stable]
- Bank lending standards: [tightening / easing / neutral]
- M2 money supply growth: [trending up / down]
- **Implication**: Risk-on vs. risk-off posture

### 3. What's the market regime?
- VIX level: [<15 = complacent / 15-25 = normal / >25 = fearful]
- Credit spreads (HY vs. IG): [narrowing / widening]
- Put/Call ratio: [extreme bullish / neutral / extreme bearish]
- **Implication**: Position sizing adjustment (multiplier: 0.5x to 1.5x)

### 4. Geopolitical Risk Overlay (NEW — Mandatory)

**Purpose**: Assess the impact of geopolitical events on macro regime. This is not optional during periods of elevated geopolitical tension.

| Metric | Current Reading | Regime Signal | Portfolio Implication |
|--------|-----------------|---------------|----------------------|
| **Geopolitical Risk Index (GPR)** | [Elevated / Normal / Low] | [Risk-On / Risk-Off / Neutral] | Adjust position sizing multiplier |
| **Oil Price (Brent/WTI)** | $[X]/$[Y] | [Below $75 = tailwind / $75-90 = neutral / >$90 = headwind] | Sector rotation signal |
| **Strait of Hormuz Status** | [Open / Partial / Closed] | [Normal / Elevated / Critical] | Supply shock risk premium |
| **10-yr Treasury Reaction** | [Falling / Stable / Rising with oil] | [Inflation hedge / Growth scare] | Duration positioning |

**Geopolitical Risk Scoring**:

| Score | Condition | Regime Multiplier |
|-------|-----------|-------------------|
| **1** | No active conflicts; oil < $75 | 1.0x (normal) |
| **2** | Active conflict but de-escalation path visible; oil $75-85 | **0.85x** (reduce risk) |
| **3** | Active conflict, no de-escalation; oil $85-95 | **0.65x** (defensive) |
| **4** | Major supply disruption (Hormuz closed); oil > $95 | **0.50x** (maximum defense) |
| **5** | Conflict resolution in sight; oil falling fast | **1.25x** (risk-on rebound) |

**Current Assessment**: [POPULATE FROM LIVE SEARCH per the Mandatory Data Fetch Protocol above]

**Composite Geopolitical Signal**: **CAUTIOUS (0.85x multiplier)** — de-escalation path exists but not yet confirmed. Market has priced in "deal hopes" but remains vulnerable to "deal failure."

**Sector Implications**:

| Sector | Geopolitical Impact | Positioning |
|--------|---------------------|-------------|
| **Energy/Oil** | Direct beneficiary of high oil prices | Overweight (but Trump price-control risk)[reference:30] |
| **Aerospace/Defense** | Direct beneficiary of conflict | Overweight |
| **Tech/Growth (high duration)** | **Most vulnerable** to oil-driven rate hikes[reference:31] | Underweight until oil < $75 |
| **Semiconductors** | Mixed: AI demand vs. macro sensitivity | Selective (NVDA beneficiary, storage at risk) |
| **Consumer Discretionary** | Oil price → consumer spending | Underweight |
| **Healthcare/Defensive** | Safe haven | Overweight |

**The "B. Riley Rule"**: As Art Hogan of B. Riley Wealth Management said: *"Everyone wakes up and looks at oil and the 10-year yield. If both are down, markets are good. If both are up, things are very bad."*[reference:32]

## Macro-Position Linkage (NEW — Mandatory)

**Purpose**: Automatically translate macro regime signals into portfolio positioning rules. When macro changes, position sizing and sector exposure adjust without subjective judgment.

### Regime-to-Position Mapping

| Macro Dimension | Signal | Portfolio Implication | Automatic Adjustment |
|-----------------|--------|----------------------|---------------------|
| **Rate Cycle** | Tightening | → Value over Growth | Reduce Tier 1 cap for tech growth stocks by 2% |
| | Easing | → Growth over Value | Increase Tier 1 cap for tech by 2% |
| **Liquidity** | Expanding | → Risk-On | Increase risk tolerance multiplier to 1.2x |
| | Contracting | → Risk-Off | Decrease risk tolerance multiplier to 0.7x |
| **Sentiment (VIX)** | < 15 (Complacent) | → Reduce beta exposure | Sector cap: Tech -5%, Defensive +5% |
| | 15-25 (Normal) | → Standard allocation | No adjustment |
| | > 25 (Fearful) | → Increase defense | Sector cap: Tech -10%, Defensive +10% |
| **Geopolitical** | Level 1-2 (De-escalation) | → Risk-On | Multiplier 1.0x-1.25x |
| | Level 3-4 (Elevated) | → Cautious | Multiplier 0.85x-0.65x |
| | Level 5 (Resolution) | → Aggressive | Multiplier 1.25x |

### Sector-Weight Adjustment Table

| Regime | Tech Cap | Financials Cap | Energy/Defense Cap | Defensives Cap | Cash Target |
|--------|----------|----------------|-------------------|---------------|-------------|
| **Risk-On (Growth)** | 45% | 25% | 25% | 20% | 8-12% |
| **Neutral** | 40% | 25% | 25% | 20% | 10-20% |
| **Risk-Off (Defensive)** | 30% | 20% | 30% | 30% | 15-25% |

### Trigger-Execution Linkage

When macro regime changes:

| Trigger | Action | Execution |
|---------|--------|-----------|
| Regime changes (Risk-On → Neutral) | Lower sector caps | Next open, proportionally reduce all positions in affected sectors |
| VIX crosses 25 | Widen stop-losses by 20% | Immediate — adjust all stop orders |
| Oil crosses $90 | Reduce growth cap to 30% | Next open, reduce tech positions by 10% |
| Geopolitical Level changes | Adjust multiplier | Applied to ALL new orders immediately |
| Yield curve un-inverts | Increase financials cap | Next open, allocate additional cash to financials |

### Portfolio Implication Matrix (Auto-Generated)

| Metric | Current Regime | Signal | Auto-Adjustment |
|--------|---------------|--------|-----------------|
| Equity Allocation Range | [X%-Y%] | — | — |
| Tech Cap | [X%] | — | — |
| Risk Tolerance Multiplier | [X] | — | — |
| Cash Target | [X%] | — | — |

**This matrix populates automatically based on macro inputs. No manual override unless validated by research.**

## Output Format

| Dimension | Current Reading | Regime Signal | Portfolio Implication |
|-----------|-----------------|---------------|----------------------|
| Rate Cycle | [data] | [tightening/easing/neutral] | [growth/value bias] |
| Liquidity | [data] | [expanding/contracting] | [risk posture] |
| Sentiment | [data] | [greed/neutral/fear] | [position sizing] |

**Composite Regime**: Risk-On / Neutral / Risk-Off
**Equity Allocation Range**: [X]% to [Y]%
**Sector Bias**: [which sectors to overweight/underweight]
**Rule**: All "Current Reading" values must include source + timestamp (ET). If data is stale > 4 hours, re-fetch.