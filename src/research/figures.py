"""M3 editorial studies and diagnostic figure, from regenerated aggregate tables."""
from functools import lru_cache

import pandas as pd
from PIL import Image, ImageDraw, ImageFont

from .discovery import OUT
from src.data.quality import EVIDENCE

INK, MUTED, GRID = "#182f39", "#47616a", "#cbd4d2"
SEA, RUST = "#006c73", "#ad4525"
PAPER = "#faf9f4"
WIDTH = 1400


@lru_cache(None)
def font(size):
    return ImageFont.load_default(size=size)


def sheet(height, name, title, intro):
    page = Image.new("RGB", (WIDTH, height), PAPER)
    d = ImageDraw.Draw(page)

    def label(x, y, value, size=21, color=INK, anchor="lm"):
        box = d.textbbox((x, y), value, font=font(size), anchor=anchor)
        if box[0] < 0 or box[2] >= WIDTH or box[1] < 0 or box[3] >= height:
            raise ValueError(f"Outside canvas: {value}")
        d.text((x, y), value, font=font(size), fill=color, anchor=anchor)

    d.rectangle((0, 0, WIDTH, 9), INK)
    label(58, 52, name, 19, SEA)
    label(1342, 52, "SATCAT     /     05 OCT 2026", 19, MUTED, "rm")
    label(55, 119, title, 58)
    label(58, 181, intro, 24, MUTED)
    d.line((58, 219, 1342, 219), INK, 2)
    return page, d, label


def table(name):
    return pd.read_csv(OUT / (name + ".csv"))


def atlas():
    page, d, t = sheet(1330, "A     /     ALTITUDE", "How high is an orbit?",
                       "Take the altitude halfway between an orbit's lowest and highest points. How much does that one number hide?")
    profiles, spans, ribbons = table("profiles"), table("spans"), table("ribbons")
    t(58, 259, "01     Share of each population by midpoint altitude", 27)
    t(1342, 259, "100 km bands    /    common scale", 19, MUTED, "rm")
    for x, kind, color in [(110, "payload", SEA), (790, "debris", RUST)]:
        prof = profiles[profiles.kind.eq(kind)]
        bins = prof[prof.upper - prof.lower == 100]
        span = spans[spans.kind.eq(kind)].iloc[0]
        t(x, 318, "Payloads" if kind == "payload" else "Debris", 30, color)
        t(x+540, 318, f"{int(span.n):,} objects", 21, MUTED, "rm")
        for tick in [0, 20, 40, 60]:
            y = 557 - 3*tick
            d.line((x, y, x+540, y), GRID, 1)
            t(x-10, y, f"{tick}%", 16, MUTED, "rm")
        peak = bins.midpoint.max()
        for row in bins.itertuples():
            left, share = x+27*row.lower/100, row.midpoint/row.population
            if row.midpoint:
                d.rectangle((left+1, 557-300*share, left+25, 557), fill=color)
            if row.midpoint == peak:
                t(left+13, 537-300*share, f"{share:.1%} at {row.lower}-{row.upper} km", 18, color, "mm")
        for y in (577, 955):
            for h in range(0, 2001, 500):
                t(x+h*.27, y, f"{h:,}", 17, MUTED, "mm")
        for h in range(0, 2001, 500):
            d.line((x+h*.27, 716, x+h*.27, 928), GRID)
        for row in ribbons[ribbons.kind.eq(kind)].itertuples():
            y = 721 + 2*row.slice
            d.line((x+row.perigee_km*.27, y, x+row.apogee_km*.27, y), color)
            dot = x+row.midpoint_km*.27
            d.line((dot-1, y, dot+1, y), INK, 2)
        t(x, 1018, f"{int(span['median'])} km", 42, color)
        t(x+540, 1018, f"{span.ge100/span.n:.1%} span at least 100 km", 21, INK, "rm")
        t(x, 1058, "Median span", 19, MUTED)
    t(58, 643, "02     From perigee to apogee", 27)
    t(58, 686, "Each row groups about 1% of its population, sorted by midpoint. Lines join median endpoints. Dark marks show median midpoints.", 19, MUTED)
    d.line((58, 1101, 1342, 1101), INK, 2)
    t(58, 1146, "What changes if we count every orbit that reaches a band?", 30)
    r = profiles[(profiles.kind == "debris") & (profiles.lower == 700) & (profiles.upper == 900)].iloc[0]
    t(58, 1197, f"At 700 to 900 km, {int(r.whole):,} debris orbits stay inside, {int(r.midpoint):,} have midpoints inside and {int(r.touches):,} reach the band.", 23, RUST)
    t(58, 1260, "Both horizontal axes show altitude in km. Rows are summaries, not individual trajectories. Bands exclude their upper edge.", 18, MUTED)
    t(58, 1293, "Orbits entirely below 2,000 km with unflagged geometry. Rocket bodies and unknown types are outside this comparison.", 18, MUTED)
    return page


