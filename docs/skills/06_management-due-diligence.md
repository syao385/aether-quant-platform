# Management Due Diligence

**Purpose**: Background check on the people running the company. This is where most retail investors cut corners.

## Quantitative Screen

## ⚠️ MANDATORY INSIDER DATA FETCH PROTOCOL

Before populating the Quantitative Screen, you MUST fetch insider transaction data from SEC EDGAR:

| Metric | Search Query | Source | Output Rule |
|--------|--------------|--------|-------------|
| **Insider Buying (12 mo)** | `"[TICKER] insider transactions"` | SEC EDGAR / OpenInsider | Must include total dollar amount and number of transactions |
| **Insider Selling (12 mo)** | `"[TICKER] insider transactions"` | SEC EDGAR / OpenInsider | Must include total dollar amount and number of transactions |
| **CEO Tenure** | `"[TICKER] CEO"` | Company website / SEC | Must include start date |
| **CEO Compensation** | `"[TICKER] executive compensation"` | SEC DEF 14A | Must include total compensation |

**CRITICAL RULES**:
- **DO NOT** guess insider activity.
- If data cannot be verified, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for insider transactions."`
- All data must include source + timestamp.

| Metric | Data | Assessment |
|--------|------|------------|
| CEO Tenure | [POPULATE FROM SEC] | [>5 yrs = good / <3 yrs = caution] |
| Insider Buying (12 mo) | [POPULATE FROM SEC] | [> $1M = bullish / 0 = neutral / selling = caution] |
| Insider Selling (12 mo) | [POPULATE FROM SEC] | [<10% of holdings = normal / >20% = red flag] |
| CEO Pay / Net Income | [POPULATE FROM SEC]% | [<2% = good / >5% = excessive] |
| Founder Status | Y/N | [Founder-led = +1] |
| Board Independence | [POPULATE FROM SEC]% | [>66% = good] |

## Qualitative Assessment

### Track Record
- Previous roles: _____
- Track record of capital allocation:
  - Buybacks: [disciplined / opportunistic / excessive]
  - Acquisitions: [value-creating / value-destroying]
  - Dividends: [growing / stagnant / none]
- Track record of guidance: [always beats / usually meets / frequently misses]

### Incentive Alignment
- How is management compensated?
  - [ ] Stock options (dilutive)
  - [ ] RSUs (less dilutive)
  - [ ] Performance-based (ROIC / FCF targets)
  - [ ] Time-based only (weak alignment)
- **Alignment Score**: _____ / 5

### Reference Checks (Public Sources)
- Glassdoor rating: _____
- Employee turnover (if disclosed): _____
- Former employee sentiment (LinkedIn, Blind, etc.): _____
- Regulatory/legal issues: _____

## Red Flag Checklist
- [ ] CEO has sold >20% of holdings in last 12 months
- [ ] Multiple CFO changes in last 5 years
- [ ] Related-party transactions not at arm's length
- [ ] Frequent restatements or "accounting adjustments"
- [ ] Audit firm changed recently
- [ ] Compensation not linked to performance metrics

## Final Assessment

| Dimension | Score | Evidence |
|-----------|-------|----------|
| Competence | /5 | |
| Integrity | /5 | |
| Alignment | /5 | |
| **Composite** | /5 | |

**Verdict**: Trustworthy / Cautious / Untrustworthy