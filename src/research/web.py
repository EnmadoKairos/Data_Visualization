"""Build the offline D3 edition with python -m src.research.web."""
import json

import pandas as pd

from src.data.canonical import harmonize
from src.data.quality import EVIDENCE, read_inputs

SITE = EVIDENCE.parents[1] / "deliverables" / "03-visualization"
STEP = 10
KINDS = ("payload", "debris")


def table(name):
    return pd.read_csv(EVIDENCE / "m3" / (name + ".csv"))


def counts(values, width):
    return (values // width).value_counts().reindex(range(2000 // width), fill_value=0).tolist()


def population(x, kind):
    """Sufficient statistics at aligned edges. Do not expose row identifiers."""
    p, a = x.perigee_km // STEP, x.apogee_km // STEP
    cells = x.groupby([p, a]).size().reset_index(name="n")
    rule = "no_starlink" if kind == "payload" else "without_1999-025"
    drop = (x.OBJECT_NAME.str.startswith("STARLINK-") if kind == "payload"
            else x.OBJECT_ID.str[:8].eq("1999-025"))
    kept = x[~drop]
    ribbons = table("ribbons").query("kind == @kind").sort_values("slice")
    comparison = table("contrasts").query("kind == @kind and rule == @rule").iloc[0]
    if ribbons.n.sum() != len(x) or comparison.population != len(kept):
        raise ValueError("Rebuild M3 evidence for this population")
    return dict(n=len(x), pairs=cells.to_numpy(dtype=int).tolist(),
                mid=counts(x.midpoint_km, STEP),
                rows=ribbons[["perigee_km", "midpoint_km", "apogee_km", "n"]].values.tolist(),
                kept=counts(kept.midpoint_km, 100))


def dataset():
    s, u, dates = read_inputs()
    m, _ = harmonize(s, u, dates)
    launches = pd.read_csv(EVIDENCE / "annual_events.csv").set_index("year")
    crossing = table("crossing_time").query("kind == 'rocket_body'").sort_values("lower_pct")
    types = table("boundary").set_index("kind")
    return dict(step=STEP, **{k: population(m[m.leo & m.object_type.eq(k)], k) for k in KINDS},
                years=launches.loc[2016:2025, "payload_launch_all_centers"].tolist(),
                boundary=types[["contained", "crossing"]].to_dict("index"),
                fractions=crossing.objects.tolist())


def render(data):
    def source(name):
        return (SITE / "src" / name).read_text(encoding="utf-8-sig")

    html = source("page.html")
    for slot, value in {"style": source("atlas.css"), "graphic": source("orbit.svg"),
                        "data": json.dumps(data, allow_nan=False, separators=(",", ":")),
                        "logic": source("counts.js"), "view": source("view.js")}.items():
        marker = "<!-- " + slot + " -->"
        if html.count(marker) != 1:
            raise ValueError(marker)
        html = html.replace(marker, value)
    return html


if __name__ == "__main__":
    page = render(dataset())
    (SITE / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print("Offline D3 edition", len(page.encode()), "bytes")
