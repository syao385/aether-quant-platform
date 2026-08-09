# Trigger Execution Protocol — Automated Decision Engine

**Purpose**: Convert trigger conditions into executable trade instructions with clear direction: SELL, HOLD, or BUY.

**Effective**: Immediately
**File Version**: 1.0

---

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 1. Trigger Detection (EOD — 4:00 PM)

### Daily Trigger Scan

| Trigger Group | Triggers to Check | Source |
|---------------|-------------------|--------|
| **Weight Drift** | Position vs Target, Sector vs Cap | `07_portfolio-construction.md` |
| **Risk Budget** | Risk Contribution vs Budget | `09_risk-dashboard.md` |
| **Macro Regime** | Regime change detection | `01_macro-regime.md` |
| **Thesis Status** | Drift classification | `08_thesis-monitor.md` |

### Trigger Output Format

## Trigger Scan — [DATE] — 4:00 PM ET

### Active Triggers

| # | Trigger Type | Ticker | Current | Threshold | Gap | Priority |
|---|--------------|--------|---------|-----------|-----|----------|
| 1 | Weight Drift | MU | 6.2% | Target 5% × 1.20 = 6.0% | +0.2% | Medium |
| 2 | Risk Budget | SOXL | 31% | 25% (Tier 3 cap) | +6% | High |
| 3 | Sector Risk | Tech | 71% | 40% | +31% | Critical |
| 4 | Cash Level | Portfolio | 18% | 10-20% | Within range | None |

### No Active Triggers

| Ticker | Reason |
|--------|--------|
| PLTR | Within tolerance |
| COST | Within tolerance |
| AXP | Within tolerance |

## 2. Trigger Response Matrix
Response by Trigger Type
Trigger Type	Response	Execution Time	Order Type
Weight Drift — Above Target	SELL to Target × 1.05	Next Open	Limit (GTC)
Weight Drift — Below Target	HOLD — evaluate add	N/A	N/A
Risk Budget — Single > 20%	SELL 20-30% of position	Immediate	Market (if open) or Next Open
Risk Budget — Single > 15%	SELL 10-15% of position	Next Open	Limit
Sector Risk > 40%	SELL all positions in sector proportionally	Next Open	Limit
Macro Regime Change	Adjust all new orders	Immediate	N/A
Thesis Drift — Partial	HOLD — review within 5 days	N/A	N/A
Thesis Drift — Full	SELL 100%	Immediate	Market
Thesis Drift — Watch	HOLD — increase monitoring	N/A	N/A

Response by Direction
Direction	Definition	Action	Example
SELL	Reduce or exit position	Execute with specified order type	"SELL 3 shares of MU at $877"
HOLD	No action required	Maintain current position	"HOLD all other positions"
BUY	Establish or increase position	Execute with specified order type	"BUY 15 shares of SKHY at $135"

## 3. Direction Classification Matrix
Decision Matrix — Buy, Hold, or Sell
Condition	Direction	Rationale
Weight Drift — Above Target × 1.2	SELL (Type R)	Rebalancing — restore target weight
Weight Drift — Below Target × 0.8	BUY (if conviction supports)	Add to reach target weight
Risk Contribution > 20% of budget	SELL (Type C)	Risk concentration — reduce exposure
Risk Contribution < 10% of budget	HOLD	Maintain existing position
Thesis: Full Drift	SELL (Type S)	Structural stop — exit immediately
Thesis: Partial Drift	HOLD	Monitor — no action yet
Thesis: No Drift	HOLD	Thesis intact — no action
Macro: Risk-Off	HOLD on new buys	Reduce new positions until macro improves
Macro: Risk-On	BUY (with conviction)	Increase position sizing
Valuation > Intrinsic × 1.3	SELL (Type P)	Profit taking — reduce 15-25%
Valuation < Intrinsic × 0.7	BUY	Value opportunity — add if conviction supports
Better Opportunity (2x return)	SELL (rotate)	Replace lower-return position

## 4. Execution Instructions Generator
Automated Trade Order Format
When triggers are detected, the system generates the following:

## Execution Orders — [DATE]

### Priority 1: Critical — Execute Immediately

| Order | Ticker | Direction | Quantity | Price Type | Rationale |
|-------|--------|-----------|----------|------------|-----------|
| SELL | SOXL | SELL | 20 shares (reduce from 130 to 110) | Market at open | Risk budget exceeded Tier 3 cap (31% > 25%) |

### Priority 2: Standard — Execute Next Open

| Order | Ticker | Direction | Quantity | Price Type | Rationale |
|-------|--------|-----------|----------|------------|-----------|
| SELL | MU | SELL | 3 shares (reduce from 27 to 24) | Limit at $877+ | Weight drift above 1.2x target |

