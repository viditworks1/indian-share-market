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

## Revision 4, 1 January 2027: the universe extended to 348, and the dives

The 200 was a depth-score cut, not a quality cut, and it had become the binding limit on what got looked at. The universe is now every company that qualifies on the depth rule: 394 depth-scored forum threads, 39 duplicate threads for companies already counted collapsed, six sector and portfolio threads excluded with their reason stated, one company unresolved. **348 companies.** The 200 already screened reproduce their published counts exactly (76 FAIL, 63 DATA-THIN, 24 PASS, 37 PASS WITH FLAGS), so the extension moved no existing verdict.

Across all 348: **132 FAIL, 114 DATA-THIN, 54 PASS, 48 PASS WITH FLAGS.** The full screen is `data/Screen_394.csv`, the universe with the in-200 flag is `data/universe-348.csv`.

**48 of the 348 have been dived**, across 12 batches, each starting from the prior repo research, verified independently, ending in a weighted base-case expected return and one of three calls. **Five are owns:** BCL Industries 1.44x, Websol 1.41x, Transrail Lighting 1.41x, DDev Plastiks 1.39x, BLS International 1.34x. All five are small caps, each sized 1-2% of the equity book, each with the price at which it stops being an own.

The deliverable is `FINAL_RANKED_348_2027-01-01.md`: every one of the 348 rows carries either a verdict or a stated, sourced reason it cannot have one yet.

New files:
- `FINAL_RANKED_348_2027-01-01.md` - the ranked list, five parts.
- `RANKED_STATUS_348_2027-01-01.md` - the working status document this replaced.
- `RANKED_DIVES_2026-12-31.md` - every dive batch with the weighted returns and the reasoning.
- `names/` - 48 per-company documents with the three-class evidence table, the scenarios and the open items.
- `PART2_NOTES_2027-01-01.md` - the related-party and contingent note reading for the small names that pass the screen but have not been dived.
- `NEW_NAMES_DISCLOSURE_PASS_2026-12-31.md` - the auditor-gate scan on the 85 screen-pass names.
- `EXTENDED_UNIVERSE_2026-12-31.md` - how 200 became 348, with the arithmetic.

### Revision 5, 1 January 2027: batches 13 and 14, the last of the coverage

Every name in the universe now has either a dive or a stated reason. Batch 13 dived the last 27 small names that clear both gates (`DIVES_BATCH13_2027-01-01.md`, with individual files for the six watches); batch 14 dived the last 39, all of which are above Rs 10,000 Cr and are therefore excluded on size arithmetic rather than deferred (`DIVES_BATCH14_2027-01-01.md`).

**75 names dived. Five owns. 348 of 348 rows carry a verdict or a stated reason.** The deliverable's four parts reconcile exactly: 75 dived, 39 excluded on size, 132 failed with their reason, 102 data-thin with the missing series named.

### Revision 6, 1 January 2027: every name priced and tickered, and one ordered list

He asked on 1 January for the ticker and the current price of every remaining name, and then for one consolidated ranking of what to invest in.

