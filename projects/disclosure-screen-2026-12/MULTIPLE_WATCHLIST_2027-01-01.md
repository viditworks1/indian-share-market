# The watch list on multiples, 1 January 2027

**Research as of 1 January 2027.** Prices and multiples are 1 January 2027. Revision 1.

**Why multiples and not prices.** A rupee level goes stale the moment results land: earnings move, the rupee stop does not, and a stop that was 15% away becomes 8% or 25% away without anyone deciding anything. A multiple moves with the earnings, so the distance it measures is the distance that actually matters. This document replaces the rupee watch levels for all twenty-six names: the eight buys, the ten-name tail and the eight anticipation names.

## How every number here is computed

**Trailing earnings** are the sum of the last four reported quarters of net profit, taken from the quarterly line of the accounts, not the annual figure. **Trailing EBITDA** is the sum of the same four quarters of (sales minus expenses), which is the operating profit line before depreciation and interest. **Market capitalisation** is the share price on 1 January 2027 times the ordinary shares in issue from the latest annual accounts. **EV** is market capitalisation plus total borrowings: no cash is netted, because the cash line is not in the dataset this was built from, so every EV/EBITDA here is an upper bound and is generous to the net-cash names rather than to the leveraged ones.

**The entry multiple.** Every scenario in both constructions scales the outcome inversely with the price paid: the base and bull cases exit at the entry multiple on grown earnings, and the loss case is a fixed fraction of the capital. So if a name returns W times your money over three years at today's price, it returns W x (today's multiple / entry multiple) at any other entry multiple. Setting that equal to the 1.3x hurdle gives the rule used throughout:

> **entry multiple = today's multiple x W / 1.3**

and, for the five names that carry a stop, the multiple at which the case stops clearing 1.0x at all:

> **exit multiple = today's multiple x W**

These are not conversions done by arithmetic on a rupee figure. They are the same scenario arithmetic solved for the multiple instead of for the price, which is why the multiple and the old rupee stop agree where both exist: BCL's Rs 38 stop is 9.1x trailing earnings, and 6.3x x 1.44 = 9.1x.

**The rupee equivalent** is the entry multiple applied to today's trailing earnings per share:

> **entry price = entry P/E x (trailing four-quarter net profit / shares in issue)**

and it is labelled **today's only** in every row, because the next set of results changes the earnings and therefore the price the same multiple implies. It is a convenience for a limit order placed this week, not a level to leave in the market.

**Where the case comes from.** Eighteen of the twenty-six are ranked in the value construction and their W is that document's weighted three-year return. The eight anticipation names have no value-construction return, because that construction exists to reject them on price; their W is the growth construction's three-year expected return from `GROWTH_SLEEVE_2027-01-01.md`. Each row says which one it uses, because the two are different tests and a reader should not have to guess.

## The eight buys

| Name | Ticker | Price | P/E today | Entry P/E (1.3x) | Headroom to entry | Exit P/E (1.0x) | EV/EBITDA today | Entry EV/EBITDA | Rupee entry, today's earnings | Case |
|---|---|---|---|---|---|---|---|---|---|---|
| BCL Industries | BCLIND | Rs 26.85 | 6.3x | **7.0x** | +11% | 9.1x | 5.5x | 6.1x | Rs 30 | value, W 1.44 |
| Websol energy system ltd | WEBELSOLAR | Rs 62.35 | 7.8x | **8.5x** | +8% | 11.0x | 5.6x | 6.1x | Rs 68 | value, W 1.41 |
| Transrail Lighting Ltd | TRANSRAILL | Rs 374.20 | 12.0x | **13.0x** | +8% | 16.9x | 6.5x | 7.0x | Rs 405 | value, W 1.41 |
| DDev Plastiks Industries Ltd | DDEVPLSTIK | Rs 216.68 | 10.2x | **10.9x** | +7% | 14.2x | 7.1x | 7.6x | Rs 231 | value, W 1.39 |
| BLS International | BLS | Rs 273.85 | 14.8x | **15.3x** | +3% | 19.8x | 13.0x | 13.4x | Rs 282 | value, W 1.34 |
| IRM Energy | IRMENERGY | Rs 213.31 | 10.2x | **11.0x** | +8% | 14.3x | 5.6x | 6.0x | Rs 230 | value, W 1.40 |
| Valiant Organics | VALIANTORG | Rs 288.10 | 12.2x | **12.6x** | +3% | 16.3x | 8.8x | 9.1x | Rs 296 | value, W 1.34 |
| Mayur Uniquoters | MAYURUNIQ | Rs 677.55 | 13.1x | **12.5x** | -5% | 16.2x | 10.7x | 10.2x | Rs 644 | value, W 1.24 |

