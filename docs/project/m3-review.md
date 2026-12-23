# How high is an orbit?

**M3 editorial recommendation · 12 December 2026**

An altitude chart can show where objects cluster and still hide how far they travel. Start with the narrow concentration of payloads. Then let the reader see what happens when each midpoint opens into an interval. End at 2,000 km, where the way we count an orbit changes the apparent mix of objects.

The strongest result is a contrast in the meaning of the marks. A midpoint describes many payloads surprisingly well. For debris, the typical distance between lowest and highest altitude is almost two 50 km bands. Yet when we account for how long each orbit spends in a broad band, its aggregate share can stay close to the midpoint estimate. That last qualification matters. A simple chart can work for one question and fail for the next.

[Methods and units](methodology.md) · [claim IDs](../../results/evidence/claims.csv) · [aggregate tables](../../results/evidence/m3/) · [ESA feasibility](esa-feasibility.md). All primary counts use the 5 October 2026 SATCAT snapshot. Read altitude bands as lower-inclusive, upper-exclusive. No model of collision probability or physical density is implied.

## Concept A · How high is an orbit?

![F01. In equal 100 km bands the highest payload share is 60.2% at 400–500 km. Debris peaks at 25.6% at 800–900 km. The grouped intervals show how far beyond their midpoints the paths extend.](../../results/evidence/m3/altitude.png)

**F01** uses profiles, ribbons and spans. For reproduction run `python -m src.research.discovery` and `python -m src.research.figures` after the core build. [Rendering code](../../src/research/figures.py). Data IDs E01, E02, E05–E10, E27.

**Proposed reading sequence**

1. Place the two distributions on the same altitude and percentage scales. Ask readers to locate the peaks. The comparison uses equal 100 km bins. The often-cited 47.5% for debris spans **two** bins and should never appear as an equal-width counterpart to 60.2%.
2. Keep the altitude axis fixed. Reveal the lower and upper points of each orbit using grouped intervals. Explain perigee and apogee in everyday terms. Mark a single 700–900 km selection across the chart. Show three counts with their question written out. How many stay inside? How many have their midpoint inside? How many ever reach it?
3. Explain the payload peak by testing one name prefix. Annotate how the profile changes when omitted. Show the largest debris launch group as a parallel sensitivity test, with no causal assignment. A short counterexample at a shared inclination punctures the idea that the two populations occupy wholly separate regions.
4. Close with the boundary experiment from B. Place unknown geometry alongside the original denominator, with definitions always available. Keep the detailed orbital mechanics optional.

A later interaction could switch between whole, midpoint and touch counts for one selected band. Preserve a static default, exact counts, accessible labels and keyboard operation. Avoid presenting touches as a stacked total. Rows summarize roughly equal groups so chart height cannot encode relative population size. Test whether readers interpret the rows as summaries and whether the two scales need a guided example. No interaction or audience testing has yet been performed.

## Concept B · Who crosses the 2,000 km line?

![F02. Including 597 crossing rocket bodies increases the count by 60.2%. Under a fixed ellipse approximation, 473 of the 597 spend less than a tenth of each orbit below the line.](../../results/evidence/m3/boundary.png)

**F02** uses boundary and crossing_time, E14–E16 and E28. Same reproduction route as F01. Begin with apparently conflicting totals, 28,340 and 30,823. Give the reader the counting rule behind each answer. Compare the changes by type before revealing the distribution of time below the boundary. End with a reader choosing a rule for a stated question.

This gives the clearest lesson about definitions. It also introduces a model earlier and requires explaining why the same object can count fully under one convention and fractionally under another. Relative growth favors rocket bodies, while debris supplies the largest absolute addition. Both belong in the comparison. The line is a convention, not a physical barrier.

| Criterion | A · Interval comparison | B · Boundary comparison |
|---|---|---|
| First question | Where are the peaks? | Why do two counts disagree? |
| Evidence needed for the opening | Catalog geometry | Geometry and selection rules |
| Visual task | Compare position, then extent | Compare growth, then fractions |
| Distinctive strength | Reveals a limitation of the chart itself | Makes denominator changes tangible |
| Main risk | Readers may mistake grouped marks for individual paths | Modeled time may look like measured presence |
| Recommendation | Lead narrative | Short closing example, with model optional |

## Results that shaped the choice

### A midpoint gives one answer among several

| Population and range | Entirely inside | Midpoint inside | Reaches range | Modeled mean time share |
|---|---:|---:|---:|---:|
| 17,470 payloads, 400–500 km | 10,336 | 10,511 | 10,746 | 60.3% |
| 9,825 debris records, 700–900 km | 2,662 | 4,669 | 6,688 | 46.6% |

Within each row the counts are nested. The rows have different range widths. Compare definitions within rows. For debris, the midpoint share is 47.5% against 46.6% under time weighting. Reaching the interval at any point gives 68.1%. A larger reach count does not imply a corresponding increase in average time there. E01–E02 and E09–E11, [contrasts](../../results/evidence/m3/contrasts.csv).

