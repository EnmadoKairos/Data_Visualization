"""Compose deterministic vector panels from the checked analytical tables."""
import csv
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "results/evidence"
OUT = HERE / "figures"
INK, TEAL, RUST, GRAY = "#162f38", "#006862", "#ae4223", "#445f66"
GRID, GOLD = "#c9d5d3", "#f7e6ac"
KINDS = [("payload", "Payloads", TEAL), ("debris", "Debris", RUST)]


def read(name, **filters):
    with (DATA / (name + ".csv")).open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if all(r[k] == v for k, v in filters.items())]


class Panel:
    def __init__(self, name, height):
        self.h = height
        self.c = Canvas(str(OUT / (name + ".pdf")), pagesize=(460, height),
                        invariant=1, pageCompression=1)
        self.c.setTitle(name)
        self.c.setAuthor("Orbital Atlas")

    def label(self, x, y, msg, col=GRAY, size=9.5, align="left", bold=False):
        self.c.setFillColor(HexColor(col))
        self.c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        put = dict(left=self.c.drawString, right=self.c.drawRightString,
                   mid=self.c.drawCentredString)[align]
        put(x, self.h-y, str(msg))

    def rect(self, x, y, w, h, color):
        if w == 0 or h == 0:  # Degenerate fills appear as hairlines in some PDF viewers.
            return
        self.c.setFillColor(HexColor(color))
        self.c.rect(x, self.h-y-h, w, h, fill=1, stroke=0)

    def line(self, x, y, x1, y1, color=GRID, weight=.5):
        self.c.setStrokeColor(HexColor(color))
        self.c.setLineWidth(weight)
        self.c.line(x, self.h-y, x1, self.h-y1)

    def save(self):
        self.c.save()


def composition():
    g = Panel("composition", 58)
    start = 0
    totals = []
    for k, label, col in KINDS + [("rocket_body", "Rocket bodies", GRAY), ("unknown", "Unknown", "#a9b9b8")]:
        n = sum(int(r["objects"]) for r in read("composition", object_type=k))
        totals.append((label, col, n))
    assert sum(t[2] for t in totals) == 28340
    for i, (label, col, n) in enumerate(totals):
        w = 460*n/28340
        g.rect(start, 0, w, 14, col)
        start += w
        x = [0, 120, 236, 370][i]
        g.rect(x, 26, 7, 7, col)
        g.label(x+11, 33, label, INK, 10, bold=True)
        g.label(x, 49, f"{n:,}   /   {n/28340:.1%}")
    g.save()


def coverage():
    g = Panel("coverage", 159)
    rows = read("coverage", dimension="launch_decade")
    statuses = {r["group"]: r for r in read("m3/status", dimension="launch_decade")}
    assert sum(int(x["rows"]) for x in rows) == 34907
    assert sum(int(x["n"]) for x in statuses.values()) == 17470
    g.label(0, 10, "Launch", INK, 9.5, bold=True)
    g.label(82, 10, "Earth n", INK, 9.5, "right", bold=True)
    g.label(337, 10, "LEO PAY n", INK, 9, "right", bold=True)
    for x, label, col in [(94, "RCS missing", GRAY), (190, "Geometry excl.", RUST),
                          (349, "Status unknown", TEAL)]:
        g.label(x, 10, label, col, 9.5, bold=True)
    for i, r in enumerate(sorted(rows, key=lambda a: a["value"])):
        y = 28+16*i
        g.label(0, y, r["value"]+"s", INK)
        z = statuses[r["value"]]
        g.label(82, y, f"{int(r['rows']):,}", INK, 9.2, "right")
        g.label(337, y, f"{int(z['n']):,}", INK, 9.2, "right")
        for x, end, fraction, col in [(94, 182, int(r["missing_rcs"])/int(r["rows"]), GRAY),
                                      (190, 278, 1-int(r["clear_geometry"])/int(r["rows"]), RUST),
                                      (349, 460, int(z["unknown"])/int(z["n"]), TEAL)]:
            g.rect(x, y-7, 51, 7, "#edf0ef")
            g.rect(x, y-7, fraction*51, 7, col)
            g.label(end, y, f"{fraction:.1%}", INK, 9.2, "right")
    g.save()


def profiles():
    g = Panel("profiles", 283)
    for j, (kind, label, col) in enumerate(KINDS):
        x = 31+233*j
        rs = read("m3/profiles", kind=kind)
        rs = sorted((r for r in rs if int(r["upper"])-int(r["lower"]) == 100),
                    key=lambda r: int(r["lower"]))
        n = int(rs[0]["population"])
        assert len(rs) == 20 and sum(int(r["midpoint"]) for r in rs) == n
        g.label(x, 12, label, col, 12, bold=True)
        g.label(x+184, 12, f"n = {n:,}", align="right")
        for t in [0, 20, 40, 60]:
            y = 120-1.42*t
            g.line(x, y, x+184, y)
            g.label(x-4, y+3, f"{t}%", align="right")
        for i, r in enumerate(rs):
            h = int(r["midpoint"])*142/n
            g.rect(x+i*9.2+.4, 120-h, 8.4, h, col)
        g.label(x, 143, "Rank group", INK, bold=True)
        g.rect(x+.35*184, 151, .1*184, 100, GOLD)
        for t in range(0, 2001, 500):
            xx = x+184*t/2000
            g.line(xx, 151, xx, 251)
            g.label(xx, 264, f"{t:,}", align="mid", size=9)
        for k in (1, 50, 100):
            g.label(x-4, 153+k, k, align="right")
        rows = read("m3/ribbons", kind=kind)
        assert len(rows) == 100 and sum(int(r["n"]) for r in rows) == n
        for r in rows:
            p, m, a = (x+float(r[key+"_km"])*184/2000 for key in ["perigee", "midpoint", "apogee"])
            y = 151.5+int(r["slice"])
            g.line(p, y, a, y, col, .62)
            g.rect(m-.72, y-.5, 1.44, 1, INK)
        g.label(x+92, 279, "Altitude (km)", INK, align="mid")
    g.save()


