# Changelog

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
