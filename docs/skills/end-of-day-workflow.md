# End‑of‑Day Workflow — 3:30 PM – 5:00 PM EST

**Purpose**: Close positions, confirm breakouts, update thesis, and prepare for tomorrow.

---

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 1. Power Hour Execution (3:30 PM – 4:00 PM)

| Action | Details |
|--------|---------|
| Check all positions for stop‑loss breaches | If any position breached a soft stop, log it for 2‑day confirmation |
| Check for any positions > 5% from target | Trim if position size exceeds portfolio cap (5% tactical, 15% core) |
| Cancel any unfilled limit orders | If not filled by 3:45 PM, cancel and re‑evaluate for tomorrow |

## 2. Close Confirmation (4:00 PM)

Run the **Breakout/Fakeout Confirmation** for today:

| Closing Price vs. Breakout Level | Classification | Action |
|----------------------------------|----------------|--------|
| Price closed **above** breakout level | ✅ **Valid Breakout** | Hold; consider adding on pullback |
| Price closed **inside** previous range | ❌ **Fakeout** | **Sell** or **reduce** tomorrow |
| Price closed **below** support | ❌ **Breakdown** | **Sell** immediately at next open |

## 3. End‑of‑Day Thesis Check (4:15 PM)

For EVERY open position, answer these questions (from `08_thesis-monitor.md`):

| Question | Yes/No | If Yes → Action |
|----------|--------|-----------------|
| Is the thesis still intact? | | If No → Structural stop |
| Have any red lines been breached? | | If Yes → Structural stop |
| Is there a new negative catalyst? | | If Yes → Structural stop |
| Is this a normal pullback? | | If Yes → Soft stop (2‑day rule) |

## 4. Update Decision Log (4:30 PM)

| Ticker | Today's Close | Action | Rationale |
|--------|---------------|--------|-----------|
| [A] | $X | Hold/Trim/Sell | [Reason] |

## 5. Prepare for Tomorrow (4:45 PM)

| Task | Details |
|------|---------|
| Check tomorrow's earnings calendar | Identify BMO/AMC releases |
| Set price alerts | For entry levels (breakouts, pullbacks) and stop-loss levels |
| Update watchlist | Based on today's breakouts and catalysts |

### 5.1 FRIDAY OVERRIDE: Pre-Fetch Weekend Earnings

**If today is FRIDAY**, run the weekend earnings calendar search in advance:

1. **Search**: `"earnings calendar [MONDAY_DATE] to [FRIDAY_DATE]"`
2. **Pre-populate** the `weekend-review.md` earnings table with verified tickers, dates, and times.
3. **Save to decision log** so the weekend report is not delayed by search latency.
4. **Output**: `"Weekend earnings calendar pre-fetched on [DATE] at [TIME] ET. Source: [SOURCE]."`

---