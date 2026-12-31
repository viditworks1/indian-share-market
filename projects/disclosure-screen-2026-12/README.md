# Disclosure screen, December 2026

**Research as of 31 December 2026.** Prices and multiples at that close; filings retrieved that day. This is the first revision of this folder; nothing earlier was overwritten.
Stage 1 of the second research programme: a red-flag screen on filings, not ratios, across 200 names where deep research already exists.

## Universe
Drawn from the ValuePickr-first universe of 947 names in `projects/valuepickr-open-screen/state.json` (667 with a forum thread). A name enters only if its thread has 25+ posts, a post since 31 Dec 2025, and at least two primary-work signals in the last 25 posts (concall or transcript, annual report, investor presentation, capex, capacity, order book, guidance, EBITDA, segment, commissioning, cash flow). Names with a repo deep-dive file of 12KB or more enter regardless of thread depth. 394 qualified; the top 200 by depth score were taken. Bias is stated: 26 large, 37 mid, 87 small, 9 micro.

## Tests
Seven machine-readable: promoter holding 4-quarter change (FAIL <= -1.0pp), pledge (FAIL > 5%), dilution (FAIL if shares +20% and faster than PAT by 10pp), debtor days vs own 3-year average (FAIL > 1.35x and > 90 days), inventory days (FAIL > 1.35x and > 100 days), cash conversion (FAIL if 3y CFO/PAT < 0.5), last 4 quarters vs prior 4 (FAIL if PAT -20%).

Three not machine-readable at this scale: auditor identity and qualifications, related-party transactions, contingent liabilities. Never marked clean. A forum keyword hit makes them "manual check required" with the post date.

## Result (31 Dec 2026)
200 names, evidence classed in three parts (revision 2, 31 Dec 2026): 84 BAD (FAIL), 58 CLEAN (23 PASS + 35 PASS WITH FLAGS), 58 ABSENT (DATA-THIN - one or more tests not computable, own bucket, judged at the annual report in the dive).

Exclusions by red flag: promoter 31, cash conversion 31, quarterly decline 20, inventory 20, dilution 19, debtor 13.

## Files
- `data/screen-200.csv` - per name: every test value, hard fails, watch items, not-checked list, reason, source URL, shareholding quarter.
- `data/shortlist.csv` - 86 survivors ordered by valuation support among clean filings. Not an expected-return ranking; that is the dive stage's output.
- `data/universe-200-depth.csv` - the universe with depth evidence per name.
- `report/Screen_report_2026-12-31.pdf` - the two-page write-up.
- `scripts/` - the pipeline: depth scoring, filings fetch, screen build, shortlist ordering, annual-report text extraction for the dives.
- `MANIFEST.csv` - every file with size and hash.

## Method notes
Prices and multiples at the 31 Dec 2026 close. Filings summaries retrieved 31 December 2026. A missing filing is never a pass. No verdict rests on the forum alone: forum scans can add a flag, never clear one.

## Revision history
- 2026-12-31 rev1: first screen, 200 names, single NOT JUDGEABLE bucket.
- 2026-12-31 rev2: evidence split into clean / absent / bad; DATA-THIN is its own bucket and is not ranked below judged names for thin history; metrics that cannot be computed are stated with their reason, never scored zero.
