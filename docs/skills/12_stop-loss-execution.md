# Stop-Loss Execution — Institutional Framework

**Purpose**: Provide a structured approach to stop-loss execution that avoids liquidity sweeps and emotional decisions.

---

## ⚠️ PERMANENT RULES (Do Not Override)

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 1. Three Types of Stop-Loss

| Type | Definition | Execution Method | When to Use |
|------|------------|------------------|-------------|
| **Structural Stop** | Thesis broken (fact change) | **Market order, immediate** | Q3 guidance miss, insider selling, regulatory crackdown |
| **Technical Stop** | Price-based stop (price change) | **Soft stop + EOD confirmation** | Normal pullbacks, market volatility |
| **Volatility Stop** | Based on volatility expansion | **Wider stop range** | Earnings, macro data, VIX > 25 |

---

## 2. Soft Stop Execution Flow

1. **Set soft stop** = Technical stop × 1.1 (10% buffer)
2. **Trigger alert** when price reaches soft stop
3. **Check three conditions**:
   - Is closing price below the original stop? → Yes = proceed
   - Is volume significantly above average? → Yes = proceed
   - Is the sector also declining? → Yes = proceed
4. **If 2 of 3 conditions are met** → **Reduce position by 50% at next open**
5. **If price recovers above stop on day 3** → Re-enter at lower risk

---

## 3. Trailing Stop (Institutional Method)

**Stop Price** = Recent low (5-day low, 10-day low, or prior pivot point)

| Price Increase | Action |
|----------------|--------|
| +5% to +8% from entry | Move stop to entry (breakeven) |
| +8% to +15% | Move stop to 5-day low |
| +15%+ | Move stop to 10-day low |

**Prohibited**: Do not use percentage-based trailing stops (e.g., -5% from high). Use support-level trailing stops instead.

---

## 4. Structural Down-Turn Protocol

| Scenario | Action | Rationale |
|----------|--------|-----------|
| Thesis broken | **Market order, immediate** | Don't wait for rebound |
| Insider selling | **Market order, immediate** | Insiders know more than you |
| Unknown negative catalyst | **Reduce 50%, observe** | Uncertainty demands capital preservation |
| All else (normal pullback) | Use soft stop | This too shall pass |