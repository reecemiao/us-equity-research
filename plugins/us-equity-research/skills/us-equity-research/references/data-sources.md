# Data sources — IBKR for markets, Financial Datasets for fundamentals and macro

Rule 1 says fetch before you state a number. When the IBKR connector is available (tools named `…Interactive_Brokers_IBKR__…` or similar: `search_contracts`, `get_price_snapshot`, `get_price_history`, `get_option_parameters`, `get_option_data`, `search_futures`, `search_earnings_insights`, `get_earnings_insight`, `preview_screener`), use it as the primary source and fall back to web search only for the gaps listed at the bottom. When the Financial Datasets connector is available (`get_macro_data`, `get_financial_metrics`, `get_earnings`, `get_kpi_guidance`, `get_index_fund`, `get_news`, …), use it for macro prints, fundamentals, guidance and index constituents (section below). Without either connector, use web search for everything and say so.

**Read-only.** This skill only reads market data. Never call order, alert, watchlist or screener-saving tools (`create_order_instruction`, `submit_order`, `create_alert`, `create_watchlist`, `create_saved_screener`, …) unless the user explicitly asks for that action in their own words.

**Cost.** Financial Datasets calls are billed per request (standard ≈ $0.02 on the credits plan; `get_kpi_guidance`, `get_kpi_metrics` and `get_kpi_non_gaap` are premium at several times that). Fetch only what the answer needs, use `limit`, and reuse results within the answer. IBKR quotes are covered by the user's account.

## Call pattern

1. **Resolve once.** `search_contracts(<symbol>)`, then pick the row whose `symbol` matches exactly, `country_code` is US, and whose `sections` contain the security type you need (STK, IND, OPT, FUT). Reuse the id for the rest of the answer. Contract and expiration ids are internal: never show them to the user.
2. **Batch quotes.** `get_price_snapshot(contract_id_exs=["<id>@<exchange>", …], market_data_names=[…])`. At most 100 data points per call (contracts × fields): 50 contracts with 2 fields, 25 with 4.
3. **Closes come from history, not the snapshot.** For the open/close rule use `get_price_history(step=ONE_DAY, outside_rth=false)`. The snapshot `last` can carry extended-hours trades (tested 2026-11-27: SPY snapshot 731.30 vs official close 728.32).
4. **Check extreme prints.** If a daily high or low doesn't appear in the intraday tape, treat it as a vendor error and draw no level from it (*META showed a 711 high on 2025-12-12 that never traded*).
5. **Stamp freshness.** Request `top_status` and report it with the date: REALTIME, DELAYED, FROZEN (market closed, last value), FROZEN_DELAYED, or REJECT (no market-data subscription, so fall back).

## What to pull for each workflow step