def joint():
    g = Panel("inclination", 212)
    colors = ["#eef1ee", "#b8d5d0", "#74b2ab", "#308881", "#005754", "#112932"]
    cuts = [.001, .01, .05, .1]
    for j, (k, title, _) in enumerate(KINDS):
        x = 31+232*j
        rows = read("m3/joint", kind=k)
        assert sum(int(r["objects"]) for r in rows) == int(rows[0]["measured"])
        g.label(x, 11, title, INK, 11, bold=True)
        g.label(x+184, 11, "Inclination (degrees)", align="right")
        g.rect(x, 21, 184, 126, colors[0])
        for r in rows:
            f = int(r["objects"])/int(r["measured"])
            i = 1+sum(f >= c for c in cuts)
            g.rect(x+9.2*int(r["altitude"])/100, 147-3.5*(1+int(r["inclination"])/5),
                   9.2, 3.5, colors[i])
        for t in (0, 45, 90, 135, 180):
            y = 147-t*.7
            g.line(x-2, y, x+184, y, "#a9bbba", .32)
            g.label(x-5, y+3, t, align="right")
        for t in range(0, 2001, 500):
            g.label(x+184*t/2000, 160, f"{t:,}", align="mid", size=9)
        g.label(x+92, 175, "Midpoint altitude (km)", INK, align="mid")
    for i, lab in enumerate(["Empty", "Under 0.1%", "0.1 to <1%", "1 to <5%", "5 to <10%", "10% or more"]):
        g.rect(78*i, 192, 12, 12, colors[i])
        g.label(78*i+15, 202, lab, size=9)
    g.save()


def contrasts():
    g = Panel("omissions", 143)
    for j, (k, lab, col) in enumerate(KINDS):
        x = 233*j
        band = "400-500" if j == 0 else "700-900"
        g.label(x, 12, lab + "  /  " + band + " km", col, 11, bold=True)
        alt = [("no_starlink", "Omit prefix"), ("no_us", "Omit US code")] if not j else [
            ("without_1999-025", "Omit 1999-025"), ("without_top5", "Omit top five")]
        for i, (rule, label) in enumerate([("primary", "Baseline"), ("allow_flagged", "Admit flags"),
                                            ("perigee_rule", "Add crossings")] + alt):
            r, = read("m3/contrasts", kind=k, rule=rule)
            f = int(r["midpoint"])/int(r["population"])
            y = 34+i*23
            g.label(x, y, label, INK)
            g.rect(x+76, y-7, 105, 7, "#edf0ef")
            g.rect(x+76, y-7, f*105, 7, col)
            g.label(x+222, y, f"{f:.1%}", align="right")
    g.save()


def time_plots():
    g = Panel("fractions", 132)
    rows = read("m3/crossing_time", kind="rocket_body")
    assert len(rows) == 20 and sum(int(r["objects"]) for r in rows) == 597
    for t in (0, 100, 200, 300):
        g.line(30, 97-t*.255, 447, 97-t*.255)
        g.label(25, 100-t*.255, t, align="right")
    g.label(30, 10, "Crossing rocket bodies", INK, bold=True)
    for r in rows:
        l, h = int(r["lower_pct"]), int(r["objects"])*.255
        g.rect(31+l*4.17, 97-h, 18.85, h, RUST if l < 10 else INK)
    for t in range(0, 101, 10):
        g.label(30+t*4.17, 110, str(t)+"%", align="mid")
    g.label(239, 128, "Modelled fraction of a period below 2,000 km", INK, align="mid")
    g.save()

    g = Panel("history", 167)
    rows = [r for r in read("annual_events") if 2016 <= int(r["year"]) <= 2025]
    assert len(rows) == 10
    for t in range(0, 5000, 1000):
        g.line(34, 144-t*.026, 460, 144-t*.026)
        g.label(31, 147-t*.026, f"{t:,}", align="right")
    g.label(34, 11, "Recorded payloads by launch year", INK, bold=True)
    for i, r in enumerate(rows):
        n = int(r["payload_launch_all_centers"])
        x, h = 55+i*42.5, n*.026
        g.rect(x-13, 144-h, 26, h, GRAY if i < 5 else TEAL)
        g.label(x, 139-h, f"{n:,}", INK, align="mid", bold=True)
        g.label(x, 159, r["year"], align="mid")
    g.save()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    composition()
    coverage()
    profiles()
    joint()
    contrasts()
    time_plots()