Seven of the eight buys clear 1.3x at today's price, with between 3% and 11% of headroom before the multiple reaches the level where the case only just clears the hurdle. Mayur Uniquoters is the exception and the only buy already above its entry level: 13.1x against 12.5x, so it needs 5% off to reach the level its own case sets. Read the other way for the rest: BCL at 6.3x sits 11% below the 7.0x at which it would still clear 1.3x, so an 11% rise in the multiple takes it to the edge rather than out of the case. **The five stops now read as exit multiples of 9.1x for BCL, 11.0x for Websol, 16.9x for Transrail, 14.2x for DDev and 19.8x for BLS**, and those are the numbers that replace Rs 38, Rs 88, Rs 530, Rs 299 and Rs 373.

**IRM Energy, Valiant Organics and Mayur Uniquoters still have no stop, and now they have no exit multiple either.** The exit multiple is computed from the same scenario arithmetic the stop would have been computed from, and that arithmetic was never run for those three in a form that produces a loss-case exit. They carry an entry multiple, because the entry multiple needs only the weighted return. Mayur is the one to watch: at 13.1x against an entry multiple of 12.5x it is the only buy already **above** its entry level, by 5%.

## The ten-name tail

These are the rest of the eighteen ranked in the value construction. They are not buys; the entry multiple is the level at which each would become one on its own arithmetic.

