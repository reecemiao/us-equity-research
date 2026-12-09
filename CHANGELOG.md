# Changelog

## 1.3.0 — 2026-12-09
Recalibrated from 33 new transcripts (2025-08-31 to 2026-07-11). All are weekly member deep-dives: earnings-season valuation tables for Q3-2025, Q4-2025 and Q1-2026, sector EPS tables, and teaching episodes on flows, options and technique.
- SKILL.md:
  - Rule 4 now says why the close and open count (both are auctions), and that a broken zone is reclaimed only by a close above its top.
  - Workflow B adds a months-ahead read, revision-path stability as trust in the band, structure-first levels and the 5-day rolling VWAP.
  - Workflow D adds a wait threshold for pending builds, holder vs chaser at the ceiling, and clock-based shock plans.
  - Workflow E gives each scenario branch a probability and an EPS/P/E path.
  - Workflow G adds revision-count thresholds, the "what hasn't consensus priced" stress and the calendar rule for the index.
- `technical-rules.md`:
  - Grading level strength: points vs zones, structure first, time beats volume.
  - Rolling VWAP as the institutional cost line, with four states.
  - Auction mechanics behind the open/close rule, plus execution templates after a confirmed break.
  - Weekend CFD quotes are not a signal.
- `valuation-earnings.md`:
  - Months-ahead calculation and the 6–12 / 18 / 24-month horizon.
  - Quality of overvaluation: real EPS raises vs a concept ride.
  - Revision-path volatility as a reliability grade; flat next-FY EPS counts as decline-type; windfall declines; out-year EPS as a model.
  - CAPM expected-return line for high-beta stocks; per-name multiple adjustments; China ADRs and commodity processors.
  - Index calendar rule, Fibonacci zone map with index→stock drawdown mapping, and rescaling on a growth cut.
  - "What hasn't consensus priced" step for the sector table; revision-count thresholds with the Q3-2025, Q4-2025 and Q1-2026 runs; the flow-vs-fundamental sell-off test.
- `market-structure-flows.md`:
  - JPM collar: finding the strikes from open interest, and pin-then-release behaviour.
  - ETF creations and redemptions moving whole sectors.
  - Participant and rebalancing table; HF gross cap and multi-strategy style switches.
  - Supply/demand regimes, base rates, the squeeze signature, and how to read family-office surveys.
- `macro-playbook.md`:
  - Hormuz scenario table with probabilities, GDP and EPS paths.
  - Winners and losers swapping when a shock clears; energy EPS lag.
  - Tariff incidence, the Fed as a trading factor, and the gold + bitcoin sleeve cap.
- `position-risk-rules.md`:
  - Clock-based tranche cuts and the pending-build wait threshold.
  - Defensive-name sizing, holder vs non-holder at the ceiling, event and M&A-rumour trades.
  - Venture-bucket structure, ~10% lifeline cash, close-or-roll for every option, and synthetic positions as an advanced tool (the guardrail stands).
- `sector-theme-playbooks.md`:
  - March-2026 AI monetization baseline (share of growth vs needed), the payback clock, and 20× as the failure ceiling.
  - Late-cycle "trading smaller" sign.
  - Bank model split, broker/exchange ladder, payments/BNPL avoid, defense budget logic, consumer trade-down, dividend selection, US-listed Chinese stocks, and the theme-IPO drain then resonance.
- Case studies 23–25: the revision count turning before the index, a collar strike pinning then letting go, and months-ahead with quality of overvaluation. Also new heuristics, about 40 glossary terms and new data sources (rolling VWAP and beta from IBKR history, OFR Hedge Fund Monitor, 13F lag, UBS Family Office Report).
- **Changed views:**
  - The JPM collar break is no longer treated as instant forced selling: a ~0.5% overshoot is still pinned, and the move accelerates only beyond it.
  - The AI monetization tracker now states its metric. The Mar 2026 share-of-growth version ranked MSFT first; the Aug 2026 bp version ranked GOOG first on speed.
  - The gold cap now covers gold and bitcoin together.
  - The S&P 500 multiple history note is corrected: Dec 2025 used 16–18× / 13–15×.
  - Energy went from no medium-term upside (Jan 2026) to leading 2027 growth (Mar 2026), with the war largely priced.
  - Health Care's 2026 growth was cut to ~5.6% in Mar 2026 before it led 2027 in Nov.

