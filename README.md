# US Equity Research — an Agent Skill for Claude and ChatGPT

**US stock & market analysis the disciplined way:** daily market read, CTA / options / hedge-fund flows, graded technical levels, forward-P/E valuation bands, earnings previews and reviews, and rule-based buy/trim plans segmented by investor type.

The skill follows the open [Agent Skills](https://agentskills.io) format (`SKILL.md` + references + scripts), so the same folder works in **Claude** (claude.ai, Claude Desktop, Claude Code) and **ChatGPT / Codex**, as well as Cursor, Gemini CLI, Copilot and other agents that read `SKILL.md`.

> Educational analysis framework only — not investment advice.

---

## What it does

| Ask | What you get |
|---|---|
| "What happened in the market today?" | Tape & breadth → macro → flows/positioning → SPY/QQQ/SOXX/IGV levels → conditional scenarios → plan by investor type |
| "Is NVDA a buy here?" | Forward valuation band (current & next FY), calendar rule, technical state (right side / range / breakdown / reversal), implied move, plan for none / light / heavy holders and swing traders |
| "Preview MSFT earnings" / "Review AMZN's quarter" | The bar vs whisper, deciding KPIs, implied move mapped onto levels; the 10-step review checklist and reaction-vs-implied verdict |
| "Build me an add/trim plan" | Tranches, sizing caps, stop-decline entry rule, R/R, the 25% risk red line, hedges |
| "Oil just spiked / yields broke 5% / tariffs" | Four-lens shock playbook with scenarios anchored to a measurable clock |
| "Where are we in the AI capex cycle?" | Capex growth vs level, money chain, monetization checkpoints, credit canaries, semis↔software seesaw |

It works in English and Chinese (中文用户会用中文术语回答: 破位、反弹对待、止跌形态、前瞻估值、计划内加仓…).

**Core rules the skill enforces:** fetch fresh data and date-stamp every number · conditional/probabilistic language only · breaks count on the close or next open · levels are graded zones · separate flows (short term) from fundamentals (long term) · watch actions, not words · never gamble on earnings.

## Contents

```
plugins/us-equity-research/
├── .claude-plugin/plugin.json        # Claude Code plugin manifest
├── .codex-plugin/plugin.json         # Codex legacy manifest
├── plugin.json                       # portable / OpenAI plugin manifest
└── skills/us-equity-research/        # ← the skill itself
    ├── SKILL.md                      # workflows A–F, rules, output templates
    ├── agents/openai.yaml            # ChatGPT/Codex display metadata
    ├── references/
    │   ├── market-structure-flows.md # CTA, gamma, VIX, HF leverage, retail, breadth, credit, seasonality
    │   ├── technical-rules.md        # confirmation rules, graded zones, trend states, patterns, RSI, volume
    │   ├── valuation-earnings.md     # forward P/E bands, calendar rule, SPX fair range, earnings checklists
    │   ├── macro-playbook.md         # rates, Fed, data reading, oil/geopolitics, tariffs, credit
    │   ├── position-risk-rules.md    # sizing, planned adds, trims/rolling, red line, hedging, guardrails
    │   ├── sector-theme-playbooks.md # AI capex chain, circular financing, semis vs software, memory…
    │   ├── case-studies.md           # 19 dated worked examples (2025–26)
    │   ├── heuristics.md             # decision maxims
    │   ├── data-sources.md           # IBKR + Financial Datasets calls per input, free sources, web fallbacks
    │   └── glossary-zh-en.md         # Chinese market jargon → meaning
    └── scripts/
        ├── forward_valuation.py      # EPS × P/E band → low/mid/high + calendar read
        └── position_plan.py          # R/R, tranche weights, options-implied range
.claude-plugin/marketplace.json       # Claude Code marketplace
.agents/plugins/marketplace.json      # Codex / ChatGPT marketplace
```

---

## Install

### Claude Code (plugin marketplace)

```bash
/plugin marketplace add reecemiao/us-equity-research
/plugin install us-equity-research@reecemiao-skills
```

Or from your shell: `claude plugin marketplace add reecemiao/us-equity-research && claude plugin install us-equity-research@reecemiao-skills`. Invoke it with `/us-equity-research:us-equity-research`, or just ask a market question.

### claude.ai and Claude Desktop

1. Download [`us-equity-research.zip`](https://github.com/reecemiao/us-equity-research/releases/latest/download/us-equity-research.zip) from the latest [Release](https://github.com/reecemiao/us-equity-research/releases/latest).
2. Make sure code execution / file creation is enabled (Settings → Capabilities).
3. Go to **Customize → Skills → + → Create skill → Upload a skill**, and choose the ZIP.

### ChatGPT (web/desktop)

1. Download [`us-equity-research.zip`](https://github.com/reecemiao/us-equity-research/releases/latest/download/us-equity-research.zip) from the latest [Release](https://github.com/reecemiao/us-equity-research/releases/latest).
2. In the sidebar open **Plugins → Skills tab → Create → Upload from your computer**, and choose the ZIP. Personal skills are available on Business, Enterprise, Edu and Healthcare plans; desktop and web/mobile install separately.
3. Use it automatically, or mention it with `@us-equity-research`.

### Codex CLI / ChatGPT desktop (plugin marketplace)

```bash
codex plugin marketplace add reecemiao/us-equity-research
```

Restart the ChatGPT desktop app, open the **Plugins Directory**, select the `reecemiao-skills` marketplace and install **US Equity Research**. In Codex you can also ask `$skill-installer` to install `https://github.com/reecemiao/us-equity-research/tree/main/plugins/us-equity-research/skills/us-equity-research`.

### Any agent (skills CLI)

```bash
npx skills add reecemiao/us-equity-research          # Claude Code, Codex, Cursor, Gemini CLI, Copilot, …
npx skills add reecemiao/us-equity-research -g -a claude-code   # global, Claude Code only
```

### Manual

Copy `plugins/us-equity-research/skills/us-equity-research/` into `~/.claude/skills/` (Claude Code) or `~/.codex/skills/` (Codex).

---

## Releasing a new version

1. Bump `version` in `plugins/us-equity-research/plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and the `metadata.version` in `SKILL.md`.
2. Run `./tools/build_zip.sh && python3 tools/validate.py` locally (optional; `dist/` is git-ignored), then commit and push.
3. On GitHub open **Actions → Release → Run workflow**, enter the tag (e.g. `v1.0.1`) and run it.

The workflow rebuilds the ZIP, validates the skill and manifests, creates the tag and release, and attaches `us-equity-research.zip`. Pushing a `v*.*.*` tag, or publishing a release by hand in the GitHub UI, triggers the same job. The latest ZIP is always at `https://github.com/reecemiao/us-equity-research/releases/latest/download/us-equity-research.zip`.

Every push to `main` also runs **Validate** (manifest JSON, version agreement, 200-character description limit, ZIP layout, scripts).

## Provenance

The method was distilled from structured study notes covering ~300 consecutive episodes (Aug 2025 – Nov 2026) of a Chinese-language daily US-market commentary series (视野环球财经). It is an independent, paraphrased synthesis of analytical methods; it contains no transcript text and is not affiliated with or endorsed by the original creator. All dated figures in `references/` are historical examples, never current levels.

## Disclaimer

For education and research only. Nothing here is investment, legal or tax advice, or a recommendation to buy or sell any security. Markets carry risk of loss; do your own research.

## License

[MIT](LICENSE)
