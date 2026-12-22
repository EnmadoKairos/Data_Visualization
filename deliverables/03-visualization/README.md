# How high is an orbit?

**D3 · Orbital Atlas** · [Open the offline edition](index.html) · [Browser captures](review/) · [Scientific definitions](../../docs/project/methodology.md) · [Evidence register](../../results/evidence/claims.csv)

Download or open **index.html** locally in a modern browser with JavaScript enabled. GitHub's file viewer shows source. The single file contains all SVG, styles, data and logic. Only outgoing source links need the internet. This is a review copy. No public deployment.

## Reading the comparison

The [three illustrated paths](review/band.png) use hypothetical heights. Only A stays inside the band, A and B have midpoints there and all three reach it. The visible caption identifies the paths as hypothetical and explains that the example stays at 700–900 km when the reader edits the catalogue selection. The grouped tables name the number of objects in each row. In the [phone view](review/phone-band.png), the explanation follows the diagram. Row 50 in the debris plot summarises 98 records with a median midpoint of 844.75 km. The omission charts label the original and remaining populations separately.

The 92,262-byte article and [browser views](review/) correspond to web revision f39fe51. The captures come from [Chrome on GitHub Actions](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51131282085). The browser history below records earlier editions separately.

## Run in Windows PowerShell

From the repository root, open the committed build directly.

```powershell
Invoke-Item .\deliverables\03-visualization\index.html
```

For a rebuild, use CPython 3.12.16 and the existing scientific pins. Run the first two commands once if the environment is new. No activation script required.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-m2.txt
.\.venv\Scripts\python.exe -m src.research.web
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory deliverables/03-visualization
```

Open [the local page](http://127.0.0.1:8000/) and stop the optional server with Ctrl+C. The short build uses the tracked M2 and M3 aggregates and regenerates geometry from verified snapshots. For a full rebuild use the [root sequence](../../README.md). Edit [page.html](src/page.html), [atlas.css](src/atlas.css), [orbit.svg](src/orbit.svg), [counts.js](src/counts.js) or [view.js](src/view.js), then rerun the [builder](../../src/research/web.py). It normalises newlines and embeds compact JSON. Editing the generated HTML alone fails the parity check.

## Reading path and layout

The task for an informed non-specialist is to choose a count for a question about a shared orbital region. The core comparison needs just two axes, direct manipulation of one interval and exact tables. Native SVG keeps axes and annotations legible at changing widths. A component framework and a canvas renderer were considered, with little advantage at 200 summary rows. Native HTML supplies the keyboard controls and disclosures. No runtime library, API, tracking, remote font or basemap.

```text
Wide                              Narrow
title         schematic           title / schematic
PAY profile   DEB profile         PAY then DEB, same scales
inspection    selected band       readout and link
three example orbits / caption    diagram then caption
dots ↔ grouped intervals          dots ↔ grouped intervals
PAY ranks     DEB ranks           ranks stacked, repeat band
endpoints     presets             endpoints / presets
three rules × two populations     same shared comparison
PAY omission  DEB omission        independent omissions
crossings → optional time → launch context → methods
```

The page starts with a schematic to name the two endpoints. It has no quantitative altitude scale. Ink marks the midpoint, teal identifies payloads and rust identifies debris. Text labels carry the same distinctions. The gold strip persists across plots, while a dashed cursor previews a single 100 km bin. Compare positions on a fixed 0–2,000 km axis, lengths against a common zero and percentages within type. The units change explicitly from share to rank. Equal plot heights imply no equality of population sizes.

**Try the default first.** At 700–900 km, read down the debris column. Toggle Midpoints and Intervals. Drag either rank plot in either direction, use the two selects or choose a preset. Edges must remain ordered, so expand first when moving to a disjoint interval. Use Full range to start over. On the profiles, hover to preview, click or tap to select, or focus and use arrows, Home and End. Enter goes to the explorer. Summary rows are descriptive only. Changing a group switch in chapter 3 leaves chapters 1 and 2 intact. Open the two model disclosures for different examples.

## Evidence map

All catalogue displays use SATCAT, file label 5 October 2026. [M3 aggregate directory](../../results/evidence/m3/) and [M2 annual events](../../results/evidence/annual_events.csv). The [rendering code](src/view.js) and [geometric rules](src/counts.js) are shared by all captures. Every screen uses the compiled file produced by `python -m src.research.web`.

| Web ID and capture | What to notice | Evidence |
| --- | --- | --- |
| [Opening](review/desktop.png) · [phone](review/phone.png) | Schematic perigee and apogee on an exaggerated ellipse | Original SVG, no observations |
| [W01](review/peaks.png) | Peak shares are 60.2% and 25.6% in equal 100 km bins | profiles, E01 E27 |
| [W02](review/selection.png) · [phone](review/phone-selection.png) | 100 rank slices per type. The same debris band gives 2,662, 4,669 and 6,688 | ribbons, spans, profiles, E02 E07–E11 W08, all-band oracle |
| [W03](review/groups.png) | Both omissions on. Outlines retain the full denominator, fills use the remaining group | contrasts, E03 E04, filtered histogram tests |
| [W04](review/edge.png) | Debris gives the largest absolute addition, rocket bodies the largest relative change | boundary, S01–S04 A01 E14 E17 |
| [W05](review/model.png) | Modelled time below 2,000 km for 597 crossing rocket bodies | boundary, crossing_time, E15 E28 |
| [W06](review/history.png) | Launch-associated payload records rise unevenly over ten complete years | annual_events, history, E21 |
| W07 · [ESA context](../../docs/project/esa-feasibility.md) | Different region definitions and time weighting | ESA issue 10.1, pp. 22 and 27–28 |

## Verification

Node is needed only for testing. The unit tests use the Node standard library. The browser checks use the locked dev dependencies Playwright and axe-core, with local Chrome at its standard Windows path. To use another Chromium executable set `$env:BROWSER_PATH` to its full path. The temporary server binds only to loopback and closes after the run. Fresh screenshots go to ignored `.test-output`. The reviewed selection in `review` is kept separately.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
Set-Location deliverables/03-visualization
npm ci --ignore-scripts --no-audit --no-fund
npm test
npm run browser
```

