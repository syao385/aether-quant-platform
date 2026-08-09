# Earnings Review — Primary Source Deep Read

**Purpose**: Read the actual 10-Q/10-K and earnings call transcript. No sell-side summaries.

## ⚠️ MANDATORY DATA FETCH PROTOCOL

Before generating ANY earnings review, you MUST:

1. **Fetch the current earnings report**: Search `"[TICKER] [QUARTER] earnings"` and verify against SEC EDGAR or company IR.
2. **Populate financial tables** with actual numbers from the 10-Q/10-K or earnings press release.
3. **Include source + timestamp** for EVERY data point.

**CRITICAL RULES**:
- **DO NOT** use placeholder values (e.g., $3.56 EPS) — these are illustrative only.
- **DO NOT** leave tables blank.
- If data cannot be verified, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [metric]."`

## Data Availability Rating

| Grade | Definition |
|-------|------------|
| A | Full 10-Q/K + transcript + investor presentation |
| B | Partial filing OR third-party transcript only |
| C | News summaries only — skip to "Data Insufficient" |

## Core Financials (Mandatory)

### Income Statement
| Metric | Current Q | Prior Q | YoY | QoQ | Management Guide | Beat/Miss |
|--------|-----------|---------|-----|-----|------------------|-----------|
| Revenue | | | | | | |
| Gross Profit | | | | | | |
| Operating Income (GAAP) | | | | | | |
| Operating Income (Non-GAAP) | | | | | | |
| Net Income (GAAP) | | | | | | |
| Net Income (Non-GAAP) | | | | | | |
| EPS (GAAP) | | | | | | |
| EPS (Non-GAAP) | | | | | | |

**GAAP → Non-GAAP Bridge**:
| Adjustment | Amount | Explanation |
|------------|--------|-------------|
| SBC | | |
| Restructuring | | |
| Amortization | | |
| Other | | |

**Rule**: All values in this table must be populated from the actual 10-Q/10-K or earnings press release. The table structure is provided for formatting only — values are NOT pre-filled.

### Cash Flow Statement
| Metric | Current Q | Prior Q | Quality Check |
|--------|-----------|---------|---------------|
| Operating Cash Flow | | | OCF/NI = ___% |
| Capex | | | (Target >100%) |
| Free Cash Flow | | | |
| Buybacks | | | |
| Dividends | | | |

### Balance Sheet Health
| Metric | Current | Prior | Trend |
|--------|---------|-------|-------|
| Cash + ST Investments | | | |
| Total Debt | | | |
| Net Cash/(Debt) | | | |
| Receivables Turnover | | | |
| Inventory Turnover | | | |

## Management Call Analysis

### Tone Check
| Signal Type | Examples from Call | Count |
|-------------|-------------------|-------|
| 🟢 Candid (admits problems) | | |
| 🟢 Specific (quantitative guidance) | | |
| 🔴 Vague ("we believe," "long-term") | | |
| 🔴 Defensive (blames macro) | | |

### Prior Commitment Tracker
| Prior Commitment | Actual | Status |
|------------------|--------|--------|
| [From last quarter's call] | | ✅/❌/⚠️ |

### Key Q&A
| Analyst Question | Management Response | Quality (1-5) |
|------------------|---------------------|---------------|
| | | |
| | | |

## Post-Earnings Decision Matrix (NEW)

### Earnings Classification Impact

| Classification | Thesis Impact | Portfolio Action | Position Sizing |
|----------------|---------------|------------------|-----------------|
| **Strong Beat + Guide Raise** | Strengthened | **HOLD / ADD** | Consider Tier 1 upgrade |
| **Beat + Guide Maintained** | Unchanged | **HOLD** | Maintain |
| **Beat + Guide Cut** | Weakened | **REDUCE 25-50%** | Tier 2 downgrade |
| **In-Line + Guide Maintained** | Unchanged | **HOLD** | Maintain |
| **In-Line + Guide Cut** | Weakened | **REDUCE 50%** | Tier 3 downgrade |
| **Miss + Guide Cut** | Broken | **SELL 100%** | Structural stop |
| **Miss + Guide Maintained** | Weakened | **REDUCE 25%** | Review within 30 days |

### Earnings Quality Score

| Component | Weight | Score (1-5) |
|-----------|--------|-------------|
| Revenue beat/miss magnitude | 25% | |
| EPS beat/miss magnitude | 25% | |
| Guidance change | 30% | |
| Cash flow quality (OCF/NI) | 20% | |

**Quality Score** = Weighted Average

| Score | Classification | Action |
|-------|----------------|--------|
| 4.0-5.0 | Excellent | ADD / HOLD |
| 3.0-3.9 | Good | HOLD |
| 2.0-2.9 | Poor | REDUCE |
| 1.0-1.9 | Unacceptable | SELL |

## Verdict

**Beat / In-Line / Miss** (vs. consensus)
**Thesis Impact**: Strengthened / Unchanged / Weakened / Broken
**Action**: Add / Hold / Reduce / Sell