def line_study():
    page, d, t = sheet(1300, "B     /     BOUNDARY", "Who crosses the 2,000 km line?",
                       "An orbit can enter low Earth orbit and spend most of its time above it. Rocket bodies make the distinction visible.")
    b = table("boundary").set_index("kind")
    r = b.loc["rocket_body"]
    t(58, 265, "01     How much does the count grow if we include crossings?", 27)
    for k, kind in enumerate(["payload", "debris", "rocket_body"]):
        row = b.loc[kind]
        y = 338 + k*79
        t(58, y, kind.replace("_", " ").capitalize(), 23)
        t(465, y, f"{int(row.contained):,} contained", 20, MUTED, "rm")
        t(660, y, f"+ {int(row.crossing):,} crossing", 20, INK, "rm")
        increase = row.crossing / row.contained
        d.rectangle((705, y-14, 705+800*increase, y+14), RUST)
        t(725+800*increase, y, f"+{increase:.1%}", 23, RUST)
    t(58, 555, "Bar length shows the increase relative to each contained population. All 53 unknown-type records in this comparison are contained.", 18, MUTED)
    d.line((58, 603, 1342, 603), INK, 2)
    t(58, 649, f"02     How long do the {int(r.crossing)} crossing rocket bodies spend below the line?", 27)
    values = table("crossing_time").query("kind == 'rocket_body'")
    t(58, 695, "Number of rocket bodies", 19, MUTED)
    t(492, 760, f"{int(r.fraction_lt_10pct)} of {int(r.crossing)}", 45, RUST)
    t(492, 811, "spend less than a tenth of each modeled orbit below 2,000 km.", 22)
    t(492, 862, f"At the other extreme, {int(r.fraction_gt_50pct)} spend more than half of it there.", 20, MUTED)
    for count in range(0, 301, 100):
        y = 1038 - count
        d.line((116, y, 1296, y), GRID)
        t(102, y, str(count), 17, MUTED, "rm")
    for row in values.itertuples():
        x = 116 + 59*row.lower_pct/5
        if row.objects:
            d.rectangle((x+2, 1038-row.objects, x+56, 1038), RUST if row.lower_pct < 10 else INK)
        if row.lower_pct < 10:
            t(x+29, 1057-row.objects, str(row.objects), 19, "#ffffff", "mm")
    for f in range(0, 101, 10):
        t(116+11.8*f, 1066, f"{f}%", 17, MUTED, "mm")
    t(706, 1111, "Estimated fraction of one orbit below 2,000 km", 21, INK, "mm")
    d.line((58, 1157, 1342, 1157), INK, 2)
    t(58, 1203, "Crossings have perigee below 2,000 km and apogee at or above it. Counts include only unflagged, valid geometry.", 19, MUTED)
    t(58, 1243, "Time is a two-body estimate from catalog heights. It describes an idealized orbit and cannot establish present position or risk.", 19, MUTED)
    return page


def context():
    page, d, t = sheet(1320, "C     /     EXPLORATORY CHECKS", "What survives a closer look?",
                       "Payloads and debris cluster at different altitudes even within the same inclination range.")
    t(58, 258, "01     Objects by midpoint altitude and inclination", 26)
    joint = table("joint")
    palette = ["#ecefeb", "#c6e1de", "#83c6bf", "#439d9e", "#096970", "#1a3442"]
    for i, key in enumerate(["0", "1-9", "10-49", "50-199", "200-999", "1,000+"]):
        left = 600+i*127
        d.rectangle((left, 288, left+20, 308), palette[i])
        t(left+28, 298, key, 16, MUTED)
    for k, x in [("payload", 113), ("debris", 789)]:
        cells = joint[joint.kind.eq(k)]
        t(x, 342, f"{'Payloads' if k=='payload' else 'Debris'}    /    {int(cells.objects.sum()):,}", 23)
        d.rectangle((x, 375, x+539, 734), palette[0])
        for r in cells.itertuples():
            left, bottom = x+27*(r.altitude//100), 735-2*r.inclination
            col = palette[sum(r.objects >= n for n in (1, 10, 50, 200, 1000))]
            d.rectangle((left, bottom-10, left+25, bottom-2), col)
        for tick in range(0,181,30):
            t(x-10, 735-2*tick, f"{tick}°", 17, MUTED, "rm")
        for h in range(0,2001,500):
            t(x+h*.27, 759, f"{h:,}", 17, MUTED, "mm")
    t(700, 802, "Each cell covers 100 km horizontally and 5 degrees vertically. Color shows catalog counts.", 19, MUTED, "mm")
    d.line((58, 842, 1342, 842), INK, 2)
    t(58, 888, "02     Payloads by launch year", 25)
    t(763, 888, "03     Unknown payload status", 25)
    events = pd.read_csv(EVIDENCE / "annual_events.csv").query("2016 <= year <= 2025")
    for tick in (0, 2000, 4000):
        y = 1153-.048*tick
        d.line((126, y, 665, y), GRID)
        t(115, y, f"{tick:,}", 16, MUTED, "rm")
    for i, row in enumerate(events.itertuples()):
        x = 126 + i*54
        d.rectangle((x+4, 1153-.048*row.payload_launch_all_centers, x+48, 1153), SEA)
        t(x+26, 1174, str(row.year), 15, MUTED, "mm")
    status = table("status").query("dimension == 'launch_decade'")
    for i, row in enumerate(status.itertuples()):
        y = 938 + i*32
        t(763, y, row.group+"s", 18)
        d.rectangle((860, y-7, 1130, y+7), "#e8e7df")
        if row.unknown:
            d.rectangle((860, y-7, 860+270*row.unknown/row.n, y+7), RUST)
        t(1342, y, f"{row.unknown:,} / {row.n:,}", 18, INK, "rm")
    t(58, 1227, "All catalog centers and statuses. The partial year 2026 is excluded.", 17, MUTED)
    t(763, 1227, "Bars show 0 to 100% within each launch decade.", 17, MUTED)
    t(58, 1273, "Panels 1 and 3 use contained orbits in this snapshot. Panel 2 counts payload records, not missions or a historical LEO population.", 18, MUTED)
    return page


if __name__ == "__main__":
    for name, plot in [("altitude", atlas), ("boundary", line_study), ("context", context)]:
        plot().save(OUT / f"{name}.png")
        print("Rendered", name)
