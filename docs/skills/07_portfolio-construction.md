# Portfolio Construction — Position Sizing & Diversification

**Purpose**: Turn research outputs into actual portfolio decisions with explicit, math-based share allocation rules.

---

## ⚠️ PERMANENT RULES (Do Not Override)

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always state "today" vs. "yesterday" explicitly.
3. **Data Verification**: Every data point must include source + timestamp. If unverified → state "DATA UNAVAILABLE."
4. **No Inference**: Never guess price movements. Only use verified data.

---
## 0. Conviction Tiering System (NEW — Precedes All Position Sizing)

**Purpose**: Classify every position by conviction level before calculating position size. A Tier 1 position (highest conviction) can be 2-3x larger than a Tier 3 position, even with identical setup quality.

### Tier Definitions

| Tier | Definition | Single Position Cap | Portfolio Count Limit | Risk Tolerance Base | Typical Holdings |
|------|------------|---------------------|----------------------|---------------------|------------------|
| **Tier 1 (Highest Conviction)** | Deep research complete; thesis passes all Four Masters; management trusted; 10-year visibility | **8-10%** | 3-5 | **1.2x** | MU, PLTR, COST |
| **Tier 2 (Medium Conviction)** | Solid thesis but less certainty; good risk/reward; moderate management due diligence | **3-5%** | 5-10 | **0.8x** | AXP, WDC, SNDK |
| **Tier 3 (Exploratory/Tactical)** | Early-stage idea; catalyst-driven; high volatility; not yet fully researched | **0.5-2%** | Unlimited | **0.5x** | SOXL, DRAM, LITE |

### Tier Assignment Rules

| Rule | Description |
|------|-------------|
| **New Positions** | Default to Tier 3 until upgraded via research |
| **Upgrade Path** | Tier 3 → Tier 2: Requires Gate 1-6 PASS + earnings review |
| **Upgrade Path** | Tier 2 → Tier 1: Requires Four-Master analysis + 2 years of management track record |
| **Downgrade Path** | Any tier: Automatic downgrade if thesis drift detected (`08_thesis-monitor.md`) |
| **Quarterly Review** | All tiers reviewed during monthly/quarterly reviews |

### Tier Concentration Limits

| Rule | Limit | Action if Breached |
|------|-------|-------------------|
| **Tier 1 Aggregate** | ≤ 30% of portfolio | Reduce the lowest-conviction Tier 1 holding |
| **Tier 1 + Tier 2 Aggregate** | ≤ 60% of portfolio | Downgrade excess to Tier 3 |
| **Any Single Position** | ≤ 10% of portfolio | Trim to 10% immediately |

### Implementation: Position Sizing Formula Update

**New Position Sizing Formula** (incorporating Tier):
Shares = (Portfolio Equity × Risk Tolerance_Base × Tier_Multiplier × Setup_Quality_Multiplier × Macro_Multiplier × Geopolitical_Multiplier) / (Entry Price − Stop Loss)

**Example**:
- - **Portfolio Equity**: [CALCULATE FROM CSV — see Mandatory CSV Parsing Protocol above]
- Risk Tolerance_Base: 0.5% (Standard Core)
- Tier_Multiplier: 1.2x (Tier 1)
- Setup_Quality_Multiplier: 1.0x
- Macro_Multiplier: 1.0x
- Geopolitical_Multiplier: 0.85x
- Entry: $877, Stop: $800
- Risk per Share: $77
- Dollar Risk: $337,000 × 0.005 × 1.2 × 1.0 × 1.0 × 0.85 = $1,719
- Shares: $1,719 / $77 = 22 shares

### Tier Review Cadence

| Frequency | Action |
|-----------|--------|
| **Daily** | Check if any position has breached tier limits |
| **Monthly** | Re-assess tier assignments based on new information |
| **Quarterly** | Full tier review; upgrade/downgrade as warranted |
| **Event-Driven** | Review tier immediately after earnings, major news, or thesis drift |

## ⚠️ MANDATORY CSV PARSING PROTOCOL

Before calculating ANY position size, you MUST:

