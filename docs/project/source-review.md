# M1 source review and data dictionary

Reviewed 2026-12-12. Reproduce the input inventory with `python -m src.data.audit` and `python -m src.data.quality`. [Field profiles](../../results/evidence/fields.csv) give ingestion types, blanks, distinct trimmed values and padding for every field. [Quality](../../results/evidence/quality.json) reports observed codes, date ranges and simultaneous conflicts. No external records entered the pipeline.

## Provenance and reuse

The [manifest](../../config/sources.json) identifies the originals by path and SHA-256. Dates are repository snapshot labels, with no preserved download log, time zone or element epoch. Recover the exact inputs via Git at the baseline b893455. Live services can change. These references were read for terminology and plausibility only.

- CelesTrak [SATCAT CSV specification](https://celestrak.org/satcat/satcat-format.php) (updated 23 September 2026), [status](https://celestrak.org/satcat/status.php), [ownership codes](https://celestrak.org/satcat/sources.php) and [usage policy](https://celestrak.org/usage-policy.php). The usage page addresses retrieval and rate limits. No blanket redistribution grant established here.
- Union of Concerned Scientists [Satellite Database](https://www.ucs.org/resources/satellite-database), through 1 May 2023, updates paused. UCS describes an open-source research compilation of operational satellites. Its [methodological commentary](https://blog.ucs.org/lgrego/three-reasons-the-ucs-satellite-database-is-different-from-other-satellite-catalogs/) explains judgment and possible reporting delays. This is context, not a row-level explanation. No explicit open redistribution license established.
- [ESA Space Debris Office annual report](https://www.sdo.esoc.esa.int/publications/Space_Environment_Report_I10R1_20260908.pdf), GEN-DB-LOG-00288-OPS-SD issue 10.1, 8 September 2026, 152 pages, marked releasable to the public. Use attributed context. Recheck permissions before reproducing figures or redistributing any of the three pre-existing originals. This work adds only analysis, code and aggregate diagnostics.
- [JPL planetary parameters](https://ssd.jpl.nasa.gov/planets/phys_par.html) and [astrodynamic parameters](https://ssd.jpl.nasa.gov/astro_par.html), Earth rows. Use rounded physical constants in a diagnostic, with no third-party table incorporated.

## SATCAT • 5 October 2026

One row per catalog number, including past decays. Load as strings to preserve codes. Empty cells alone are missing at ingestion. The 70,882 catalog numbers and international designators are independently unique. Keep all digits (884 records have at least six). No duplicated rows. Launch dates span 1957-10-04 to 2026-10-02 and decay dates 1957-12-01 to 2026-10-04. No reversed or future date pairs, 205 same-day cases.

| Fields | Interpretation and analysis |
|---|---|
| NORAD_CAT_ID, OBJECT_ID, OBJECT_NAME | Numeric catalog key, international designator (launch year, sequence and piece), nonunique display name. Designator year agrees with launch year throughout. |
| OBJECT_TYPE | PAY payload, R/B rocket body, DEB other debris, UNK unknown. DEB does not specify a fragmentation event. |
| OPS_STATUS_CODE | + operational, P partial, B backup, S spare, X extended mission. Together these form CelesTrak's active set. Minus denotes nonoperational, D decay/deorbit, ? unknown. Preserve blanks as unreported. Restrict activity comparisons to payloads, since even four rocket bodies carry +. |
| OWNER, LAUNCH_SITE | Catalog ownership code and launch site code. Codes combine countries, organizations and unresolved labels (TBD). Preserve these units. Site cannot substitute for owner. |
| LAUNCH_DATE, DECAY_DATE | ISO dates. Launch can refer to a parent object. All 35,657 recorded decay dates agree with D. 35,225 empty decay fields include docked and other-center records. |
| ORBIT_CENTER, ORBIT_TYPE | EA means Earth, ORB orbit, DOC docking, LAN landing, IMP impact. Numeric centers can identify hosts. Retain all other centers without assigning Earth altitudes. |
| PERIGEE, APOGEE, PERIOD, INCLINATION | Apsidal heights in km, minutes and degrees. Require finite positive ordered apsides, check inclination separately in [0,180]. |
| DATA_STATUS_CODE | NEA elements unavailable, NIE no initial elements, NCE no current elements (unobserved). A blank means no flag. It gives no epoch guarantee. |
| RCS | Radar cross section in m². Missing in 37,951 records. Last nonblank by launch date 2017-04-18 and by number 42681. No evidence here of the reason. Avoid size or mass inferences. |

**Proposed denominator.** Take EA and ORB together with valid launch through the snapshot, blank decay and no D. Of 34,908 EA/ORB rows, one has a decay and D (39547). The resulting 34,907 candidates are a catalog proxy for independently orbiting Earth objects. There are 16 DOC rows and 302 other-center ORB rows with blank decay. No host expansion. Recorded geometry can be old, even when plausible.

[Candidate coverage](../../results/evidence/coverage.csv) partitions this same population separately by type, raw status, owner and launch decade. Never add across dimensions. Of 801 NEA rows, 474 still have ordered apsides. Of 332 unusable pairs, 327 are flagged. Thus the union excludes 806, including 761 flagged US-coded rows out of 18,358 US candidates versus no flags among 6,611 CIS candidates. Do not equate exclusions with non-LEO or infer a cause. Blanks in nonpayload status often have no activity interpretation. Among 20,025 candidate payloads 1,440 have blank status. For inclination analyses require a further valid value.

![QF01. Missing RCS reaches 100% in the latest cohort while geometry exclusion remains below 5% in every cohort.](../../results/evidence/coverage.png)

## UCS • 1 May 2023

Sheet1 has headers in row 1 and data in rows 2–7561, 68 columns including source and unlabeled cells. Sheet2 and Sheet3 are hidden with blank A1 only. Read Excel values and formula caches without recalculating. Inspection with openpyxl in read-only formula mode found 7,536 formulas in N and one in AD. Full rows include trailing material when testing equality of cached values. Repeated Source headers receive pandas suffixes and blank headers a zero-based Unnamed label.

| Columns | Interpretation and analysis |
|---|---|
| A–G | Names, UN registration, operator/owner country and organization, users and purpose. Keep mixed or multinational labels intact. NR-prefixed registry entries (868) remain unresolved. Trim padding without resolving aliases. |
| H–P | Detailed purpose, orbit class and subtype, GEO longitude (degrees), apsides (km), eccentricity, inclination (degrees), period (minutes). Uppercase class combines LEo with LEO, matching UCS's 6,768 LEO listings. Preserve original labels. |
| Q–Y | Launch and dry mass (kg), power (W), launch date, expected lifetime (years), contractor, contractor country, launch site and vehicle. Lifetime is a projection. Dry mass and power are blank for 6,794 and 6,981 rows. Dates span 1974-11-15 to 2023-04-27. One blank and two malformed dates remain unresolved. |
| Z–AB | COSPAR designator, NORAD number and comments. Trim and uppercase designators. Use positive integral identifiers and reject duplicate assignments. |
| AC–BP | Unnamed content, AD orbital provenance, repeated source fields and trailing material. Preserve without assigning meaning to unlabeled columns. Estimated refers only to the AD label. |

[Workbook coverage](../../results/evidence/ucs_coverage.csv) uses all 7,560 listings, with small operator groups pooled below 50 rows. Of 6,768 LEO labels, 3,363 specify Estimated, 911 have blank orbital source, eight have unusable apsides and two have apogees exceeding 35,000 km. Nine records labeled outside LEO fit the contained rule. Nine eccentricities fall outside [0,1). A permissive date parser read a malformed year as 0018. Retain strict dates and do not infer corrected values.

**Period check.** For ordered apsides and positive period, compare reported minutes to 2π√((6378 + midpoint)³ / 398600) / 60. This two-body approximation uses km and seconds. Thresholds of 1% and 5% distinguish smaller deviations from gross discrepancies, with no automatic corrections. Absolute relative errors above those thresholds affect 938 and 621 of 7,500 UCS rows versus one and zero of 34,575 SATCAT candidates with geometry. Among the 621 large discrepancies, 323 have Estimated and 298 do not. Possible epoch or transcription effects cannot be separated. Do not fill 2026 gaps with 2023 values.

## Link feasibility

All 7,551 distinct UCS NORAD numbers occur in SATCAT. Seven excess rows are exact repeats across cached columns. Two IDs (54766 and 55455) each refer to distinct listings. After dropping only exact repeats, 7,553 rows include 118 designator disagreements, 55 nonpayload matches, 155 decay dates through the UCS cutoff and two later launches. These checks overlap. Record each flag and the ordered first failure separately. A difference of one day occurs 537 times, plausibly including date conventions. Longer differences may include deployment dates. Require unique keys on both identifiers after exact deduplication, agreement on both, payload type, compatible interval and launch dates within one day. This retains 7,177 consistent links. Even paired identifiers cannot verify a mission name independently. No automatic swaps, name matching or inference of current status.

## What survives the feasibility test

ESA Table 1.2 (p. 15) uses both apsides for orbital classes and includes the 2,000 km endpoint. Table 1.3 distinguishes protected regions. Compare the project's strict upper endpoint with inclusive, midpoint and perigee rules. Count crossing trajectories separately. ESA §3.5 (p. 79) defines activity for a particular conjunction analysis more narrowly than CelesTrak and dates Fengyun 1C fragmentation to 11 January 2007. All 3,531 DEB records with that name prefix carry 1999-05-10 launch dates. A naive launch-to-decay reconstruction would backdate fragments.

Use all-orbit payload launch cohorts and dated Earth returns as separate retrospective counts where dates permit. Neither is historical LEO population, launches as missions, nor an observation of past activity. ESA pp. 22–23 describe time-specific surveillance coverage and asserted objects, with January snapshots in §2.2 (pp. 27–28). The report points to online data via reference [12]. If historical LEO stock becomes essential, assess a separately licensed, versioned ESA aggregate series or repeated dated elements with time-dependent coverage. Neither is imported here. Catalog counts cannot measure small untracked debris, physical density, conjunction frequency, causation or collision probability.
