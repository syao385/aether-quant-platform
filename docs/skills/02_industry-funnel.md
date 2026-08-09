# Industry Funnel — Sector Rotation Assessment

**Purpose**: Identify hot sectors for momentum candidates based on current institutional flows and relative strength.

---

## ⚠️ MANDATORY SECTOR DATA FETCH PROTOCOL

Before populating the Sector Assessment Matrix, you MUST execute web searches for current sector metrics:

| Metric | Search Query | Source | Output Rule |
|--------|--------------|--------|-------------|
| **Relative Strength (3-month)** | `"[SECTOR] ETF relative strength 3 months"` | Yahoo Finance / TradingView | Must include source + timestamp |
| **Institutional Flows (1-month)** | `"[SECTOR] ETF fund flows"` | ETF.com / Yahoo Finance | Must include source + timestamp |
| **Sector ETF Volume (vs ADV)** | `"[SECTOR] ETF average daily volume"` | Yahoo Finance | Must include source + timestamp |
| **Earnings Momentum** | `"[SECTOR] earnings revisions"` | FactSet / MarketBeat | Must include source + timestamp |

**CRITICAL RULES**:
- **DO NOT** use hard-coded values (e.g., +12%, +$430M) from the example table below.
- **DO NOT** leave the matrix blank.
- If a search returns no results, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [sector]."`
- All data must include source + timestamp (ET).

## Six Gates (All Must Pass)

### Gate 1: Circle of Competence
- Can I explain this business to a 10-year-old in 2 sentences?
- Have I read at least 3 years of annual reports?
- Do I understand how this company makes money AND how it could lose money?
- **Pass/Fail**: _____ (If Fail → STOP)

### Gate 2: Financial Health (Quantitative)
| Metric | Threshold | Actual | Pass? |
|--------|-----------|--------|-------|
| Revenue Growth (3-yr CAGR) | >10% | | |
| Gross Margin | >40% (software) / >25% (hardware) | | |
| ROE | >15% OR improving trend | | |
| OCF / Net Income | >70% | | |
| Debt / Equity | <60% | | |
| **Pass/Fail**: _____ (Need ≥4/5)

### Gate 3: Moat Check (Qualitative)
- [ ] Brand/Pricing Power: Can they raise prices without losing customers?
- [ ] Switching Costs: Would customers leave if competitor was 20% cheaper?
- [ ] Network Effects: Does each new user make the product more valuable?
- [ ] Scale: Are they the low-cost producer?
- [ ] IP/Regulatory: Do patents or licenses block competitors?
- **Moat Score**: _____ / 5 (Need ≥3/5)

### Gate 4: Management Quality
- Founder-led or professional management?
- Insider buying vs. selling in last 12 months: _____
- CEO compensation as % of net income: _____
- Track record of capital allocation (buybacks vs. acquisitions vs. dividends): _____
- **Pass/Fail**: _____

### Gate 5: Valuation
| Metric | Current | Historical Avg | Sector Avg | Pass? |
|--------|---------|----------------|------------|-------|
| P/E | | | | |
| P/S | | | | |
| EV/EBITDA | | | | |
| FCF Yield | | | | |
- **Pass/Fail**: _____ (Need at least 1 metric below historical avg)

### Gate 6: Mirror Test
"I am buying [TICKER] at [$X] because:
1. [Business essence in 1 sentence]
2. [Moat in 1 sentence]
3. [Management reason in 1 sentence]
4. [Valuation reason in 1 sentence]
5. [What could go wrong in 1 sentence]"

**✅ PASS / ❌ FAIL** — If you can't write 5 sentences, don't buy.

## Gate 7: Geopolitical Exposure Assessment (NEW — Mandatory)

**Purpose**: Evaluate whether a company's operations, supply chain, or revenue streams are exposed to geopolitical risks that could materially impact the investment thesis. This is not optional during periods of elevated geopolitical tension.

#### Assessment Factors

| Factor | Assessment Options | Data Source | Pass Threshold |
|--------|-------------------|-------------|----------------|
| **Revenue Exposure to Conflict Zones** | [<5% / 5-15% / >15%] | 10-K geographic segment breakdown | <15% |
| **Supply Chain via Red Sea / Hormuz** | [None / Limited / Significant] | 10-K supply chain risk disclosure | None or Limited |
| **Energy Cost Sensitivity** | [Low / Medium / High] | COGS analysis, industry data | Low or Medium |
| **Hormuz Alternative Routes Available** | [Yes / No / Partial] | 10-K, logistics data | Yes or Partial |
| **Headquarters / Operations in Conflict Region** | [No / Limited / Significant] | 10-K, news | No |
| **Regulatory Risk (Export Controls/Sanctions)** | [None / Moderate / High] | Regulatory filings, news | None or Moderate |
| **Currency Exposure to Volatile Regions** | [None / Moderate / High] | 10-K FX exposure | None or Moderate |

#### Scoring Rules

| Total High-Risk Factors | Assessment | Action |
|------------------------|------------|--------|
| **0-1 factors** | **LOW RISK** | ✅ PASS — Normal position sizing |
| **2 factors** | **MEDIUM RISK** | ⚠️ PASS WITH CAUTION — Reduce position size by 15% |
| **3+ factors** | **HIGH RISK** | ❌ FAIL — **DO NOT BUY**; existing positions: evaluate structural stop |

#### Pass/Fail Criteria

