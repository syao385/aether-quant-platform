# Quality Screen — 10-Minute Pass/Fail

## ⚠️ MANDATORY COMPANY DATA FETCH PROTOCOL

Before populating ANY Gate in this quality screen, you MUST execute a web search for the company's current financial metrics:

| Metric | Search Query | Source | Output Rule |
|--------|--------------|--------|-------------|
| Revenue Growth (3-yr CAGR) | `"[TICKER] revenue growth 3 year"` | Yahoo Finance / MarketBeat | Must include source + timestamp |
| Gross Margin | `"[TICKER] gross margin"` | Yahoo Finance | Must include source + timestamp |
| ROE | `"[TICKER] return on equity"` | Yahoo Finance | Must include source + timestamp |
| OCF / Net Income | `"[TICKER] operating cash flow"` | Yahoo Finance | Must include source + timestamp |
| Debt / Equity | `"[TICKER] debt to equity"` | Yahoo Finance | Must include source + timestamp |
| P/E Ratio | `"[TICKER] PE ratio"` | Yahoo Finance | Must include source + timestamp |
| P/S Ratio | `"[TICKER] price to sales"` | Yahoo Finance | Must include source + timestamp |
| EV/EBITDA | `"[TICKER] EV to EBITDA"` | Yahoo Finance | Must include source + timestamp |
| FCF Yield | `"[TICKER] free cash flow yield"` | Yahoo Finance | Must include source + timestamp |

**CRITICAL RULES**:
- **DO NOT** use placeholder values (`[X]%`, `$X`, `_____`) in the final output.
- **DO NOT** leave any cell blank.
- If a metric cannot be verified, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [metric]."`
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
| Metric | Current (Source + Timestamp) | Historical Avg (Source) | Sector Avg (Source) | Pass? |
|--------|---------|----------------|------------|-------|
| P/E | [POPULATE FROM SEARCH] | [POPULATE] | [POPULATE] | [Yes/No] |
| P/S | [POPULATE] | [POPULATE] | [POPULATE] | [Yes/No] |
| EV/EBITDA | [POPULATE] | [POPULATE] | [POPULATE] | [Yes/No] |
| FCF Yield | [POPULATE] | [POPULATE] | [POPULATE] | [Yes/No] |
- **Pass/Fail**: _____ (Need at least 1 metric below historical avg)

### Gate 6: Mirror Test
"I am buying [TICKER] at [$X] because:
1. [Business essence in 1 sentence]
2. [Moat in 1 sentence]
3. [Management reason in 1 sentence]
4. [Valuation reason in 1 sentence]
5. [What could go wrong in 1 sentence]"

**✅ PASS / ❌ FAIL** — If you can't write 5 sentences, don't buy.

### Gate 7 (NEW): Geopolitical Exposure Assessment

| Factor | Assessment | Pass? |
|--------|------------|-------|
| **Revenue exposure to conflict zones** | [<5% / 5-15% / >15%] | |
| **Supply chain exposure to Middle East** | [None / Limited / Significant] | |
| **Energy cost sensitivity** | [Low / Medium / High] | |
| **Hormuz alternative routes available** | [Yes / No] | |

**Pass/Fail**: Need at least 2 of 4 "Low/None" to pass.

## Final Decision

| Ticker | Gate 1 | Gate 2 | Gate 3 | Gate 4 | Gate 5 | Gate 6 | **Decision** |
|--------|--------|--------|--------|--------|--------|--------|--------------|
| [A] | | | | | | | |
| [B] | | | | | | | |
| [C] | | | | | | | |

**Only companies with ALL 6 gates passed proceed to deep research.**