1. **Parse the provided `Portfolio_Positions_*.csv` file**.
2. **Calculate total portfolio equity** as: `SUM of all positions' "Current value" + "SPAXX" cash`.
3. **Use this value** as the `Portfolio Equity` variable in all calculations.

**CRITICAL RULES**:
- **DO NOT** use hard-coded values (e.g., $337,000) — these are illustrative only.
- **DO NOT** use the portfolio value from previous sessions.
- If the CSV is unavailable, output: `"DATA UNAVAILABLE — Portfolio CSV not found."` and stop.
- All calculations must be based on the CURRENT CSV data.

---

## 1. Position Sizing Framework (The "Share Count" Formula)

### The Core Formula
Position Shares = (Portfolio Equity × Risk Tolerance × Multiplier) / (Entry Price − Stop Loss Price)

### Variable Definitions

| Variable | Source | Description |
|----------|--------|-------------|
| **Portfolio Equity** | Brokerage Statement | Total current value of the portfolio (e.g., $337,000 for your IRA). |
| **Risk Tolerance** | Table Below | Percentage of total portfolio you are willing to lose on this single trade. |
| **Multiplier** | Composite Score | Adjusts risk up or down based on conviction, macro, and geopolitics. |
| **Entry Price** | Analysis | The limit price you set for the trade. |
| **Stop Loss Price** | Analysis | The price at which you will cut the trade (max loss). |

### Risk Tolerance Table (By Trade Type)

| Trade Type | Risk Tolerance (% of Portfolio) | Rationale |
|------------|--------------------------------|-----------|
| **Highest Conviction Core** (e.g., PLTR, NVDA) | **1.0% – 1.5%** | Long-term holds; can withstand volatility. |
| **Standard Core** (e.g., COST, AXP) | **0.5% – 0.75%** | Stable, lower beta holdings. |
| **Tactical / Earnings Swing** (e.g., NET, TWLO) | **0.5% – 0.8%** | Event-driven; high volatility but defined catalyst. |
| **Stockbee Momentum Burst** | **0.4% – 0.6%** | Short-term momentum; strict exit rules. |
| **Speculative (Options)** | **<0.3%** | High leverage; limited capital at risk. |

---

## 2. The Composite Multiplier (Scoring System)

The `Multiplier` is calculated based on three factors:

| Factor | Weight | Calculation |
|--------|--------|-------------|
| **Macro Regime** | 0.7x – 1.2x | From `01_macro-regime.md`. Standard = 1.0x. Risk-Off = 0.7x. Risk-On = 1.2x. |
| **Geopolitical Overlay** | 0.5x – 1.25x | From `01_macro-regime.md`. Level 2 (Caution) = 0.85x. Level 5 (Resolution) = 1.25x. |
| **Setup Quality Score** | 0.5x – 1.5x | From `stockbee-momentum.md` or `11_earnings-preview.md`. |

**Multiplier Formula**:
Multiplier = Macro_Regime × Geopolitical_Overlay × Setup_Quality

**Example (NET, August 6 Pre-Earnings)** :
- Macro Regime: 1.0x (Neutral)
- Geopolitical: 0.85x (Hormuz caution)
- Setup Quality: 1.3x (Serial beater, red-day buy)
- **Total Multiplier**: 1.0 × 0.85 × 1.3 = **1.105x**

**Interpretation**: This slightly increases position size because the quality of the setup (serial beater + red day) offsets the geopolitical caution.

---

## 3. Share Count Calculation Examples

### Example: Generic Position Calculation (Illustrative Only)

> **NOTE**: This example is for illustration only. Actual calculations must use current CSV data.

- **Portfolio Equity**: [CALCULATE FROM CSV]
- **Risk Tolerance**: [0.5% – 1.5% per Trade Type table]
- **Multiplier**: [Macro_Regime × Geopolitical_Overlay × Setup_Quality]
- **Entry Price**: [From technical analysis]
- **Stop Loss**: [From technical analysis]
- **Risk per Share**: Entry − Stop
- **Dollar Risk**: Portfolio_Equity × Risk_Tolerance × Multiplier
- **Shares to Buy**: Dollar_Risk / Risk_per_Share

