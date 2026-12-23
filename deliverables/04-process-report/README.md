# D4 • Written process report

[Eight-page report](D4.pdf) · [Editable source](D4.tex) · [Layout](atlas.sty) · [Project record](../../docs/project/decisions.md)

This standalone account replaces the oral examination under the student's instructions. Eight pages allow a worked numerical example and annotated comparison without repeating D2's data audit. The course specifies no D4 page limit. Attribution follows the four-page March 2026 proposal and course index. AI assistance and the limits of testing appear on p. 8.

## Reading and evidence map

| Pages | Rubric focus | Sources |
| --- | --- | --- |
| 1–2 | Goals, audience, proposed views and changes after data work | [Proposal](../../docs/project/proposal.md), [source audit](../../docs/project/source-review.md), [ESA investigation](../../docs/project/esa-feasibility.md), P01, Q04, B01 |
| 3 | Choice between the actual prototypes | [M3 review](../../docs/project/m3-review.md), F01–F03 |
| 4–6 | Encoding, composition, annotations and interaction, with a worked reading | W01–W05, P02–P03, [course notes](../../docs/course/README.md) for lectures 3, 4, 5 and 7 |
| 7 | Reproducibility, browser and mobile tradeoffs | P04, [web checks](../03-visualization/README.md#verification), e173ade, 383fcb6 |
| 8 | Sustainability, limits, next evaluation, assistance and references | E21, W06, [decisions](../../docs/project/decisions.md) and student review instructions |

## Build

In this directory run twice:

```powershell
pdflatex -no-shell-escape -halt-on-error D4.tex
```

The source reads the tracked [desktop, peaks, band, selection, groups and phone-selection captures](../03-visualization/review/) and the [M3 altitude prototype](../../results/evidence/m3/altitude.png). The selection image supplies two different details. The TeX source defines viewports and separate callouts over those originals. Re-running browser tests does not overwrite the reviewed images. For an independent Overleaf project upload D4.tex, atlas.sty and the seven named PNGs in an images directory. Use pdfLaTeX. No external bibliography, shell escape or browser required.

For both reports together run `python deliverables/reports.py` from the repository root with the documented dependencies and a TeX installation. See [verification](../README.md). The December 22 revision used pdfLaTeX from TeX Live. The article captures came from [run 51131282085](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51131282085). Pages 4 and 6 use leader lines to identify chart features. Page 5 pairs the fixed three-orbit diagram with the editable catalogue example. The opening reflection on page 8 reflects the supervising student’s own observation about launch dates and historical debris populations. The hosted Overleaf service was not used.