| Need | IBKR call | Symbols / fields | Notes |
|---|---|---|---|
| Four indices and leadership | snapshot | SPX (IND, CBOE), NDX (IND, NASDAQ), INDU (IND, CME), RUT (IND, RUSSELL); or SPY, QQQ, DIA, IWM | fields `last`, `change`, `top_status` |
| Equal-weight vs cap-weight | snapshot | RSP vs SPY | difference in `change_pct` |
| Sectors up out of 11 | one batch snapshot | XLK XLF XLV XLY XLP XLE XLI XLB XLU XLRE XLC | count `change_pct > 0` |
| Semis breadth (SOX x/30) | one batch snapshot | the 30 SOX members (get the current list by web search) | ≤50 contracts × 2 fields |
| Volume vs average | snapshot | `volume`, `avg_90d_usd_volume` | or compare against 20-day history |
| NYSE advance/decline | snapshot | AD-NYSE (IND) | often REJECT without a subscription, so use the sector count instead |
| Levels, trend state, RSI, MAs | history | daily bars: `period=ONE_YEAR`; weekly: `step=ONE_WEEK, period=FIVE_YEARS` | compute MAs and RSI in code from closes |
| Rolling VWAP (institutional cost line) | history | daily bars with high, low, close, volume | Σ((H+L+C)/3 × volume) ÷ Σ volume over 5 (or 10, 60) sessions, computed in code |
| Beta for the CAPM line | history | the stock and SPY daily closes, 1–2 years | regression slope of returns; cross-check a quote page's beta |
| 52-week / 26-week / 13-week range | snapshot | `misc_statistics` | |
| VIX band and term structure | snapshot | VIX, VIX9D, VIX3M (IND, CBOE); VIX futures via `search_futures` | contango vs backwardation; compute the VIX ÷ VIX3M ratio for the regime table in `market-structure-flows.md` §4 |
| Implied move (68% band) | snapshot | underlying `implied_vol_underlying` → `daily_iv`; or the ATM straddle | `position_plan.py implied --price P --iv IV --days D`, or `--straddle S` |
| Call/put walls, gamma strikes, collar check | `get_option_parameters` → `get_option_data` (bounded strikes) → snapshot `option_open_interest` | SPX/SPY or the stock, at the relevant expiry | biggest OI strikes near spot; for the JPM collar, scan the quarter-end SPX expiry near spot −5%, −20% and +5% for ~15k–40k-contract outliers |
| IV rank / richness | snapshot | `implied_volatility_percentile`, `historical_vol` | IV vs 30-day realised |
| Put/call volume | snapshot | `underlying_today_option_volume`, `underlying_avg_option_volume` | today vs average |
| 10y / 30y yields | snapshot | TNX, TYX (IND, CBOE) | **quoted ×10**: 49.38 = 4.938% |
| Treasury futures | `search_futures` | ZN, ZB (CBOT) | pass the native exchange |
| Fed pricing (FedWatch-style) | `search_futures` → snapshot | ZQ 30-day fed funds (CBOT), one contract per month | implied average rate for the month = 100 − price; compare consecutive months around each FOMC date |
| Oil | `search_futures` → snapshot | Brent: BZ (NYMEX); WTI: CL (NYMEX) | sort by `contract_month`; skip a front month in its last days |
| Equity futures overnight | `search_futures` → snapshot | ES, NQ (CME) | for the pre-market read only; breaks still count on the cash close |
| Dollar | snapshot | UUP (ETF) as a proxy | no DXY index under that name |
| Earnings: bar, actuals, guidance | `search_earnings_insights(contract_ids=[…])` → `get_earnings_insight(id)` | preview before, recap after | confirm the report date with company IR; quarterly consensus EPS and revenue, actuals and surprise, KPIs, guidance, themes, peer read-across, historical post-earnings reactions. **Primary source for the consensus bar.** |
| Movers and unusual volume | `get_screener_capabilities` once, then `preview_screener` | US stocks selector | for "what moved today" |

## Financial Datasets — fundamentals, macro, guidance

