# Opening Bell Workflow — 9:30 AM – 11:30 AM EST

**Purpose**: Execute pre‑planned trades, validate breakouts, and avoid fakeouts during the most volatile window of the day.

---

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT. Always state "today" vs. "yesterday" explicitly.
3. **Data Verification**: Every data point must include source + timestamp. If unverified → state "DATA UNAVAILABLE."
4. **No Inference**: Never guess price movements. Only use verified data.

---

## Phase 1: The Opening Print & Immediate Reaction (9:30 AM – 9:45 AM)

### Step 1.1: Check the Gap (9:30 AM)

| Action | Data | Source |
|--------|------|--------|
| Compare opening price to yesterday's close | Gap % | Broker terminal |
| Compare opening price to pre‑market high/low | Gap vs. pre‑market range | TradingView |

**Classification**:
- **Gap Up** (>+2%): Bullish bias, but watch for fade.
- **Gap Down** (<‑2%): Bearish bias, but check for fake breakdown.
- **Flat** (±1%): Neutral – likely range‑bound.

### Step 1.2: Execute Pre‑Planned Orders (9:31 AM)

| Order Type | Action |
|------------|--------|
| **Structural Stop** (thesis broken) | **Sell immediately at market** — no exceptions |
| **Technical Stop** (soft stop triggered) | Place a **close‑only limit order** to sell if price continues falling |
| **Take‑Profit Limit** (hit target) | **Order already filled** — log the trade |

### Step 1.3: Fakeout Detection (9:35 AM – 9:45 AM)

**Check the 15‑minute candle**:

| Signal | Interpretation | Action |
|--------|----------------|--------|
| Opened down, now back to flat/green | **Fake breakdown** — institutions are buying the dip | **Buy** if within 2% of pre‑market low |
| Opened up, now back to flat/red | **Fake breakout** — institutions are selling into strength | **Do NOT chase**; cancel buy orders |
| Opened and holding direction | **Valid gap** — follow the trend | Execute as planned |

### Step 1.4: Earnings Time Verification for Gap Movers (9:40 AM)

**Purpose**: Prevent Day 1 vs Day 2 classification errors on the open.

| Action | Check | Source |
|--------|-------|--------|
| For **every** stock on your watchlist that gapped up/down on earnings, pull the release time. | BMO or AMC? | Yahoo Finance / Company IR |

**Classification Rule**:

| If Release Was... | And Today Is... | Then Today Is... | Strategy Implication |
| :--- | :--- | :--- | :--- |
| **AMC** (Yesterday) | The next trading day | **Day 1 EP** | **DO NOT chase the open.** Wait for the 10:30 AM reversal or Day 2 VWAP touch. |
| **BMO** (Today) | The current trading day | **Day 1 EP** | **Valid opening gap.** Watch for VWAP hold above pre-market levels. |
| **BMO** (Yesterday) | The next trading day | **Day 2 EP** | **Valid VWAP touch or 5-day MA entry.** Volume dry-up patterns are now active. |

**Execution Override**:
- If a stock is classified as **Day 1 AMC**, cancel all pre-market limit orders and switch to "watch only" mode until 10:30 AM.
- If a stock is classified as **Day 2 BMO**, proceed with VWAP/5-day MA limit orders as planned.

---

## Phase 2: The Institutional Smackdown (10:00 AM – 10:30 AM)

### Step 2.1: VWAP Check (10:00 AM)

| Condition | Interpretation | Action |
|-----------|----------------|--------|
| Price > VWAP with volume > ADV | Institutional **accumulation** | **Hold** or **add** (if entry plan) |
| Price < VWAP with volume > ADV | Institutional **distribution** | **Reduce** or **cancel** buy orders |
| Price near VWAP | Fair value – neutral | Wait for direction |

### Step 2.2: Breakout / Fakeout Classification (10:15 AM)

Use the **Breakout/Fakeout Matrix**:

| Pattern | Price Action | Volume | Retest | Classification | Action |
|---------|--------------|--------|--------|----------------|--------|
| Break above resistance | Holds above | >1.5x ADV | Yes, holds | ✅ **Valid Breakout** | Add/scale in |
| Break above resistance | Rejects & closes back inside | Spike then fade | No | ❌ **Fakeout** | **Avoid / trim** |
| Break below support | Continues lower | >1.5x ADV | No | ❌ **Breakdown** | Exit/trim |
| Break below support | Reverses & closes back above | Spike then fade | Yes | ✅ **Fake Breakdown** | **Buy the dip** |

### Step 2.3: Dark Pool / Delta Check (10:30 AM)

| Signal | Interpretation | Action |
|--------|----------------|--------|
| Cumulative Volume Delta > 0 (taker buys > sells) | Institutional accumulation | **Confirm** buys |
| Cumulative Volume Delta < 0 | Institutional distribution | **Cancel** buys or reduce |

---

## Phase 3: The Mid‑Morning Lull & Final Execution (10:45 AM – 11:30 AM)

### Step 3.1: Re‑evaluate Entry Prices (10:45 AM)

| Condition | Action |
|-----------|--------|
| Stock is down >2% with no news | **Wait** – could be fake breakdown or real weakness |
| Stock is up >2% with no catalyst | **Do not chase** – risk of fade |
| Stock is down >2% with positive catalyst | **Buy** the dip (limit order 1‑2% below VWAP) |
| Stock is up >2% with strong catalyst | **Add** if volume confirms and price > VWAP |

### Step 3.2: Place Limit Orders (11:00 AM)

**Use tiered entry based on risk guide:**

| Conviction Level | Entry Tranche | Price Relative to VWAP | Position % of Target |
|------------------|---------------|------------------------|----------------------|
| **High** (valid breakout, catalyst strong) | 1st tranche | VWAP – 1% | 50% |
| **High** (valid breakout, catalyst strong) | 2nd tranche | VWAP – 2% | 30% |
| **High** (valid breakout, catalyst strong) | 3rd tranche | VWAP – 3% (or session low) | 20% |
| **Medium** (uncertain breakout) | 1st tranche | VWAP – 2% | 60% |
| **Medium** | 2nd tranche | VWAP – 3% | 40% |
| **Low** (watch only) | — | — | **0%** |

### Step 3.3: End of Opening Window Review (11:30 AM)

| Comparison | Interpretation | Action |
|------------|----------------|--------|
| 11:30 price > 9:45 high | **Breakout confirmed** – institutions defended the level | **Keep** all orders |
| 11:30 price < 9:45 low | **Breakdown confirmed** – no institutional support | **Cancel** all buy orders; consider reducing |
| 11:30 price inside 9:45 range | **Sideways** – no clear direction | **Hold** orders for next session |

---

## 4. Intraday Triage (If Something Breaks)

| Situation | Action |
|-----------|--------|
| **Sudden -8% plunge with no news** | **Price change** – do nothing; wait for 10:30 reversal |
| **Sudden -8% plunge with news (e.g., DOJ investigation)** | **Fact change** – check if red line breached; if yes, **sell immediately** |
| **Sudden +10% spike with no news** | **Wait** – likely a fake; do not chase |
| **Sudden +10% spike with catalyst** | **Check volume** – if >2x ADV, it may be real; but do not chase; wait for pullback |

---

**End of `opening-bell-workflow.md`**