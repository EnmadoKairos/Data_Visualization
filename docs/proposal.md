# Original proposal baseline — March 2026
Source: Progetto_Visualization_Proposal.pdf, pp. 1–4 (student-authored proposal; structured paraphrase). This file records the original plan, not completed findings or a claim that all proposed data are available.

## Brief
Examine growth and composition of artificial objects in Low Earth Orbit and how operational infrastructures, inactive objects and debris shape congestion. Treat orbital space as a shared sustainability and governance issue as well as an engineering topic. Uneven launch capacity and private actors matter. Intended audience: informed non-specialists interested in science, technology, infrastructure and policy, without specialist orbital mechanics knowledge.
Format: desktop/laptop-oriented web explanatory visualization, standalone or embedded article. Guided narrative with limited exploration, annotations, captions and clear hierarchy. Primary purpose is informing/explaining; secondary purpose contextualizes governance and comparative actor contributions.

## Proposed data
- UCS Satellite Database: active satellites, country/operator, mission, orbit class, launch dates and expected lifetime. Original proposal described quarterly updates; actual committed workbook is dated May 2023, so that claim is not a current freshness guarantee.
- SATCAT / GP via Space-Track or CelesTrak: catalogued population, types, launch and decay dates, radar cross section, orbital information. The actual committed source is SATCAT only; GP is a possible future source, not a present input.
- ESA space environment reports: contextual definitions and aggregate statistics, not an object-level join. The proposal cited 2025; the report used for context is the 2026 edition.
Harmonize category and actor labels, date variables, launch year, orbit bands and simplified classes. Catalog coverage omits small/untracked debris; datasets differ in scope and definitions. Do not compute exact collision probabilities.

## Four potential analytical views
1. Temporal line or stacked area chart of historical orbital population by category, with documented turning points/fragmentation events.
2. Actor comparison using ranked bars or dot plots, emphasizing position/length rather than decorative areas.
3. Altitude/orbit-region concentration using histograms, densities or small multiples rather than a geographic world map.
4. Contextual annotated timeline of infrastructure growth, debris-generating events and governance/launch changes. Candidate events include Fengyun-1C (2007) and Cosmos–Iridium collision (2009), to verify against authoritative sources before plotting.

## Design and challenges
Restrained consistent colors, chronological or descending ordering, annotations, limited filters, highlighting and details on demand. Required fields: type, operational status, launch year, actor, orbit class and altitude; derived metrics may include bands, decade, yearly growth and totals. Ensure technical accuracy, accessibility, and balanced interpretation; distinguish measured values from contextual claims.
Original references: ESA Annual Space Environment Report (2025); CelesTrak SATCAT (Kelso, 2025); Kessler & Cour-Palais (1978), JGR 83(A6), 2637–2646 (as cited in the original proposal; verify bibliographic details before final submission); Space-Track Catalog (2025); UCS Satellite Database (2024 cited in proposal).
