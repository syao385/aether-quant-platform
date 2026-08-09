# Risk Dashboard — Stress Testing & Drawdown Analysis

**Purpose**: Understand portfolio risk before it happens, not after. Integrates intraday stop-loss alerts to protect against liquidity sweeps.

---

## ⚠️ MANDATORY CSV PARSING PROTOCOL

Before calculating ANY risk metric, you MUST:

1. **Parse the provided `Portfolio_Positions_*.csv` file**.
2. **Calculate portfolio-level metrics** (Beta, Volatility, Drawdown, Concentration) from the actual positions.
3. **Use the CSV values** for all `Current` entries in the tables below.

**CRITICAL RULES**:
- **DO NOT** use hard-coded placeholder values (e.g., 0.6–1.2 for Beta).
- **DO NOT** leave `Current` cells blank.
- If the CSV is unavailable, output: `"DATA UNAVAILABLE — Portfolio CSV not found."` and stop.
- All calculations must be based on the CURRENT CSV data.

## ⚠️ PERMANENT RULES (Do Not Override)

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always state "today" vs. "yesterday" explicitly.
3. **Data Verification**: Every data point must include source + timestamp. If unverified → state "DATA UNAVAILABLE."
4. **No Inference**: Never guess price movements. Only use verified data.

---

## 1. Portfolio-Level Risk Metrics

| Metric | Current | Acceptable Range |
|--------|---------|------------------|
| Portfolio Beta (vs. S&P 500) | [CALCULATE FROM CSV] | 0.6 – 1.2 |
| Max Drawdown (1-yr) | [CALCULATE FROM CSV] | < -25% |
| Volatility (annualized) | [CALCULATE FROM CSV] | < 20% |
| Sharpe Ratio (1-yr) | [CALCULATE FROM CSV] | > 0.5 |
| Concentration (Top 5) | [CALCULATE FROM CSV] | < 60% |
| Sector Concentration | [CALCULATE FROM CSV] | < 40% |

---

## 2. Stress Tests

### Scenario 1: 2008-Style Financial Crisis
- Market drop: -50%
- Portfolio impact: -____%
- Worst position: _____
- **Action**: [Hedge / Reduce beta / Add cash]

### Scenario 2: 2020-Style COVID Crash
- Market drop: -35%
- Portfolio impact: -____%
- Worst position: _____
- **Action**: [Hedge / Reduce beta / Add cash]

### Scenario 3: Rate Shock (+200bps in 6 months)
- Growth stock impact: -____%
- Value stock impact: -____%
- Portfolio impact: -____%
- **Action**: [Rotate to value / Add duration hedges]

### Scenario 4: Hormuz Closure / Oil Shock (NEW)
- Oil spikes to >$100
- Nasdaq impact: -5% to -10%
- Portfolio impact: -____%
- Worst position: [highest beta tech]
- **Action**: Reduce tech exposure, increase energy/defense, apply 0.5x regime multiplier

### Scenario 5: Deal Reached / Oil Plunge (NEW)
- Oil plunges to <$70
- Nasdaq impact: +5% to +10%
- Portfolio impact: +____%
- Best position: [highest beta tech]
- **Action**: Aggressively add tech, increase regime multiplier to 1.25x

---

## 3. Position-Level Risk

| Ticker | Beta | Drawdown (52wk) | Liquidity (ADV) | Position Size | Risk Score |
|--------|------|-----------------|-----------------|---------------|------------|
| | | | | | |
| | | | | | |

**Risk Score** = Beta × (Position % / 10%) × (1 + MaxDD%)

**Interpretation**:
- Risk Score < 0.5 = Low risk
- Risk Score 0.5 – 1.0 = Moderate risk
- Risk Score > 1.0 = High risk (review stop-loss)

## 3.5 Risk Contribution Dashboard (NEW)

**Purpose**: Monitor which positions are consuming disproportionate risk relative to their conviction tier.

### Risk Contribution Calculation
Risk Contribution = (Position % × Beta × 30-Day Volatility) / Portfolio Risk

### Dashboard Output Format

| Rank | Ticker | Tier | Position % | Beta | Volatility | Risk Contribution | % of Budget | Status |
|------|--------|------|------------|------|------------|-------------------|-------------|--------|
| 1 | SOXL | 3 | 5.4% | 3.0 | 65% | 10.5% | 31.0% | ⚠️ OVER |
| 2 | MU | 1 | 6.2% | 1.5 | 45% | 4.2% | 12.3% | ✅ |
| 3 | PLTR | 1 | 5.0% | 1.8 | 50% | 4.5% | 13.2% | ✅ |
| 4 | COST | 1 | 5.7% | 0.7 | 20% | 0.8% | 2.4% | ✅ |