### Priority 3: Watch — No Action Required

| Order | Ticker | Direction | Quantity | Price Type | Rationale |
|-------|--------|-----------|----------|------------|-----------|
| HOLD | All others | HOLD | — | — | All within tolerance |

### Cash Impact Summary

| Item | Amount |
|------|--------|
| Cash from sales | ~$6,200 (SOXL ~$2,800 + MU ~$2,600) |
| Current cash | ~$61,000 |
| Projected cash after execution | ~$67,200 (19.8% of portfolio) |
| Target cash range | 10-20% |
| Status | Within range |

## 5. Override Protocol
When to Override
Circumstance	Override Action	Documentation Required
Position has catalyst within 2 weeks	Delay execution 2 weeks	Ticker, catalyst, expiration
Market-wide volatility (VIX > 30)	Widen drift tolerance to 1.3x	Automatic (system-wide)
Tax considerations	Defer to specific date	Ticker, date, reason
Manager override	Manual direction change	Explanation + justification

Override Log Format
Field	Example
Ticker	MU
Original Direction	SELL
Override Direction	HOLD
Override Rationale	Earnings catalyst in 3 days
Override Expiration	August 10, 2026
Authorizer	[Name/Title]
Timestamp	2026-08-08 9:30 AM ET

## 6. Integration with Existing Skills
Step	Source Skill	Data Passed to Trigger System
1	07_portfolio-construction.md	Target weights, Tier assignments, risk tolerance
2	08_thesis-monitor.md	Thesis status, drift classification, stop levels
3	09_risk-dashboard.md	Risk contributions, stress test results
4	01_macro-regime.md	Regime signal, sector cap adjustments
5	10_trigger-execution.md	Generate execution orders

## End-to-End Flow

EOD Data Update (4:00 PM)
    ↓
Risk Dashboard Update (`09_risk-dashboard.md`)
    ↓
Thesis Monitor Check (`08_thesis-monitor.md`)
    ↓
Macro Regime Check (`01_macro-regime.md`)
    ↓
Trigger Detection (`10_trigger-execution.md`)
    ↓
Execution Orders Generated
    ↓
Next Open: Execute Orders

## 7. Sample Output — Full Trigger Execution Report

## Trigger Execution Report — August 8, 2026

### Macro Context
- Regime: Neutral
- Geopolitical: Level 3 (Cautious — 0.85x)
- VIX: 18.5 (Normal)

### Active Triggers

| # | Trigger | Ticker | Detail | Direction |
|---|---------|--------|--------|-----------|
| 1 | Risk Budget | SOXL | Risk contribution 31% > Tier 3 cap 25% | SELL 20 shares |
| 2 | Weight Drift | MU | 6.2% > Target 5% × 1.2 = 6.0% | SELL 3 shares |
| 3 | Sector Risk | Tech | 71% > 40% cap | SELL proportionally |
| 4 | All others | — | Within tolerance | HOLD |

### Execution Instructions

| Priority | Order | Ticker | Direction | Quantity | Price Type |
|----------|-------|--------|-----------|----------|------------|
| 1 | SELL | SOXL | SELL | 20 shares (130→110) | Market at open |
| 2 | SELL | MU | SELL | 3 shares (27→24) | Limit at $877+ |
| 3 | SELL | Tech Sector (proportional) | SELL | See below | Limit at VWAP |
| 4 | HOLD | All others | HOLD | — | — |

### Tech Sector Proportional Reduction

| Ticker | Current Weight | Target Weight After Cap | Action |
|--------|---------------|-------------------------|--------|
| MU | 6.2% | 5.5% | Already addressed |
| SOXL | 5.4% | 4.5% | Addressed above |
| PLTR | 5.0% | 5.0% | No reduction |
| SMH | 5.2% | 5.2% | No reduction |

### Cash Impact

| Item | Amount |
|------|--------|
| Cash from sales | $6,200 |
| Current cash | $61,000 |
| Projected cash | $67,200 (19.8%) |
| Status | Within target range (10-20%) ✅ |

### Summary — Next Open Orders

| Ticker | Direction | Quantity | Price Type | Rationale |
|--------|-----------|----------|------------|-----------|
| SOXL | SELL | 20 | Market | Risk budget exceeded |
| MU | SELL | 3 | Limit $877+ | Weight drift |
| All others | HOLD | — | — | Within tolerance |

## 8. Post-Execution Logging
Log Format
Field	Description
Date	Execution date
Ticker	Executed position
Direction	BUY / SELL
Quantity	Shares executed
Price	Execution price
Execution Type	Market / Limit / VWAP
Trigger Type	R / C / P / L / S
Rationale	Why the trigger fired
Post-Execution Weight	New position weight
Post-Execution Cash	New cash position
Deviation from Target	New weight vs target
