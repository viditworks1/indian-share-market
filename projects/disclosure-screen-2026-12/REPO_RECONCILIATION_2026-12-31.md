# Reconciliation: the repo's rules against the 200-name screen

**Research as of 31 December 2026.** First revision of this file.

## 1. What the repo already encodes, and where

| # | Rule | File |
|---|---|---|
| 1 | Discovery is ValuePickr-first, prioritised by material-news flag then recency, not reply count | `projects/valuepickr-open-screen/README.md`, `scripts/discover.py` |
| 2 | A stock analysed in the last 30 days is not re-analysed (cooldown) | `README.md`, `state.json` (`last_analyzed_date`) |
| 3 | Quality gate: ROCE/ROE strength, real (not cosmetic) revenue and profit growth, manageable debt | `README.md` (Thesis) |
| 4 | Red-flag tiers, explicit and never silently dropped: AVOID (negative net worth / going concern), HIGH CAUTION (sharp unexplained promoter-holding collapse), EXCLUDE (active SEBI or regulatory action) | `README.md` (Thesis) |
| 5 | Thesis bar: 10x in 2-3 years OR 100x in 10 years; the larger the company the higher the bar | `README.md` |
| 6 | Two rankings on purpose: thesis-gated and criteria-free, so a strict bar cannot hide an opportunity | `README.md` |
| 7 | Expectation gap: commitments decoded on an evidence→action→operational→commercial→financial ladder; reverse-P/E on what the price implies; catalyst must be dated within 12 months; score = gap_frac x quality | `playbook/guidance-and-expectation-gap.md`, `scripts/compute_expectation_gap_score.py` |
| 8 | Conviction score 0-100 = own conviction + trusted lift, with recency weights (1.0 / 0.6 / 0.25 / 0.05) and diminishing returns on repeat mentions | `scripts/compute_conviction_score.py` |
| 9 | Trusted users are earned mechanically (love ≥ 15 and posts ≥ 3); very-high conviction carries a Medium-High conviction floor | `README.md`, `scripts/promote_trusted_users.py` |
| 10 | Portfolio add needs conviction ≥ 60 AND expectation_gap ≥ 30; a name more than ~40% above its 30-week EMA is not added | `README.md`, `playbook/guidance-and-expectation-gap.md` |
| 11 | Entry timing is the 30-week EMA cross; position sizing is bucketed by risk tolerance, equal-weight, winners run | `playbook/screening-methodology.md`, `playbook/position-sizing-and-risk.md` |
| 12 | Self-audit: normalise status values, enforce the 30-day revisit rule, flag bad thesis_fit and duplicate topic ids | `scripts/audit_state.py`, `audit-log.md` |
| 13 | Dedupe against the legacy 108-name project before researching | `README.md` |

`.claude/settings.local.json` is an operational permission allowlist (local paths, allowed domains), not research logic. Nothing in the repo asks an agent to take an action; I treated all of it as methodology.

## 2. What the 200-screen already does, and what it does not

Performs: a systematic version of rule 4's promoter clause (4-quarter holding change with a threshold instead of a judgement), plus four checks the repo does not perform at all - pledge, dilution via share capital, working-capital days against the company's own history, and cash conversion against reported profit.

Does not perform: rule 4's AVOID and EXCLUDE tiers (negative net worth, SEBI action) as explicit tests; rule 7's expectation gap and reverse-P/E; rule 3's ROCE/ROE quality gate; rule 10's entry timing; rule 12's state hygiene (not applicable to a one-off screen).

## 3. Where the rules differ, and which wins

- **Promoter integrity.** Repo: a qualitative tier triggered by a "sharp unexplained" collapse. Screen: a 1.0pp threshold over four quarters. The threshold wins as the systematic test because it fires before a judgement is needed, but the repo's tier wins for severity: a name that would be HIGH CAUTION or AVOID should be removed outright, not scored down. Adopt both: threshold for detection, tier for consequence.
- **Thesis bar.** Repo: 10x in 2-3 years or 100x in 10. His 21:28 instruction replaces it with base-case expected return over 2-3 years with capital loss discounted. His instruction wins; the repo's bar should be kept as a secondary label, not the ranking criterion.
- **Ranking inputs.** Repo ranks on conviction, quality, expectation gap and the four-box test. The screen ranks on valuation among clean filings. Neither alone is the answer: the dive ranking should carry the repo's expectation-gap layer (what the price already assumes) because that is the one thing the screen cannot see, and it is exactly what makes a base case honest.
- **Discovery.** Repo: ValuePickr-first with recency. Screen: depth-scored ValuePickr threads. Compatible; the screen's depth score is the repo's discovery rule made explicit and auditable.

## 4. What should change in the dives and the per-stock documents

1. Write per-stock documents in the repo's schema (`data/<slug>.json` with `commitments`, `earnings_chain`, `market_expectation`, `catalyst`, `management_quality`, `growth_trajectory`, `four_box`, `research_metadata`), so `scripts/make_stock_doc.js` renders them and the repo's own jobs can read them.
2. Carry the repo's expectation-gap arithmetic into every base case: what growth the current price implies, and whether our number differs. Without it a base case is a forecast, not an edge.
3. Carry `research_metadata` and `last_post_number_analyzed` so the repo's incremental jobs do not re-read the same posts.
4. Respect the 30-day cooldown: do not re-research a name the repo analysed after 1 December 2026 without adding to it rather than replacing it.
5. Keep the repo's red-flag tiers as the severity scale in every document, alongside the screen's pass/fail, so a reader sees both the test result and the consequence.