| Rule | Pass Condition |
|------|---------------|
| **Primary Rule** | At least **4 of 7** factors must be "None/Low" or "Low/Medium" |
| **Critical Rule** | If "Revenue Exposure >15%" OR "Supply Chain = Significant" → **AUTOMATIC FAIL** |
| **Secondary Rule** | If "Headquarters in Conflict Region" = Significant → **AUTOMATIC FAIL** |
| **Discretionary Rule** | If "Regulatory Risk" = High → **AUTOMATIC FAIL** |

#### Scoring Template

| Factor | Assessment | Score |
|--------|------------|-------|
| Revenue Exposure to Conflict Zones | [<5% / 5-15% / >15%] | [1/2/3] |
| Supply Chain via Red Sea / Hormuz | [None / Limited / Significant] | [1/2/3] |
| Energy Cost Sensitivity | [Low / Medium / High] | [1/2/3] |
| Hormuz Alternative Routes Available | [Yes / Partial / No] | [1/2/3] |
| Headquarters in Conflict Region | [No / Limited / Significant] | [1/2/3] |
| Regulatory Risk | [None / Moderate / High] | [1/2/3] |
| Currency Exposure to Volatile Regions | [None / Moderate / High] | [1/2/3] |

**Total Score** (max 21):

| Score | Classification | Action |
|-------|---------------|--------|
| **7-9** | LOW RISK | ✅ PASS — Full allocation |
| **10-13** | MEDIUM RISK | ⚠️ PASS — Reduce position size by 15% |
| **14-21** | HIGH RISK | ❌ FAIL — Pass entirely |

#### Additional Due Diligence for High-Risk Regions

If Gate 7 passes but the company has any exposure to conflict zones, require:

| Item | Source | Timeline |
|------|--------|----------|
| Management discussion of geopolitical risk on recent earnings calls | Seeking Alpha transcript | Last 4 quarters |
| Insurance coverage for supply chain disruption | 10-K risk factors | Current |
| Hedging program details (if any) | 10-K derivatives disclosure | Current |
| Alternative sourcing strategy | 10-K, management commentary | Current |

#### Examples

| Ticker | Sector | Revenue Exposure | Supply Chain | Energy Sensitivity | Hormuz Route | Rating | Decision |
|--------|--------|------------------|--------------|-------------------|--------------|--------|----------|
| **MU** | Memory/Semiconductor | <5% (US/APAC) | Limited | Medium | Partial | LOW | ✅ PASS |
| **OXY** | Oil & Gas | 15%+ (Middle East) | None (US shale) | Low | No | LOW | ✅ PASS |
| **TSM** | Semiconductor | >15% (Asia) | Limited | Medium | Partial | HIGH | ❌ FAIL |

#### Portfolio Implications

| Gate 7 Result | Impact on Position Sizing | Impact on Stop-Loss |
|---------------|--------------------------|---------------------|
| **LOW RISK (Score 7-9)** | Full allocation (1.0x multiplier) | Standard stop-loss |
| **MEDIUM RISK (Score 10-13)** | 0.85x multiplier (15% reduction) | Tighten stop-loss by 10% |
| **HIGH RISK (Score 14-21)** | **PASS** — No position | N/A |

#### Research Enhancement

For any company passing Gate 7 with **Medium Risk** score, add the following to the deep research (`04_deep-research.md`):

## Geopolitical Risk Appendix

### Risk Factors Identified
- [Factor 1]: [Assessment]
- [Factor 2]: [Assessment]

### Contingency Plan
- [Management's stated plan]
- [Alternative supply chain options]

### Monitoring Plan
- [Triggers for escalation]
- [Frequency of review]

**Gate 7 applies to every new position. If Gate 7 fails, the stock is automatically rejected, regardless of Gates 1-6.**

## Gate 8: Sector Rotation Assessment (NEW)

**Purpose**: Assess whether the sector is in an uptrend with institutional inflows, or if capital is rotating elsewhere.

### Sector Assessment Criteria

| Metric | Bullish Signal | Bearish Signal |
|--------|---------------|----------------|
| **Relative Strength (3-month)** | > 1.0 (outperforming SPY) | < 0.8 (underperforming) |
| **Institutional Flows (1-month)** | Net positive > $100M | Net negative > $100M |
| **Sector ETF Volume** | > 1.5x ADV | < 0.8x ADV |
| **Institutional Coverage** | Increasing ratings | Decreasing ratings |
| **Earnings Momentum** | Positive revisions > 5% | Negative revisions < -5% |

### Sector Assessment Matrix

| Sector | RS 3M (Source + Timestamp) | Flows 1M (Source + Timestamp) | ETF Volume (Source + Timestamp) | Earnings Rev (Source + Timestamp) | Rating | Direction |
|--------|-------|----------|------------|--------------|--------|-----------|
| [POPULATE FROM LIVE SEARCH] | [LIVE RS] | [LIVE FLOWS] | [LIVE VOL] | [LIVE REV] | [BULLISH/NEUTRAL/BEARISH] | [ADD/WATCH/AVOID] |

### Sector Rotation Recommendation

| Sector | Assessment (from live matrix) | Recommendation | Weight Change |
|--------|------------|----------------|---------------|
| [POPULATE FROM LIVE SEARCH] | [BULLISH/NEUTRAL/BEARISH] | [Add/Hold/Reduce] | [X%] |

## Final Decision

| Ticker | Gate 1 | Gate 2 | Gate 3 | Gate 4 | Gate 5 | Gate 6 | Gate 7 | Gate 8 | **Decision** |
|--------|--------|--------|--------|--------|--------|--------|--------------|
| [A] | | | | | | | | | |
| [B] | | | | | | | | | |
| [C] | | | | | | | | | |

**Only companies with ALL 8 gates passed proceed to deep research.**