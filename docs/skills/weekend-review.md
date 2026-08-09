# Weekend Review — Saturday Morning

**Purpose**: Review the past week’s breakouts, fakeouts, and breakdowns to prepare for the coming week.

---
## ⚠️ MANDATORY DATA FETCH PROTOCOL (Step 0)

Before populating ANY section of this weekend review, you MUST execute web searches for:

| Search Item | Query Template | Source | Output Rule |
|-------------|----------------|--------|-------------|
| **Next Week's Earnings** | `"earnings calendar [MONTH] [DAY]"` | Nasdaq / MarketBeat / Yahoo Finance | Full list with dates + BMO/AMC |
| **Current Oil Prices** | `"Brent crude price"` / `"WTI crude price"` | Investing.com / Reuters | Must include source + timestamp |
| **Current 10-Year Yield** | `"10 year treasury yield"` | Treasury.gov / CNBC | Must include source + timestamp |
| **Current VIX** | `"VIX today"` | CBOE / Yahoo Finance | Must include source + timestamp |

**CRITICAL RULES**:
- **DO NOT** leave any table blank.
- **DO NOT** use placeholder tickers or dates.
- If a search returns no results, output: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [query]."`
- All data must include source + timestamp.

## ⚠️ PERMANENT RULES

1. **Language**: All outputs MUST be in English.
2. **Time Zone**: All times are EST/EDT.
3. **Data Verification**: Every data point must include source + timestamp.
4. **No Inference**: Never guess price movements.

---

## 0. MANDATORY DATA FETCHING PROTOCOL (Before Writing)

**Purpose**: Ensure all time-sensitive sections are populated with verified, current data. Do not leave sections blank.

### 0.1 Earnings Calendar Fetch (MANDATORY)
- **Action**: Before populating Section 4, execute a web search for the upcoming week's earnings calendar.
- **Search Query**: `"earnings calendar [Month] [Day] [Year]"` OR `"[Ticker] earnings date"` for specific holdings.
- **Primary Sources**: Nasdaq.com, MarketBeat, Yahoo Finance, Investing.com.
- **Output Rule**: Populate the table with Ticker, Company, Date, and Time (BMO/AMC). If a search returns no results, explicitly state: `"DATA UNAVAILABLE — SOURCE NOT FOUND for [Date]."`
- **Prohibited**: Leaving the table empty, writing "None," or assuming no earnings are scheduled without verifying via search.


## 1. Weekly Breakout Review

| Task | Action |
|------|--------|
| List all stocks that broke out during the week | From daily opening‑bell logs |
| Classify each as Valid / Fakeout / Breakdown | Use classification matrix |
| For Valid Breakouts: note the pullback level | Set buy alerts for next week |
| For Fakeouts: add to "Avoid" list | Do not trade |
| For Breakdowns: check if support is holding | Set sell alerts if holding |

## 2. Performance Review

| Metric | Calculate |
|--------|-----------|
| Valid Breakout win rate | # of valid breakouts that continued >5% / total valid breakouts |
| Fakeout avoidance rate | # of fakeouts avoided / total fakeouts |
| Breakdown capture rate | # of breakdowns exited before >10% loss / total breakdowns |

**Rule**: If Valid Breakout win rate < 50%, refine classification criteria.

## 3. Macro & Geopolitical Update

| Check | Source |
|-------|--------|
| Oil price (Brent/WTI) | Bloomberg, Reuters |
| 10‑year Treasury yield | Treasury.gov |
| VIX closing level | CBOE |
| Geopolitical news (Hormuz, Iran, China) | Reuters, BBC |

## 4. Build Watchlist for Next Week

| Criteria | Action | Data Source |
|----------|--------|-------------|
| **Upcoming Earnings (Next Week)** | **MANDATORY SEARCH**: Query earnings calendar for the upcoming trading week. Populate the table below with verified tickers, dates, and times. | Nasdaq.com / MarketBeat / Yahoo Finance |
| Valid breakouts from this week | Add to watchlist with pullback levels | Daily logs |
| Stocks with momentum (Stockbee scan) | Add to momentum watchlist | `10_stockbee-momentum.md` scan |

### 4.1 Earnings Watchlist Table (Populated via Mandatory Search)

| Date | Ticker | Company | Time (BMO/AMC) | Your Position? | Priority |
|------|--------|---------|----------------|----------------|----------|
| [POPULATE FROM EARNINGS CALENDAR SEARCH] | [TICKER] | [COMPANY] | [BMO/AMC — verified] | [Yes/No] | [High/Med/Low] |

## 5. Set Alerts for Next Week

| Alert Type | Levels |
|------------|--------|
| Buy alerts | Breakout levels + pullback levels |
| Sell alerts | Stop‑loss levels for all open positions |
| Macro alerts | Oil > $90, VIX > 25, 10‑year > 5% |

---

**End of `weekend-review.md`**