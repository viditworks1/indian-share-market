# Extended universe: 200 to 348

**Research as of 31 December 2026.** Written 31 Dec 2026. Revision 1.

## What changed

The screen was built on the top 200 names of a depth-scored universe. That cut was a research-depth cut, not a quality cut, and it had become the binding limit on what got looked at. The universe is now every company that qualifies on the depth rule.

## The arithmetic

| Step | Count |
|---|---|
| Rows in the depth-scored file | 394 |
| Already screened (the top 200) | 200 |
| Tail rows, 201 to 394 | 194 |
| Tail rows that resolve to a listed company | 187 |
| Tail rows that are not a company | 7 |
| Of the 187, duplicate threads for a company already in the top 200 | 39 |
| **Genuinely new companies added** | **148** |
| **Universe after deduplication** | **348** |

The 39 duplicates are the same company with a second forum thread, for example Genus Power, Affle 3i, Rain Industries, Great Eastern Shipping, Data Patterns, IDFC First Bank, Five Star Business Finance. They are counted once.

Of the 7 that are not a company: six are thread-level topics rather than stocks (a BESS and solar/RTC thread, a logistics-sector thread, a sugar-cycle thread, an Atma Nirbhar Bharat policy thread, a deep-value portfolio thread, a nuclear-energy thread) and one is International Gemmological Institute, which is a listed company whose exchange lookup has not landed yet. The six topic threads are excluded with this stated reason, not dropped silently.

## Screen results across 348

The same seven automated tests, unchanged: promoter holding four-quarter change, pledge, dilution, debtor days, inventory days, cash conversion, last four quarters against the prior four.

| Verdict | Top 200 | New 148 | Total |
|---|---|---|---|
| FAIL | 76 | 56 | 132 |
| DATA-THIN | 63 | 51 | 114 |
| PASS | 24 | 30 | 54 |
| PASS WITH FLAGS | 37 | 11 | 48 |
| **Total** | **200** | **148** | **348** |

The top 200 counts are reproduced exactly from the published screen (76 / 63 / 24 / 37), so the extension did not move any existing verdict. That check matters: the new names were fetched through a different path, and mixing the two data sources without pinning the original rows had briefly shifted three of the 200. The original rows are now pinned to their original data.

## What the numbers do and do not say

The tail passes the ratio screen at 30 of 148, against 24 of 200 in the top 200. Read alone that looks like the tail is better. It is not evidence of that. The ratio screen is the cheap filter, and the dives are what decide: of the last three names dived, two were killed by disclosure gates (an auditor who resigned mid-term, a promoter holding 4.6% of his own company) that no ratio test can see. The tail is thinner on research depth, which is exactly the ground on which those gates get found.

So the own count is expected to stay small, and to stay a smaller share of 348 than it was of 200. The number of names in this document is not a count of opportunities.

## Still open

- International Gemmological Institute: resolve the listing, then screen.
- 49 of the 348 have no filings summary at all from the source, mostly SME-listed names whose codes the source does not carry. They are DATA-THIN pending an exchange-filing route, which is the same unfinished work as before, not a new blocker.
- The 41 new names that pass the ratio screen or pass with flags need the disclosure pass (auditor opinion and continuity, related-party transactions, contingent liabilities) before they can be ranked against the 28 names already dived.
- The ranking is to be recomputed over all 348 rather than the 200.