| Need | Call | Notes |
|---|---|---|
| Treasury curve, 2s10s, 10y/30y | `get_macro_data(dataset="yield_curve")` | latest curve with no dates; history with `start_date`/`end_date`. Percent units (10y 4.94 = 4.94%), unlike IBKR's TNX |
| CPI / PCE prints and components | `get_macro_data(dataset="inflation")` | 14 series incl. core, shelter, services ex-energy, core PCE (`pce_core_sa`, the Fed's measure). `change_12m_pct` can be null where a comparison month was never published; then compute it from history or say so |
| Jobs report, JOLTS, jobless claims | `get_macro_data(dataset="labor")` | payrolls (`change_prior` is the monthly print, thousands), unemployment, U-6, hourly earnings, claims |
| GDP, corporate profits, saving rate | `get_macro_data(dataset="gdp")` | latest estimate only; say which estimate (advance / second / third) if it matters |
| Policy rates | `get_macro_data(dataset="interest_rates")` | lags 2–9 days; use ZQ futures for what the market expects next |
| Stock's own historical P/E range (`forward_valuation.py --pe-hist`) | `get_financial_metrics(period="ttm", limit=8–12)` | **use `ttm`.** `period="quarterly"` divides market cap by one quarter's earnings, so its P/E is several times too high (NVDA, tested: 91× quarterly vs 28× TTM). Values are as of each filing date, not daily |
| Margins, growth, FCF yield, leverage | `get_financial_metrics_snapshot` or `get_financial_metrics(period="ttm")` | |
| Reported quarter: actuals, margins, cash flow, capex | `get_earnings(ticker)` | from the 8-K / 10-Q, with filing link and time (`AFTER_HOURS` etc.). **Do not use its `estimated_*` fields or `signals` as the consensus bar** (tested 2026-11-30: its NVDA Q3 revenue estimate was $91.4B vs IBKR's $108.8B consensus); take the bar from IBKR earnings insights or web search |
| Management guidance with exact wording | `get_kpi_guidance(ticker, limit=…)` | premium. Revenue, margin, opex guidance per period, with `change_direction` (initiated / raised / lowered) and a link to the press-release sentence. Use for "guidance vs consensus" in the earnings review |
| Segment revenue / op income | `get_segmented_financials` | for sum-of-the-parts and segment KPIs |
| Debt maturities, rates, credit lines | `get_debt_schedule` | for the credit-canary checks in `sector-theme-playbooks.md` |
| Index / ETF constituents and weights | `get_index_fund(ticker)` | e.g. SOXX (tested; 30 equity holdings) for the semis breadth count (keep `asset_class="equity"` rows; drop cash and futures lines), SPY for S&P 500 members. Then quote them in one IBKR batch |
| Insider sales, 13F, 13D/G | `get_insider_trades`, `get_insider_sale_notices`, `get_institutional_holdings`, `get_beneficial_ownership` | slow-moving positioning context, never a timing signal |
| Market-wide or company news | `get_news(ticker?)` | headlines with source and time; open the article for detail. Judge the news by the price reaction (rule 6) |

## Free sources (fetch directly)

| Need | Source | Notes |
|---|---|---|
| Credit spreads | FRED CSV: `https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2` (HY OAS); `BAMLC0A0CM` (IG OAS) | daily, one-day lag |
| Futures positioning by trader type | CFTC Traders in Financial Futures: `https://www.cftc.gov/dea/futures/financial_lf.htm` | weekly (Tuesday data, released Friday). Leveraged-fund and asset-manager longs/shorts in ES, NQ, ZN. A proxy for HF/CTA positioning, not trigger levels |
| Filings | SEC EDGAR | primary evidence; Financial Datasets links to it |
| 10-Q vs press release, geographic revenue | SEC EDGAR: the 8-K exhibit against the 10-Q; the 10-K segment note for revenue by country | for the filing diff and the export-control haircut |
| Fed reserve-management purchases | New York Fed, Treasury securities operational details (monthly schedule) | amount and dates; not QE |
| Firm-level AI adoption | US Census Business Trends and Outlook Survey | share of firms using AI now and expected in six months |
| VIX / VIX3M history | Cboe index data pages (daily history downloads) | for how long the term-structure ratio has been above 1 |
| Single-stock EPS revision trend | Yahoo Finance quote → Analysis tab | consensus EPS now vs 7/30/60/90 days ago and the count of up/down revisions; adjusted (non-GAAP) basis |
| Index forward EPS, forward operating margin, Mag-7 vs the 493 | Yardeni Research free chart books | for turns in forward EPS and margins |
| SPX EPS growth, forward P/E, guidance counts | FactSet *Earnings Insight* (free weekly PDF) | weekly; read the front-page summary |
| Hedge-fund size, leverage and liquidity by strategy | OFR Hedge Fund Monitor (US Treasury) | lagged by months: a learning and back-test tool, not timing |
| Fund holdings | SEC 13F filings (or a 13F aggregator such as WhaleWisdom) | long shares plus long calls and puts at notional value (no strikes, expiries or short positions), up to ~45 days after quarter-end. Never copy a put position from it; a trimmed top holding may be rebalancing. Use rolling VWAP for the live cost picture |
| Long-horizon allocation intentions | UBS Global Family Office Report (annual) | read held vs planning-to-add separately |

## Gaps, and where to go instead

These are in neither connector. Use web search, name the source type and date it:

- **Forward FY EPS consensus** (current and next fiscal year) for `forward_valuation.py`: IBKR earnings insights carry quarterly estimates only and Financial Datasets has no estimates tool. Search for "<ticker> FY<yy> EPS consensus" (the Yahoo Analysis tab above shows it with its revision trend) and cite the provider and date. Sanity-check it against the latest guidance and TTM EPS from `get_financial_metrics`. Aggregators differ; cross-check two before calling a revision trend.
- **Systematic flows and positioning**: CTA trigger levels and flow tables, hedge-fund gross/net leverage percentiles, JPM collar strikes, JPM tactical desk, pension rebalancing estimates, buyback window. These come from sell-side and prime-brokerage notes that reach the public through news coverage. IBKR option OI can cross-check strike levels; CFTC TFF shows the direction of leveraged-fund positioning.
- **Macro consensus** (what CPI, payrolls, ISM… were expected to print): the economic calendar. The actual prints come from `get_macro_data`; ISM is in neither connector.
- **Fed meeting probabilities as published**: CME FedWatch (or derive them from ZQ futures, above).
- **Short interest**: FINRA / exchange releases.
- **Share of S&P 500 members above the 50-DMA**: market-breadth pages (search "percent of S&P 500 stocks above 50-day average"), or compute it from member closes.
- **CDS levels**: news coverage.
