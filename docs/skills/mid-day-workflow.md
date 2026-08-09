# Mid‑Day Workflow — 11:30 AM – 3:00 PM EST

**Purpose**: Monitor positions, validate morning breakouts, and prepare for the afternoon session.

---

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 1. Validate Morning Breakouts (12:00 PM)

Check every stock that broke out this morning:

| Condition | Action |
|-----------|--------|
| Price still above breakout level | ✅ **Valid** – continue holding |
| Price retested breakout level and bounced | ✅ **Valid** – add if pullback was bought |
| Price closed back inside the range (on hourly chart) | ❌ **Fakeout** – reduce or exit |
| Price broke below support (on hourly chart) | ❌ **Breakdown** – exit immediately |

## 2. Check VIX & Macro (12:30 PM)

| VIX Level | Action |
|-----------|--------|
| < 15 | Normal – maintain risk |
| 15 – 25 | Elevated – tighten stops by 5% |
| > 25 | High – reduce position sizing multiplier to 0.7x |

## 3. Scan for Afternoon Momentum (2:00 PM)

Use `stockbee-momentum.md` Pattern A (4% Breakout) on 1‑hour chart:

| Signal | Action |
|--------|--------|
| Stock breaks above 1‑hour high with volume > ADV | **Add** to existing position (25% of target) |
| Stock breaks down below 1‑hour low with volume > ADV | **Reduce** position by 25% |

## 4. Review Stop‑Loss Orders (2:30 PM)

| Check | Action |
|-------|--------|
| Any position within 2% of soft stop | Place a **close‑only limit order** to protect |
| Any position already below soft stop for 2 days? | **Sell at next open** (per `08_thesis-monitor.md`) |
| VIX > 30? | Widen all stops by 20% (volatility buffer) |

## 5. Prepare for Power Hour (3:00 PM)

| Action | Details |
|--------|---------|
| Review all open orders | Check if limit orders are still valid |
| Adjust trailing stops | Move stop to today's low for positions up >5% |
| Log any thesis changes | Update `08_thesis-monitor.md` decision log |

---

**End of `mid-day-workflow.md`**