### Example B: Tactical (Pre-Earnings Setup)

- - **Portfolio Equity**: [CALCULATE FROM CSV — see Mandatory CSV Parsing Protocol above]
- **Risk Tolerance**: [0.6% (Tactical) per Trade Type table]
- **Multiplier**: [Macro_Regime × Geopolitical_Overlay × Setup_Quality]
- **Entry Price**: [From technical analysis: session low] 
- **Stop Loss**: [From technical analysis, below pre-earnings support]
- **Risk per Share**: Entry − Stop
- **Dollar Risk**: Portfolio_Equity × Risk_Tolerance × Multiplier
- **Shares to Buy**: Dollar_Risk / Risk_per_Share

---

## 4. Diversification Rules (Hard Caps)

**Sector Cap**: No single sector > 40% of portfolio.
**Position Cap (Core)**: No single position > 15% (20% absolute max).
**Position Cap (Tactical)**: No single tactical trade > 5% of portfolio.
**Correlation Check**: Ensure top 5 positions have <0.7 correlation.

**Rebalancing Triggers**:

| Trigger | Action |
|---------|--------|
| Position exceeds +50% of target | Trim to target |
| Position falls below -30% of target | Evaluate: add, hold, or cut |
| Thesis changes | Full re-review |
| Better opportunity emerges | Compare expected returns, rotate |

## 4.5 Risk Budgeting Framework (NEW)

**Core Principle**: Equalize risk contribution, not dollar exposure.

### Risk Contribution Formula
Risk Contribution = Position Weight × Beta × Expected Volatility (30-day)


### Risk Budget Allocation

| Tier | Risk Budget Allocation | Explanation |
|------|----------------------|-------------|
| Tier 1 | 45% of total risk | Highest conviction deserves largest risk allocation |
| Tier 2 | 35% of total risk | Moderate conviction |
| Tier 3 | 20% of total risk | Exploratory positions with limited risk |

### Risk Contribution Monitoring

| Check | Trigger | Action |
|-------|---------|--------|
| **Single position risk contribution** | > 15% of total risk budget | Review position — likely too large |
| **Single position risk contribution** | > 20% of total risk budget | **Reduce immediately** |
| **Sector risk contribution** | > 40% of total risk budget | Reduce sector exposure proportionally |
| **Tier 1 aggregate risk contribution** | > 55% of total risk budget | Review Tier 1 assignments |

### Example Calculation

| Position | Weight | Beta | Volatility | Risk Contribution | % of Budget |
|----------|--------|------|------------|-------------------|-------------|
| MU (Tier 1) | 6.2% | 1.5 | 45% | 4.19% | 12.3% |
| COST (Tier 1) | 5.7% | 0.7 | 20% | 0.80% | 2.4% |
| SOXL (Tier 3) | 5.4% | 3.0 | 65% | 10.53% | 31.0% |

**Interpretation**:
- SOXL, despite being Tier 3 (low conviction) and only 5.4% of portfolio, consumes 31% of the risk budget
- **Action**: Reduce SOXL position or downgrade further

### Risk Budget Rebalancing Rules

| Trigger | Action |
|---------|--------|
| **Risk Budget > Tier limit** | Reduce position by 10-20% |
| **Risk Budget < Tier minimum** | Consider increasing position (if conviction supports it) |
| **Sector Risk > 40%** | Reduce all positions in that sector proportionally |

---

## 5. Sell Discipline (Non-Negotiable)

**Sell if ANY of these occur**:
1. Thesis broken (fundamental change)
2. Price exceeds intrinsic value by >30%
3. Better opportunity with 2x expected return
4. Position exceeds max cap (20%)

**Sell if TWO of these occur**:
5. Management quality deteriorates
6. Competitive position erodes
7. Valuation reaches historical peak without growth acceleration

---

## 6. Portfolio Template

| Ticker | Target % | Entry Price | Stop Loss | Shares to Buy | Dollar Risk | Action |
|--------|----------|-------------|-----------|---------------|-------------|--------|
| [A] | | | | | | |
| [B] | | | | | | |
| [C] | | | | | | |
| Cash | | | | | | |