### Risk Contribution Rules

| Rule | Threshold | Action |
|------|-----------|--------|
| **Single position (Tier 1)** | Risk Contribution > 15% of budget | Review — potential trim |
| **Single position (Tier 1)** | Risk Contribution > 20% of budget | **Reduce immediately** |
| **Single position (Tier 2)** | Risk Contribution > 10% of budget | Review |
| **Single position (Tier 3)** | Risk Contribution > 8% of budget | **Reduce immediately** |
| **Sector Risk Contribution** | > 40% of budget | Reduce all positions in sector proportionally |
| **Tier 1 Aggregate** | > 55% of budget | Downgrade/reduce |

### Action Recommendations

| Risk Contribution Status | Recommended Action | Priority |
|--------------------------|-------------------|----------|
| SOXL at 31% (Tier 3, low conviction) | **Reduce position by 30-40%** | High |
| Any Tier 3 > 8% of risk budget | **Reduce to Tier 3 cap** | High |
| Any position > 20% of risk budget | **Reduce immediately regardless of tier** | Critical |

## 3.6 Sector Risk Contribution Dashboard (NEW)

### Sector Risk Calculation
Sector Risk Contribution = Sum of all position risk contributions in sector

### Dashboard Output

| Sector | Risk Contribution | % of Budget | Cap | Status |
|--------|-------------------|-------------|-----|--------|
| Technology/Semiconductor | 28.5% | 71.3% | 40% | ❌ OVER |
| Financials | 4.2% | 10.5% | 25% | ✅ |
| Consumer | 2.4% | 6.0% | 20% | ✅ |
| Energy | 1.5% | 3.8% | 25% | ✅ |

### Sector Action Rules

| Status | Action |
|--------|--------|
| Sector Risk > 40% | Reduce all positions in sector proportionally |
| Sector Risk > 35% but < 40% | Pause any new positions in sector |
| Sector Risk < 20% and sector has positive macro | Consider adding positions |
---

## 4. Intraday Stop-Loss Monitoring (MANDATORY at 11:30 AM EST)

Run this check at the end of the opening window.

### Alert Thresholds

| Alert | Trigger | Action |
|-------|---------|--------|
| **Price breaks soft stop** | Price < Stop Price (set in morning) | Send alert: "[TICKER] breached soft stop at [TIME]" |
| **Price breaks structural stop** | Price < Structural Stop Price | **IMMEDIATE ACTION REQUIRED** — Sell at market |
| **VIX spike >30** | VIX > 30 | Widen all stop-losses by 20% (volatility buffer) |
| **Sector drawdown** | Sector ETF down >3% | Check if stop-loss should be adjusted |

### Intraday Protocol (11:30 AM Check)

1. Check all positions against their morning stop-loss levels.
2. If any position is **within 2% of its soft stop**, place a **"close-only" limit order** (takes effect if price continues falling in the afternoon).
3. If any position **breaches its structural stop**, execute immediately at market — do not wait for the close.
4. Log all breaches in `08_thesis-monitor.md` decision log.

---

## 5. End-of-Day Risk Review (MANDATORY at 4:00 PM EST)

| Check | Action |
|-------|--------|
| Review all positions that breached soft stop | Apply 2-day confirmation rule from `08_thesis-monitor.md` |
| Check VIX closing level | If VIX > 25, apply 0.75x regime multiplier for next day |
| Check sector performance | If a sector > 40% of portfolio is down >3%, rebalance target |
| Update Risk Score table | Log changes in Decision Log |

---

## 6. Monthly Review Cadence

| Review Type | Frequency | Focus |
|-------------|-----------|-------|
| Macro Regime | Monthly | Rates, liquidity, sentiment |
| Thesis Monitor | Quarterly | Fact vs. price changes |
| Risk Dashboard | Monthly | Stress tests, alerts |
| Deep Research | Annually | Full re-analysis |

---

## 7. Quick Reference: Stop-Loss Execution Rules

| Stop Type | Trigger | Execution | Waiting Period |
|-----------|---------|-----------|----------------|
| **Technical (Soft)** | Price < Stop Price | Sell at next open | 2-day confirmation |
| **Technical (Soft) + High Volume** | Price < Stop Price + Volume >2x ADV | Sell at next open | 1-day (distribution confirmed) |
| **Structural (Hard)** | Thesis broken / Red line breached | Sell immediately | 0-day |
| **Volatility (VIX >30)** | Stop is too tight | Widen stop by 20% | Immediate adjustment |

---