**All 348 are priced.** 329 carry their NSE symbol, 19 carry a BSE symbol because the stock is BSE-only (mostly SME listings), and two (Dr Agarwal's Eye Hospital, Sunlite) carry the symbol their source page uses. Every row carries the price date next to the price, so a later re-check knows what it is comparing against: 336 rows are 1 January 2027, ten are 30 or 31 December 2026 where the last print is older, and two are a company page's last-traded price stamped with the read date. 346 prices come from the exchange feed behind Yahoo Finance's chart endpoint, two from the screener.in company page.

Cross-check against the December screener scrape: 268 names carry both prices, and 239 of the 268 agree to within 3%. The 29 that differ are names that moved between the two reads; the largest gaps are ordinary small-cap December-to-January movement, not mapping errors.

**One ordered list of what to invest in:** `INVEST_RANKING_2027-01-01.md`. Eighteen names are investable today, best first, each with ticker, price, price date, weighted expected return and one reason it ranks where it does; then the eight names that fail on valuation today but carry a dated, contracted step-change, each with the annual-report page behind it.

New files:
- `PRICES_2027-01-01.md` - the price and ticker register for all 348, in the deliverable's order.
- `data/prices-2027-01-01.csv` - the same register, machine-readable.
- `INVEST_RANKING_2027-01-01.md` - the consolidated buy list and the anticipation watchlist.

Corrections in this revision, stated rather than silently fixed: the Transrail order book is Rs 14,551 Cr at 2.0x revenue per the FY25 annual report p16, not the Rs 15,915 Cr written in Revision 1; the deliverable's prose counts are now the table counts (75 dived, 39 size-excluded, 132 fails, 102 data-thin, which is 348); and KMC Speciality Hospital, dived in batch 13 and dropped from the tables, is now row 75 of Part 1 as a dive without a return estimate.

### Revision 7, 1 January 2027: one recommendation instead of two lists

He asked for a single final recommendation rather than two ranked lists. `INVEST_RANKING_2027-01-01.md` is now revision 2: **eight buys, equal weight, no single name above 15% of the equity allocation** - BCL Industries, Websol, Transrail Lighting, DDev Plastiks, BLS International, IRM Energy, Valiant Organics, Mayur Uniquoters.

Below them sit the other ten of the previous eighteen as a tail he adds only if he wants more names, in ranked order and each with the reason it is not one of the eight; SAMHI leads that tail at 1.53x, cut because 8.0x reported earnings is about 21x on the deferred-tax credit with net debt near 3x EBITDA. The eight anticipation names sit below that as an explicit watch list, not a recommendation.

Two things are deliberately absent rather than estimated: stops for IRM Energy, Valiant Organics and Mayur Uniquoters, because none was computed for those three, and any price target for any name. Five of the eight carry the stop computed with their dive. Nothing from revision 1 was deleted; the eighteen-name ordering survives as the tail.

### Revision 8, 1 January 2027: the growth sleeve, built separately

He pushed back that the ranked list is value-biased, and the pushback is right: a weighted multiple with the capital-loss case at full weight kills growth names on price. `GROWTH_SLEEVE_2027-01-01.md` is a second, separate construction on the same 348 - **bull 40%, base 40%, loss 20%, over three years, no re-rating assumed, ranked on incremental return on capital and reinvestment runway, with valuation as a veto only** (a name is vetoed when the construction cannot clear 1.0x, not when the multiple looks high).

199 of the 348 have the annual profit and capital series the construction needs; 30 do not and are recorded as unrated rather than failed. Nine names carry both a high incremental return and a dated, page-cited reinvestment fact: Waaree Renewable, Jeena Sikho, Privi Speciality, HBL Engineering, Manorama, Va Tech Wabag, Shaily Engineering, TD Power and Transrail. Eight more score as well but are capped by size, and nine score well with the reinvestment evidence not in hand and are named as such with what is missing.

The document states the risk difference plainly rather than implying this is the safer sleeve: the loss case here is a 55-80% loss, against 40-50% in the value list, because a growth name that stops growing loses the earnings and the multiple. No stops and no price targets are given for this sleeve, because none was computed for it.

### Revision 9, 1 January 2027: the watch list moves from prices to multiples

He asked for the watch levels to be held on multiples rather than rupee prices, because earnings move every quarter and a rupee level goes stale the moment results land. `MULTIPLE_WATCHLIST_2027-01-01.md` covers all twenty-six names - the eight buys, the ten-name tail and the eight anticipation names - with today's P/E and EV/EBITDA, the entry multiple at which the three-year case clears 1.3x, the exit multiple that replaces the rupee stop for the five that had one, and the rupee equivalent labelled as today's only.

The arithmetic is stated so it can be re-derived: **entry multiple = today's multiple x W / 1.3** and **exit multiple = today's multiple x W**, because every scenario scales the outcome inversely with the price paid. The five rupee stops read as 9.1x (BCL), 11.0x (Websol), 16.9x (Transrail), 14.2x (DDev) and 19.8x (BLS). Capacit'e and Walchandnagar get no entry multiple and the document says why: an unresolved audit gate is not a price question, and Walchandnagar has no usable earnings series to build a multiple from.

The document also records where the two constructions visibly disagree: on the growth case Va Tech Wabag, Genus Power, Acutaas and Azad already clear 1.3x at today's prices, and the value construction rejects all four. Both are assumptions about the same future and the document says so rather than picking one silently.

**Re-test cadence set to the results season, not the calendar month:** a scheduled wake on the 14th of January, April, July and October at 18:00 IST that recomputes trailing earnings and EBITDA, restates the rupee equivalents, and reports only the names that crossed an entry or exit multiple.

### Revision 10, 1 January 2027: the shortlist as a PDF

`report/shortlist_26_companies_2027-01-01.pdf`, ten pages, built from the documents in this folder by `scripts/build_shortlist_pdf.py`. Front page: the eight buys with price, weighted return, entry multiple and exit multiple, plus the index of the ten in the tail and the eight on watch. Then a card per name - what the business does, the four numbers that decide it, what carries the case with its annual-report page, what breaks it, and the documents the figures come from - ordered buys, tail, watch. Last page: what is not known, including the 56 names with no annual report, the two with no entry multiple, the three with no exit multiple, and the IGI and Waaree Renewable open questions.

Every figure is parsed from `INVEST_RANKING_2027-01-01.md`, `MULTIPLE_WATCHLIST_2027-01-01.md`, `GROWTH_SLEEVE_2027-01-01.md` and `FINAL_RANKED_348_2027-01-01.md`, so the PDF cannot drift from them without the script changing. Rendered pages were inspected one by one before it was called done.

### Revision 11, 1 January 2027: the PDF's prose reconciled to its computed strip

A defect caught on review: the BCL card's prose said "trading at 6.7x" while the computed strip said 6.3x, because the prose was quoted from a document written at a different date. Every card and every row of the front-page index was then checked against the strip. Eight prose multiples were replaced with the computed value (BCL 6.7x to 6.3x, Transrail 12.1x to 12.0x, BLS 15-16x to 14.8x, IRM 10x to 10.2x, Valiant 12x to 12.2x, Mayur 13.2x to 13.1x, 3B Blackbio 18.5x to 18.3x, 20 Microns 8.5x to 8.6x, Waaree Renewable 12.2x to 13.5x, Aries 10.5x to 10.3x, Dhabriya 15x to 15.1x, Sanghvi 14.6x to 14.9x, Waaree Energies 13.5x to 14.1x, Arrow 14.3x to 14.4x, Azad 120x to 119.2x, Va Tech 27.1x to 27.3x, Himadri 33.5x to 33.3x, Aarti 26.2x to 26.8x, Acutaas 79.3x to 80.5x). Two business lines carried a multiple inside them and were corrected the same way.

Two places keep a different number on purpose, and say why on the card: SAMHI, where 6.6x on trailing four-quarter profit is stated alongside the 8.0x reported figure and the roughly 21x on core earnings once the deferred-tax credit is stripped; and Walchandnagar, where the source's 119.4x is shown while the card states that no entry multiple is computed because the annual series is missing. Every other multiple in the document is a different fact (price to book, cash conversion, order book cover, peer multiples) and is labelled as such.

### Revision 12, 1 January 2027: one framework, one list

He objected, correctly, that a value list, a growth sleeve and a watch list is a pile rather than a decision. `CONSOLIDATED_FRAMEWORK_2027-01-01.md` applies one framework to all thirty-two names and ranks them on one scale.

The framework is not new: it is `projects/valuepickr-open-screen/scripts/MASTER_SCORE_METHODOLOGY.md`, built on 5 September 2026 from a study of Jhunjhunwala, Kedia, Pabrai, Akre, Terry Smith, Mukherjea, Nick Sleep, Lynch, Porinju, Basant Maheshwari and Li Lu, and it maps each of their mechanisms to a score or names the gap. Its five components are used here - business quality 25, reinvestment 20, price against expectation 25, consistency 15, asymmetry 15 - with the one gap that methodology itself flagged (Akre's third leg, the reinvestment machine) now filled from the growth work in this folder. Integrity is a multiplier, not a component, because a crooked promoter is a different question rather than a low score.

Result: eleven owns, ten waits, eleven passes, out of the thirty-two names the exercise produced. The list changes three earlier answers and says so: BCL Industries is not a buy on this framework (25th of 32, quality 45, consistency 0), Va Tech Wabag is (3rd, where the value list called it a watch), and SAMHI is 28th despite the highest weighted return in the value construction. Transrail appears once.

The consolidated list is also a PDF: `report/one_list_32_names_2027-01-01.pdf`, twelve pages, built by `scripts/build_consolidated_pdf.py` from `CONSOLIDATED_FRAMEWORK_2027-01-01.md` and the frame data. Page one is the framework - the five components, their weights, whose mechanism each comes from, how each is measured, the integrity multiplier and the verdict rules. Page two is all thirty-two names on one table. Then a card per name carrying its six component scores, the gate, price and multiple, the line that decides it and what breaks it. The last page is the honest bottom: what the framework cannot see, the four names it flatters, and the three earlier answers it changes.