- [Python](../../tests/test_web.py) and [Node](tests/counts.test.cjs) independently hash sequences of counts over every band. See [the oracle](tests/oracle.json). The order is ascending lower edge then ascending upper edge, with ASCII decimal stay, midpoint and reach counts separated by commas and one LF per band. Python tests individual ungrouped heights. Node tests the same JS function used in the page against the generated edition.
- [Browser test](tests/browser.cjs) checks the loopback and file routes, requests, errors, probes, linked shading, counts, endpoint constraints, presets, empty results, reverse drags, switches, keyboard and emulated touch, motion preference, details, yearly and crossing values, and disabled JS and malformed-data notices. It examines widths 320, 390, 600, 741, 768, 1024 and 1366 CSS pixels. Two axe scans cover the filtered desktop state and narrow expanded tables.

## Earlier checks and revisions

On 12 December 2026, Chrome 158.0.8127.108 and Edge 159.0.4402.55 passed locally on Windows. The two scans in each run reported zero violations. The captures are from headless Chrome at 1366 × 960 and 390 × 844. Visual review caught overlapping omission labels. Moving the filtered label to the chart margin kept the full outline visible. Review also exposed a risk of changing a selection while pointing towards the explore link. Hover now previews separately.
- The original M4 tests used Chromium. No physical phone, Safari, screen reader session or audience study. Automated checks cannot establish comprehension or full accessibility. Narrow layouts trade simultaneous comparison for readable axes. Tiny spans and very small bars may occupy less than a pixel. Exact tables remain available. On a phone the two edge menus are more precise than a drag.

After independent M4 approval, the report edition clarifies the shared-use question, defines the object types, keys the preview and selection separately, identifies the project team and links to the repository copy of ESA issue 10.1 and the current Kepler page. Attribution follows the four-page March proposal and the course index. The earlier Chrome and Edge checks describe M4. Chrome was rerun for the refreshed captures. Embedded analytical JSON is unchanged.

M7 corrected the ESA interpretation, clarified exact boundary contact and distinguished rounded near-total shares from true totals. The [M7 reproduction guide](../../review/m7/README.md) includes the second engine and tests the extracted HTML. Use `node node_modules/playwright/cli.js install firefox` in this folder and set `$env:ENGINE='firefox'` before `npm run browser` to run the same suite in Firefox. Its 390 px touch test uses a narrow viewport without Chromium's mobile mode.

The work is AI-assisted and awaits student review. The [checkpoint](../../docs/project/status.md) records scientific and course limitations.