## 1.2.0 — 2026-12-01
Recalibrated from 23 new transcripts (2026-05-31 to 2026-11-29), all weekly member deep-dives on valuation tables, process rules and themes.
- New workflow G in SKILL.md, a quarterly refresh: weekly earnings-season valuation tables with an EPS revision count, a 13-sector EPS-growth ranking, and the S&P 500 fair range, with each sell-off diagnosed as a P/E event or an EPS event.
- `valuation-earnings.md`: EPS revision path; decline-type (next-FY EPS below current) skip rule; one-off normalisation (stake gains, tariff refunds, non-GAAP); 5–10% dilution haircut; de-rating order (P/E first, EPS cuts later); position in the band; calendar-month pro-rating between FY bands; P/S framework for unprofitable growers; ERP and forward-margin checks; sector EPS-growth table; earnings-season gauges.
- `technical-rules.md`: §10 eighteen single-condition no-buy vetoes; §11 nine high-win-rate buy setups; RSI(6)/RSI(24) settings and thresholds; minimum market cap for technicals to work; small vs big structure.
- `market-structure-flows.md`: VIX ÷ VIX3M term-structure regime table for sizing; mandate rotation into defensives; concentration masking damage (watch RSP/IWM); MOVE "split pricing".
- `position-risk-rules.md`: tranche weights and front-loading; partial-fill and early-rebound rules; sizing for the swing; cash-secured puts and covered calls while waiting; VIX-based hedging; idle-cash parking; three stances under uncertainty.
- `sector-theme-playbooks.md`: hyperscaler AI-monetization tracker (bp vs hurdle, speed vs robustness); dated AI falsification hurdles and exit hierarchy; bubble markers; new IPO teardown (§10) and theme teardown (§11); payments, duopolies, power producers, defense, cyber, telecom, airlines frames.
- `macro-playbook.md`: EPS vs P/E transmission; hiking-cycle sector map; data-centre permitting lag.
- Case studies 20–22 (rates-up/index-up desensitisation, P/E-not-EPS sell-off, IPO implied-growth ladder); new heuristics, glossary terms and free EPS-revision data sources.
- **Changed views:** S&P 500 multiple table now 14–16× for 7–9% growth and 11–12× for single digits (was 15–17× / 12–14×); the 10y at 5% is no longer an index-level red line (index danger zone 5.5–6% held for 2–3 months, or TIPS > 3%); R/R 1:1 accepted only for documented high-win-rate setups (≥ 2:1 otherwise); no immediate re-buy after a stop (was "buy back above the breakout"); index buyers who can't read patterns may use split resting orders at strong index zones; cash-secured puts at planned entries are allowed (naked puts still are not); the telecom spectrum moat was being eroded by satellite competition.

## 1.1.0 — 2026-11-30
- New `references/data-sources.md`: Interactive Brokers (IBKR) connector as the primary data source, mapping every workflow input (indices, sector breadth, history, VIX, implied move, option OI, yields, oil, futures, earnings insights) to its call, with tested quirks and web fallbacks for the gaps (forward FY EPS, CTA/HF positioning, macro consensus, FedWatch).
- `position_plan.py implied` now derives the 1-sigma range from implied vol (`--iv --days`) or the ATM straddle (`--straddle`).
- SKILL.md rule 1 points to the new reference; the skill stays read-only (no order, alert or watchlist calls).
- `data-sources.md` adds the Financial Datasets connector: yield curve, CPI/PCE, jobs and claims, GDP, TTM P/E history for the valuation band, reported quarters, management guidance, segments, debt schedules, ETF constituents (SOXX for semis breadth), insider/13F data and news, with per-request cost guidance.
- Tested quirks recorded: use `period="ttm"` for P/E history (quarterly P/E is several times too high); don't take the consensus bar from Financial Datasets' earnings estimates; IBKR earnings insights stay the source for consensus.
- Free routes: Fed pricing from IBKR ZQ fed funds futures, HY/IG spreads from FRED, leveraged-fund positioning from CFTC Traders in Financial Futures.

## 1.0.0 — 2026-11-29
- First release. Methodology distilled from 299 daily US-market commentary transcripts (2025-08 to 2026-11-24).
- Workflows A–F (market read, single stock, earnings, position plan, shock playbook, themes), 9 reference files, 2 helper scripts.
- Claude Code / Codex marketplaces, ChatGPT & claude.ai upload ZIP, release and validation workflows.
