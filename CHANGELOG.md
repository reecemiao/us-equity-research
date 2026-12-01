# Changelog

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