- **Span.** Median 2 km for payloads, 98 km for debris and 58 km for rocket bodies. Of 5,531 spans at least 100 km wide, 4,870 are debris. A different question, endpoints in different 100 km bins, gives 7,248 of 9,825 debris and 1,364 of 17,470 payloads. Even a narrow span may straddle an edge. E05–E08, [spans](../../results/evidence/m3/spans.csv).
- **Bin sensitivity.** Shifting the 100 km grid by 50 km moves the highest bins to 450–550 and 750–850 km. All six width/origin choices preserve the ordering of payload and debris peaks. The exact bounds are choices. E27, [peaks](../../results/evidence/m3/peaks.csv).
- **Dependence on groups.** Of 10,511 payload midpoints at 400–500 km, 9,636 carry the STARLINK- prefix (91.7%). Excluding all such payloads leaves 875 of 6,322 there (13.8%) and moves the modal bin to 500–600 km. Excluding 1999-025 leaves 3,089 of 7,519 debris at 700–900 km (41.1%). The 100 km peak moves down one bin. Even removing the five largest designator groups leaves 1,832 of 5,318 (34.4%) there. The two exclusions use different kinds of labels and do not estimate comparative responsibility. E03–E04, E25.
- **Counterexample.** Within 95–100° inclination, 2,138 of 3,976 payloads have 400–500 km midpoints and 2,826 of 4,520 debris records have 700–900 km midpoints. Removing the dominant prefix or designator group within that slice shifts the peaks to 500–600 and 700–800 km. Different concentrations persist within this inclination range. The ranges overlap and the result cannot establish physical proximity. E12–E13.

### The boundary is most consequential for rocket bodies

Among classified paths, 2,483 cross the line. Adding them raises payloads by 0.9%, debris by 17.7% and rocket bodies by 60.2%. The crossing rocket bodies have a median perigee of 353 km, median apogee of 29,977 km and median eccentricity proxy 0.683. These three medians need not belong to one trajectory. Only 31 of 597 have midpoints below 2,000 km.

The idealized median fraction of a period below 2,000 km for these rocket bodies is 5.18%. While 473 are below 10%, 28 exceed 50%. All 2,483 crossings together contribute about 449.9 orbit equivalents below the line, including 60.8 from rocket bodies. Varying the reference radius gives 449.8, moving the threshold ±1 km gives 449.1–450.4 for the same cohort, and omitting 142 trajectories with apogees above 40,000 km gives 446.2. These checks cover parameter choices only. No synchronized observation, future trajectory or historical population follows. E14–E16, E28, [boundary](../../results/evidence/m3/boundary.csv).

### What the other views contribute

![F03. The top panels show concentrations by altitude and inclination. The bottom panels separate a rise in payload launch records from uncertainty about older surviving payloads.](../../results/evidence/m3/context.png)

**F03** uses joint, status and the M2 annual_events series. Same rendering route as F01. It is an exploratory comparison for D2. E12–E13, E20–E22, E26.

- **Owner selection.** US-coded records account for 763 of 806 geometric exclusions. The exclusion rate is 4.16% for US-coded candidates and 0.26% for others. Allowing flagged valid pairs shifts the US payload share only from 72.9% to 73.4%. Omitting the name prefix instead yields 25.1%. Owner-code HHI falls from 0.545 to 0.165. The source imbalance is real, but the tested rule has limited influence on this particular share. UCS separately reports 3,938 of 6,754 eligible listings under USA/SpaceX. Keep May 2023 separate. E17–E19, E23, [concentration](../../results/evidence/m3/concentration.csv).
- **Unknown status.** Among contained payloads launched before 2010, 1,104 of 1,652 have unknown snapshot status. Among the 15,818 launched later, none do. For CIS-coded payloads 867 of 1,219 are unknown. At 1,400–1,500 km the corresponding count is 432 of 561 payloads. Ranking inactivity by country or altitude would invite an unsupported inference. E20, E24, [status](../../results/evidence/m3/status.csv).
- **Launch cohorts.** All-center payload records increased from 2,664 in 2016–20 to 14,317 in 2021–25 (5.37×). Associated designator groups rose from 482 to 1,090 (2.26×). Groups with at least ten payloads contain 69.4% and 90.1% respectively. Even omitting STARLINK- names, counts rise from 1,711 to 4,527. The annual series includes a dip from 2,867 in 2023 to 2,797 in 2024. The increase was uneven. Exclude partial 2026. E21–E22, E26, [history](../../results/evidence/m3/history.csv). The 15,079 contained payloads from the 2020s in [cohorts](../../results/evidence/m3/cohorts.csv) are a snapshot cohort with a different period and denominator.
- **Rejected leads.** A historic LEO stock curve lacks suitable data. The [RCS cutoff](source-review.md) prevents a fair comparison of radar signatures across launch eras. An ownership leaderboard obscures uneven status coverage and mixes poorly with UCS. The joint map is useful diagnostically but hides the interval question. PCA and UMAP were considered and left unrun because the two interpretable coordinates and endpoint calculations answer the questions directly.

## Scope of the recommendation

This is an analytical and editorial review, not a completed website or exam submission. The proposal's chronology can supply a brief separate context panel if it serves the selected sequence. The recommended core requires no external acquisition. Later review should test reader comprehension, legibility, interaction and the use of model language. Preserve the measured counts if the time experiment proves too costly to explain.