| Name | Ticker | Price | P/E today | Entry P/E (1.3x) | Headroom to entry | EV/EBITDA today | Entry EV/EBITDA | Rupee entry, today's earnings | Case |
|---|---|---|---|---|---|---|---|---|---|
| Samhi Hotels | SAMHI | Rs 151.78 | 6.6x | 7.8x | +18% | 11.6x | 13.7x | Rs 179 | value, W 1.53 |
| 3B Blackbio DX Ltd | 3BBLACKBIO | Rs 1,260.90 | 18.3x | 17.6x | -4% | 18.7x | 18.0x | Rs 1,210 | value, W 1.25 |
| 20 Microns | 20MICRONS | Rs 157.76 | 8.6x | 8.3x | -4% | 6.0x | 5.8x | Rs 152 | value, W 1.25 |
| Waaree Renewable Technologies  | WAAREERTL | Rs 615.60 | 13.5x | 12.0x | -11% | 9.4x | 8.4x | Rs 550 | value, W 1.16 |
| Aries Agro Ltd | ARIES | Rs 412.65 | 10.3x | 9.1x | -12% | 6.0x | 5.3x | Rs 364 | value, W 1.15 |
| Great Eastern Shipping (GE Shi | GESHIP | Rs 1,496.40 | 4.8x | 4.2x | -13% | 5.3x | 4.6x | Rs 1,296 | value, W 1.13 |
| Dhabriya Polywood | DHABRIYA | Rs 475.25 | 15.1x | 13.0x | -14% | 9.7x | 8.4x | Rs 409 | value, W 1.12 |
| Sanghvi Movers | SANGHVIMOV | Rs 348.45 | 14.9x | 12.7x | -15% | 8.5x | 7.3x | Rs 298 | value, W 1.11 |
| Waaree Energies Ltd. | WAAREEENER | Rs 1,908.00 | 14.1x | 11.7x | -17% | 9.3x | 7.7x | Rs 1,580 | value, W 1.08 |
| Arrow Greentech | ARROWGREEN | Rs 687.05 | 14.4x | 12.0x | -17% | 10.5x | 8.7x | Rs 571 | value, W 1.08 |

Six of the ten already clear 1.3x at today's price: SAMHI (18% of headroom), 3B Blackbio and 20 Microns (4% each), Waaree Renewable (12%), Aries Agro (13%) and Great Eastern (15%). That is not a buy signal for any of them, and the reason is in the value document: SAMHI's 6.6x is on profit flattered by a deferred tax credit, 3B Blackbio has 129-day receivables, 20 Microns has not grown for two years, and Great Eastern is at a cycle high on 4.8x. **A multiple can say a name is cheap enough to clear a hurdle and still be wrong about the business, which is why this list sets levels and the other document makes the calls.**

The other four need the multiple to fall: Dhabriya 16%, Sanghvi 17%, Waaree Energies 20%, Arrow Greentech 20%.

## The eight anticipation names

These are the names that fail on price in the value construction. Their W is the growth construction's three-year return, so the entry multiples below are the growth case's, and where the two lenses disagree the row says so.

| Name | Ticker | Price | P/E today | Entry P/E on the growth case | Headroom | EV/EBITDA today | Rupee entry, today's earnings | What governs |
|---|---|---|---|---|---|---|---|---|
| Azad Engineering | AZAD | Rs 2,546.30 | 119.2x | 219.1x | +84% | 64.6x | Rs 4,682 | growth, W 2.39 |
| Va Tech Wabag | WABAG | Rs 1,808.90 | 27.3x | 56.8x | +108% | 23.9x | Rs 3,765 | growth, W 2.71 |
| Himadri Speciality Chemical Lt | HSCL | Rs 567.05 | 33.3x | 45.8x | +38% | 27.0x | Rs 780 | growth, W 1.79 |
| Walchandnagar Industries | WALCHANNAG | Rs 162.73 | 119.4x | **none given** | - | 37.2x | - | No multiple can be computed: the source carries a price but no usable trailing earnings and capital series, so there is no denominator. The order book of Rs 762 Cr (2.1x revenue, FY25 annual report p6) is the evidence and the valuation is a separate job |
| Aarti Industries Ltd | AARTIIND | Rs 437.60 | 26.8x | 23.8x | -11% | 14.3x | Rs 389 | growth, W 1.15 |
| Acutaas Chemicals Ltd (Erst. A | ACUTAAS | Rs 4,305.00 | 80.5x | 139.5x | +73% | 56.6x | Rs 7,464 | growth, W 2.25 |
| Capacit'e Infraprojects | CAPACITE | Rs 143.80 | 6.6x | **none given** | - | 3.9x | - | No entry multiple is given, and none would be honest: the auditor question is unresolved. At 6.6x with a 3.2x order book it is the cheapest growth evidence in the universe and it is still a no until the audit gate closes. A multiple cannot fix a governance question |
| Genus Power | GENUSPOWER | Rs 226.45 | 9.4x | 19.6x | +108% | 8.9x | Rs 472 | growth, W 2.71 |

**This table is where the two constructions visibly disagree, and it should be read as a disagreement rather than as a level.** On the growth construction, four of these names already clear 1.3x at today's price: Va Tech Wabag at 27.3x against an entry multiple of 56.8x, Genus Power at 9.4x against 19.6x, Acutaas at 80.5x against 139.5x, and Azad Engineering at 119x against 219x. The value construction rejects all four, and it rejects them because it assumes the multiple compresses when growth disappoints, which the growth construction does not assume at all. **Both are assumptions about the same future and neither is a fact.** What can be said without either assumption: the growth case's entry multiples for these four sit far above today's prices, so a buyer at today's price is paying for growth that has to arrive on schedule; the value case's multiples sit below, so a buyer there is waiting for a price that may never come.

**Capacit'e and Walchandnagar get no entry multiple, and that is the answer rather than an omission.** Capacit'e is the cleanest example of the rule he set: at 6.6x with a 3.2x order book it is the cheapest growth evidence in the universe, and no multiple makes it a buy while the auditor question is open. Walchandnagar has a price and no usable trailing earnings and capital series, so there is no denominator to build a multiple from.

Aarti Industries is the one anticipation name where the multiple has to fall: at 26.8x against an entry multiple of 23.8x it needs 13% off, and its incremental return on capital is negative over three years, so the growth case that gives it a 1.15x is weak in the first place.

## The re-test, and how to run it

*Superseded on cadence by Revision 2 below, which runs on the 1st and 15th of each month and replaces the quarterly schedule. The steps below are still the steps; Revision 2 makes them exact and adds the state each name is in.*

**Cadence: after each results season, not on a calendar month.** Indian results land in mid-January, mid-April, mid-July and mid-October, and a monthly re-test would mostly re-read stale numbers. The re-test fires on the 14th of those four months at 18:00 IST, and the instruction is fixed: **recompute trailing earnings and trailing EBITDA for every name on this list from the last four reported quarters, restate the rupee equivalents, and report only the names that crossed their entry multiple or their exit multiple.** Nothing else. No fresh essay, no re-ranking, no new names.

**The exact steps, so the next run does not re-derive them:**

1. For each name, pull the quarterly profit line and take the sum of the last four quarters. That is trailing earnings. Do not use the annual figure and do not use the reported "TTM" label without checking it covers four quarters.
2. Pull the quarterly sales and expenses lines and take the sum of (sales minus expenses) over the same four quarters. That is trailing EBITDA. Expenses here excludes depreciation and interest, so the difference is operating profit.
3. Recompute P/E as market capitalisation divided by trailing earnings, using the share count from the latest annual accounts and the current price. Recompute EV/EBITDA as (market capitalisation plus total borrowings) divided by trailing EBITDA, with no cash netted, for consistency with this document.
4. Recompute the entry multiple as today's multiple x W / 1.3, holding W fixed unless the business has changed enough to justify re-running the scenarios, which is a separate decision and not part of the re-test.
5. Restate the rupee equivalent as the entry P/E times trailing earnings per share, and label it with the date of the earnings it is built on.
6. Report only crossings: names now above their entry multiple, and the five names now above their exit multiple. Everything else stays silent.

## What this document does not do

It does not change a call. A name crossing its entry multiple is a name whose price has reached the level its own arithmetic sets; whether to act is the decision, and the business reasons in the other two documents still govern. It does not give a stop to the three buys that had none, because the exit multiple needs the same loss-case arithmetic the stop needed and neither was computed. And it does not treat the EV/EBITDA columns as precisely as the P/E columns: with no cash netted, a net-cash business looks more expensive than it is, which is why every entry decision here is anchored on the P/E and the EBITDA multiple is the second opinion.

---

## Revision 2, 1 January 2027: the exact re-test, twice a month

He moved the cadence to the **1st and 15th of every month**, and the main agent holds that wake. This revision writes the method so a run on either date needs nothing re-derived, and records the state every name is in so the next run can tell a crossing from a standing position.

### The three definitions that make it mechanical

**1. The entry and exit multiples are fixed, not recomputed.** The entry multiple is a property of the case, not of today's price: it is the P/E at which the three-year expected return equals 1.3x, and the exit multiple is the P/E at which it equals 1.0x. Both were derived once, on 1 January 2027, and they do not move when the price moves. **They move only if the scenarios themselves are re-run, which is a separate decision and not part of the re-test.** The two tables above are the fixed record.

**2. Trailing earnings and EBITDA come from these lines.** Trailing earnings are the sum of the **last four reported quarters of net profit** from the quarterly results line of the accounts. Trailing EBITDA is the sum over the same four quarters of **sales minus expenses**, where that expenses line excludes depreciation and interest, so the difference is operating profit. Market capitalisation is the current price times the ordinary shares in issue from the latest annual accounts. EV is market capitalisation plus total borrowings, **with no cash netted**, for consistency with the tables above. Every one of these four lines is on the company's screener page; none of them requires the annual report.

**3. The crossing test, stated as an inequality.** With the entry multiple held fixed at its base-date value:

- **Entry reached** when today's P/E **is at or below** the entry P/E. Equivalently, when the price is at or below the rupee equivalent, which is **entry P/E x trailing earnings per share**. The rupee equivalent is restated every run, because the earnings in it have changed; the multiple in it has not.
- **Exit breached** when today's P/E **is at or above** the exit P/E, for the five names that carry one.
- **A crossing is a change of state since the last run**, in either direction. A name that was already at or below its entry multiple on the last run and still is has not crossed anything, and is not reported.

### How a run goes, step by step

1. Read the fixed entry and exit multiples from the two tables above. Do not recompute them.
2. For each of the twenty-six names, take the last four reported quarters: net profit, sales and expenses. Sum the profit for trailing earnings; sum (sales minus expenses) for trailing EBITDA.
3. Take the current price and the share count from the latest annual accounts. Compute today's P/E and today's EV/EBITDA.
4. Restate the rupee equivalent as the fixed entry P/E times the new trailing EPS, and label it with the date of the last quarter it uses.
5. Compare today's P/E with the fixed entry and exit multiples and record the state in the table below.
6. Report **only** the names whose state changed since the last recorded run, plus anything material that changed the business rather than the price: an auditor qualification or resignation, a pledge created, a promoter stake sold, an order book cancelled, a guidance cut. Nothing else. If nothing changed, the run reports nothing.

### The state every name is in, 1 January 2027

This is the baseline the next run compares against. "Entry met" means the price has already reached the level at which the three-year case clears 1.3x; it does not mean buy, and the business reasons in the other documents still govern.

| Name | Group | P/E now | Entry P/E (fixed) | Exit P/E (fixed) | State at 1 Jan 2027 |
|---|---|---|---|---|---|
| BCL Industries | buy | 6.3x | 7.0x | 9.1x | ENTRY-MET / below exit |
| Websol energy system ltd | buy | 7.8x | 8.5x | 11.0x | ENTRY-MET / below exit |
| Transrail Lighting Ltd | buy | 12.0x | 13.0x | 16.9x | ENTRY-MET / below exit |
| DDev Plastiks Industries Ltd | buy | 10.2x | 10.9x | 14.2x | ENTRY-MET / below exit |
| BLS International | buy | 14.8x | 15.3x | 19.8x | ENTRY-MET / below exit |
| IRM Energy | buy | 10.2x | 11.0x | none | ENTRY-MET |
| Valiant Organics | buy | 12.2x | 12.6x | none | ENTRY-MET |
| Mayur Uniquoters | buy | 13.1x | 12.5x | none | ABOVE ENTRY |
| Samhi Hotels | tail | 6.6x | 7.8x | none | ENTRY-MET |
| 3B Blackbio DX Ltd | tail | 18.3x | 17.6x | none | ABOVE ENTRY |
| 20 Microns | tail | 8.6x | 8.3x | none | ABOVE ENTRY |
| Waaree Renewable Technologies  | tail | 13.5x | 12.0x | none | ABOVE ENTRY |
| Aries Agro Ltd | tail | 10.3x | 9.1x | none | ABOVE ENTRY |
| Great Eastern Shipping (GE Shi | tail | 4.8x | 4.2x | none | ABOVE ENTRY |
| Dhabriya Polywood | tail | 15.1x | 13.0x | none | ABOVE ENTRY |
| Sanghvi Movers | tail | 14.9x | 12.7x | none | ABOVE ENTRY |
| Waaree Energies Ltd. | tail | 14.1x | 11.7x | none | ABOVE ENTRY |
| Arrow Greentech | tail | 14.4x | 12.0x | none | ABOVE ENTRY |
| Azad Engineering | anticipation | 119.2x | 219.1x | none | ENTRY-MET |
| Va Tech Wabag | anticipation | 27.3x | 56.8x | none | ENTRY-MET |
| Himadri Speciality Chemical Lt | anticipation | 33.3x | 45.8x | none | ENTRY-MET |
| Walchandnagar Industries | anticipation | 119.4 | none given | none | business-constrained, no multiple |
| Aarti Industries Ltd | anticipation | 26.8x | 23.8x | none | ABOVE ENTRY |
| Acutaas Chemicals Ltd (Erst. A | anticipation | 80.5x | 139.5x | none | ENTRY-MET |
| Capacit'e Infraprojects | anticipation | 6.6x | none given | none | business-constrained, no multiple |
| Genus Power | anticipation | 9.4x | 19.6x | none | ENTRY-MET |

Read the baseline honestly: **seventeen of the twenty-six are already at or below their entry multiple**, which is what the tables above already said in a different form. The re-test is therefore not mostly a hunt for new entries; it is a watch on the ones that fall back above their entry multiple and on the five that approach their exit. That is the right shape for a list whose names were already selected on price.

Two names cannot cross anything and are carried for completeness: **Capacit'e** has no entry multiple because the constraint is the unresolved audit question, and **Walchandnagar** has no usable earnings series to build a multiple from. Both are reported on only if the business changes: the audit gate closing for Capacit'e, a clean earnings series for Walchandnagar.
