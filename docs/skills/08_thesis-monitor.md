# Thesis Monitor — Automated Tracking & Drift Detection

**Purpose**: Track whether your investment thesis remains valid. Separate fact‑change from price‑change. Integrates structural stop‑loss execution when thesis is broken, and breakout/fakeout confirmation.

---

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 1. Thesis Baseline (Capture at Purchase)

### Core Thesis (3 sentences max)
1. [What you're buying]
2. [Why it's undervalued]
3. [What could go wrong]

### Key Assumptions
| Assumption | Baseline | Threshold for Review |
|------------|----------|---------------------|
| Revenue Growth (3‑yr CAGR) | | < [X]% |
| Gross Margin | | < [X]% |
| FCF Margin | | < [X]% |
| Market Share | | < [X]% |

### Red Lines (Non‑Negotiable)
1. [e.g., Loss of key customer >20% of revenue]
2. [e.g., CEO departure without succession]
3. [e.g., Debt/Equity >80%]

### Valuation Anchors
| Scenario | Price Target | Time Horizon |
|----------|--------------|--------------|
| Bull | | 3 years |
| Base | | 3 years |
| Bear | | 3 years |

---

## 2. End‑of‑Day Stop‑Loss Check (MANDATORY at 4:00 PM)

| Condition | Action |
|-----------|--------|
| **1‑day breach** (price < stop, but volume normal) | **Hold** — wait for next day confirmation |
| **2‑day breach** (price < stop for 2 consecutive days) | **Sell at next open** (soft stop executed) |
| **1‑day breach + volume >2x ADV** | **Sell at next open** (institutional distribution) |
| **1‑day breach + sector ETF down >3%** | **Sell at next open** (sector rotation) |
| **Structural Stop** (thesis broken) | **Sell immediately** — no waiting period |

---

## 3. Breakout / Fakeout Confirmation (NEW)

### 3.1 Breakout Confirmation Rules

| Condition | Interpretation | Action |
|-----------|----------------|--------|
| Price closes above breakout level on **Day 1** | **Valid breakout** if volume >1.5x ADV | Hold; set trailing stop at 5‑day MA |
| Price closes above breakout level on **Day 2** | **Confirmed breakout** | Add on pullback to breakout level |
| Price closes below breakout level on **Day 1** | **Fakeout** | Sell or reduce at next open |
| Price retests breakout level and bounces | **Valid breakout** | Add on retest |

### 3.2 Breakdown Confirmation Rules

| Condition | Interpretation | Action |
|-----------|----------------|--------|
| Price closes below support level on **Day 1** | **Warning** – check volume | If volume >1.5x ADV, sell at next open |
| Price closes below support level on **Day 2** | **Breakdown confirmed** | Sell at next open |
| Price closes back above support on **Day 2** | **Fake breakdown** | Buy the dip |

### 3.3 Fakeout Detection Rules

| Signal | Detection | Action |
|--------|-----------|--------|
| **Spike without volume** | Price breaks resistance on low volume (<ADV) | Ignore – likely fakeout |
| **Long upper wick** | Candle closes back inside the range | Fakeout confirmed – avoid |
| **No retest** | Breaks out but never retests the breakout level | Weak breakout – wait for retest |
| **Retest + hold** | Price pulls back to resistance‑turned‑support and holds | Valid breakout – buy on retest |

## 3.5 Sell Decision Classification (NEW)

**Purpose**: Distinguish between different types of sell decisions to avoid conflating "cautious trimming" with "thesis broken."

### Sell Decision Types

| Type | Definition | Price Impact | Typical Position Size After |
|------|------------|--------------|---------------------------|
| **Type R (Rebalancing)** | Mechanical sell to restore target weight | Sell 5-15% of position | Target weight × 1.05 |
| **Type C (Concentration)** | Reduce due to risk budget overrun | Sell 10-30% of position | Target weight × 1.0 |
| **Type P (Profit Taking)** | Capture gains after strong run-up | Sell 10-25% of position | Target weight × 1.0 |
| **Type L (Loss Cut)** | Limit losses on thesis uncertainty | Sell 25-100% of position | Varies |
| **Type S (Structural)** | Thesis broken — fully exit | Sell 100% of position | 0 |

### Decision Matrix

| Situation | Classification | Action |
|-----------|----------------|--------|
| Position > Target × 1.2 (weight drift) | Type R | Reduce to Target × 1.05 |
| Risk Contribution > 20% of budget | Type C | Reduce 20-30% |
| Price > Intrinsic Value × 1.3 | Type P | Reduce 15-25% |
| Price < Stop Loss, thesis unclear | Type L | Reduce 25-50% |
| Thesis broken (fact change) | Type S | **Sell 100%** |
| Better opportunity with 2x expected return | Type R/C | Rotate funds |

### Execution Priority

| Priority | Type | Required Speed |
|----------|------|----------------|
| 1 | Type S (Structural) | **Immediate** — market order |
| 2 | Type L (Loss Cut) | Next open — market order |
| 3 | Type C (Concentration) | Next open — limit order (within 2%) |
| 4 | Type R (Rebalancing) | Within 2 days — limit order |
| 5 | Type P (Profit Taking) | Within 5 days — limit order |

### Decision Log Enhancement

| Field | Previous | Enhanced |
|-------|----------|----------|
| Action | SELL | SELL (Type R) |
| Rationale | Weight drift | Rebalancing — position exceeded 1.2x target. No thesis change. |

---

## 4. Thesis Drift & Structural Down‑Turn Detection (MANDATORY)

Run this check immediately after earnings or any significant news event.

### Trigger Conditions for Structural Stop

| Signal | Rationale | Action |
|--------|-----------|--------|
| **Guidance miss >10%** | Demand destruction or cost explosion | Structural stop |
| **Insider selling >10% of holdings** | Management confidence is broken | Structural stop |
| **New regulator/risk issue** | Uncertainty is unquantifiable | Structural stop |
| **CEO departure** | Leadership vacuum | Structural stop |
| **Customer loss >10% of revenue** | Business model erosion | Structural stop |
| **Competitor wins major contract** | Moat is shrinking | Structural stop |

### End‑of‑Day Thesis Check (4:00 PM)

| Question | Yes/No | If Yes → Action |
|----------|--------|-----------------|
| Is the original thesis still intact? | | If No → Structural stop |
| Have any red lines been breached? | | If Yes → Structural stop |
| Is there a new negative catalyst? | | If Yes → Structural stop |
| Is this a normal pullback? | | If Yes → Soft stop (2‑day rule) |

---

## 5. Quarterly Review Template

| Dimension | Prior | Current | Change | Thesis Impact |
|-----------|-------|---------|--------|---------------|
| Revenue Growth | | | | |
| Gross Margin | | | | |
| FCF Margin | | | | |
| Market Share | | | | |
| Competition | | | | |
| Management | | | | |

---

## 6. Drift Detection

### Fact Change vs. Price Change

| Observed Change | Type | Action |
|-----------------|------|--------|
| Revenue growth slowed | FACT | Re‑evaluate thesis |
| Stock dropped 20% | PRICE | No action (unless fact change) |
| CEO resigned | FACT | Re‑evaluate management |
| P/E contracted | PRICE | No action |
| Competitor gained share | FACT | Re‑evaluate moat |

### Drift Classification

| Classification | Definition | Action |
|----------------|------------|--------|
| **No Drift** | All assumptions intact | Hold |
| **Watch** | 1‑2 assumptions near threshold | Increase monitoring |
| **Partial Drift** | 1 assumption breached | Re‑evaluate, possibly trim |
| **Full Drift** | Thesis broken | **Sell immediately (Structural Stop)** |

---

## 7. Decision Log

| Date | Event | Decision | Rationale |
|------|-------|----------|-----------|
| | | | |
| | | | |

---

## 8. Rebalancing Trigger Check (NEW — Mandatory EOD)

**Purpose**: Automatically detect when positions drift beyond acceptable ranges and generate execution instructions.

### Trigger Types and Thresholds

| Trigger Type | Threshold | Action | Timeframe |
|--------------|-----------|--------|-----------|
| **Single Position Drift** | Weight > Target × 1.20 | Reduce to Target × 1.05 | Next open |
| **Single Position Drift** | Weight < Target × 0.80 | Evaluate: add, hold, or replace | Next open |
| **Sector Drift** | Sector Weight > Cap (40%) | Reduce all positions in sector proportionally | Next open |
| **Sector Drift** | Sector Weight < Target × 0.70 | Evaluate rotation opportunity | Next open |
| **Tier 1 Aggregate** | Tier 1 > 30% of portfolio | Downgrade lowest-conviction Tier 1 to Tier 2 | Immediate |
| **Tier 1 + Tier 2 Aggregate** | > 60% of portfolio | Downgrade excess to Tier 3 | Next open |
| **Cash Drift** | Cash < 10% of portfolio | Reduce lowest-conviction positions | Next open |
| **Cash Drift** | Cash > 25% of portfolio | Identify highest-conviction opportunity | Next open |

### Automated Check Execution (EOD 4:15 PM)

| Step | Action |
|------|--------|
| 1 | Calculate current weight for every position |
| 2 | Compare to target weight (from `07_portfolio-construction.md`) |
| 3 | Calculate sector weights using sector classification |
| 4 | Calculate Tier aggregate weights |
| 5 | Compare cash position to target range |
| 6 | Generate "Rebalancing Order" for any triggered check |

### Rebalancing Order Output Format

## Rebalancing Orders — [DATE]

### Triggered Conditions

| Condition | Current | Threshold | Gap | Action Required |
|-----------|---------|-----------|-----|-----------------|
| MU Position Drift | 6.2% | Target 5.0% × 1.20 = 6.0% | +0.2% | Reduce to 5.25% |
| SOXL Risk Contribution | 31% of budget | > 25% threshold | +6% | Reduce position by 15% |

### Execution Orders

| Order | Ticker | Current Shares | Action | New Shares | Rationale |
|-------|--------|---------------|--------|------------|-----------|
| SELL | MU | 27 | Sell 3 shares | 24 | Weight drift above 1.2x target |
| SELL | SOXL | 130 | Sell 20 shares | 110 | Risk contribution exceeds budget |
| HOLD | All others | — | No action | — | All within tolerance |

Exceptions and Overrides
Condition	Override Action	Approval Required
Tier 1 position with catalyst within 2 weeks	Delay rebalancing until catalyst passes	Manual override
Extreme market volatility (VIX > 30)	Widen drift tolerance to 1.3x	Automatic (system-wide)
Position is locked (tax considerations)	Document and defer	Manual approval
Better opportunity identified	Rotate instead of holding cash	Manual approval

Exception Logging
For every override, log:

Field	Required
Ticker	Yes
Trigger condition	Yes
Override decision	Yes
Rationale	Yes
Expiration date (if temporary)	Yes
Authorizer	Yes