# How to check and explain the argument

Read this alongside [D3](../../deliverables/03-visualization/index.html), [D2](../../deliverables/02-technical-report/D2.pdf) and the [evidence register](../../results/evidence/claims.csv). The claims concern recorded orbits. A band can have few midpoints yet intersect many paths.

## Start with the diagram

Cover the midpoint of C in the [opening example](../../deliverables/03-visualization/review/band.png). Its highest point is 740 km, so it reaches the gold interval. Uncover the dot at 670 km. A histogram puts this same orbit in the 600–700 km bin. The 2,019 extra paths in the catalogue comparison are the ones a midpoint count leaves out. Their midpoints can be on either side of the band.

## Try three readings of one band

Use 700–900 km. The denominator stays at **9,825 debris records**. Let p and a denote the low and high altitudes and m their arithmetic mean. A lower edge belongs to the band and the upper one belongs to the next band.

| Question | Test | Count | Share |
| --- | --- | ---: | ---: |
| Does the whole path stay inside? | p ≥ 700 and a < 900 | 2,662 | 27.1% |
| Is the midpoint inside? | 700 ≤ m < 900 | 4,669 | 47.5% |
| Does any part reach it? | p < 900 and a ≥ 700 | 6,688 | 68.1% |

A hypothetical 650–710 km orbit has a 680 km midpoint and counts only in the last row. A 650–850 km orbit qualifies for the last two. The three sets nest. Subtract adjacent counts to get 2,007 and 2,019 extra paths. Adding reach counts for adjacent bins could double count the same orbit.

**Why show both charts?** Midpoints put each record in one bin. The 25.6% debris peak covers 800–900 km alone. The 47.5% above covers two bins. Switching from dots to intervals reveals the hidden altitude range without changing the counts. Each of the 100 rows summarises about 1% of its population in midpoint order. The three medians can come from different objects. The count calculation uses paired endpoints at 10 km resolution and separately grouped midpoints. [E01–E11 and W01–W02](../../results/evidence/m3/contrasts.csv)

**Why can the model agree with midpoints?** Brief incursions contribute little time. Paths centred in the band can also spend time outside. The model averages each orbit's fraction of a period in the band with equal weight per record. Its 46.6% happens to be close to 47.5% for this band. That comparison says little about membership for one object. No position at a shared instant, spatial volume, encounter geometry or collision chance is estimated. D2 pp. 7 and 9 give the equation. [Recount](recount.py) checks it using swept area.

## Check the limits of the sample

- **Why 28,340?** In the 5 October 2026 SATCAT file, 34,907 Earth-orbit candidates meet the launch, decay, centre and orbit-type tests. Exclude 332 missing height pairs and 474 more with reported heights but a warning. Of 34,101 classified, 28,340 have apogee below 2,000 km, 2,483 touch or cross from below and 3,278 stay at or above. The strict convention aligns with the explorer. Including equality adds two. Counting any reach below adds all 2,483. Rocket bodies rise by 597 on a base of 992, yet 473 of those additions spend under 10% of a modelled period below the line. [Boundary](../../results/evidence/m3/boundary.csv)
- **Who is missing?** Exclusions affect 4.16% of US-coded candidates and 0.26% of others. Blank status clusters in older payloads. A complete-case radar analysis drops every 2020s candidate. Causes are uncertain. A catalogue also omits undetected material. [Coverage](../../results/evidence/coverage.csv) · [Exclusions](../../results/evidence/m3/exclusions.csv)
- **Why avoid a ranking?** The 1 May 2023 UCS list is dated. Its 7,551 distinct numbers all match, yet 55 distinct rows point to nonpayloads. After duplication, identity, type and date tests, 6,670 exact matches plus 507 one-day differences give 7,177 accepted links. The one-day allowance is a convention. Absence tells us nothing certain about inactivity. [Linkage](../../results/evidence/reconciliation.json)
- **What do the omissions test?** Omitting 11,148 names beginning with STARLINK- leaves 875 of 6,322 payloads at 400–500 km, down from 10,511 of 17,470. Removing launch group 1999-025 leaves 3,089 of 7,519 debris midpoints at 700–900 km. These comparisons change the denominators. Names, owner codes, launch associations and operator identities answer different questions. Neither omission estimates a causal effect. [Omission results](../../results/evidence/m3/contrasts.csv)
- **Why change the proposal?** All 3,531 records in the Fengyun 1C debris prefix check carry a 1999 launch date. The fragmentation occurred in 2007. Today's selection misses earlier decays too. The final chart compares **all-destination payload records by launch year**, including later decays, across two complete five-year windows (2,664 and 14,317). ESA instead reports populations at reference dates and period-weighted equivalents. Those curves cannot be interpreted as annual entry events. [History](../../results/evidence/m3/history.csv) · [ESA review](../../docs/project/esa-feasibility.md)

## Before signing off

Each student should be able to reproduce the band example, explain the limits of the model, and describe their own contribution accurately. D4 p. 8 records the supervisory checkpoints and AI assistance. Check the course's acceptable-use and disclosure rules, redistribution terms and submission arrangements. Treat the proposed reader task as future work.
