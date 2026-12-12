# Methodology guardrails and open decisions

## Approved baseline from v0.1
LEO is provisionally below 2,000 km. A harmonized object-level table is intended, using stable catalog identifiers where possible. Distinguish active satellites, inactive objects, debris and unknowns. Keep cumulative launches separate from in-orbit population. Do not estimate collision probability from catalog counts.

## Required decisions after the audit
- Preserve distinct source identifiers and source snapshot dates. SATCAT NORAD_CAT_ID is a candidate join key. Verify UCS header, ID uniqueness, types and unmatched records before joining. Record left/right coverage and avoid false matches.
- Treat operational status as time-indexed. UCS inclusion describes its historical snapshot, not present status; absence is unknown. Validate SATCAT operational codes and object types (including payloads, rocket bodies, debris, unknowns) against the source documentation before assigning classes.
- Launch/decay dates: distinguish missing date from confirmed continued orbit and malformed values. For eligible objects, an interval launch <= t < decay is a starting hypothesis, not proof; handle fragmentation date, catalog inclusion, non-Earth orbits and uncertain decay separately. Never silently treat null decay as surviving without validating semantics. Historical altitude/status needs time-appropriate observations; otherwise label analyses as snapshot-based.
- LEO: audit Earth-centered records and units; choose and justify perigee/apogee/mean-altitude membership, boundary convention and treatment of eccentric/crossing orbits. Arithmetic mean of apsides is a proxy, not time-averaged altitude. Negative/sentinel values and missing data require explicit handling. Denominators must be valid eligible records, with excluded/unknown counts reported.
- Actor comparisons: owner/country/operator are different concepts. Use explicit mapping and label the population/snapshot. Do not attribute debris causally to an operator without evidence.
- Use catalogued counts and altitude-band distributions as congestion proxies, not direct physical density, conjunction frequency or collision risk. ESA context may describe risks, with source and date.
- Reproducibility: preserve raw files, deterministic transformations, data dictionaries, source-specific limitations, tests, and exact figure generation commands.

## Decision procedure
Record evidence, alternatives, selected rule, rationale, effect on counts/visuals, and approval status in decisions.md. Do not treat this list of open decisions as completed methodology.

## Additional robustness expectations (v0.3)
For important results compare plausible definitions and denominators; retain uncertainty and missingness by cohort/type. Separate data quality diagnostics from derived substantive results. Document source dates, provenance and any new source's use permissions. Keep a claim/evidence register as defined in evidence-register.md. Alternative analytical questions in editorial-charter.md are hypotheses to test, not prior results or obligatory sections. Do not use current data to manufacture historical completeness, or a complex technique to manufacture novelty.
