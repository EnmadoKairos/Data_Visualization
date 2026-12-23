"""Optional diagnostic QF01. Run after quality with Pillow >=10.1."""
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

from .quality import EVIDENCE


def plot(groups):
    data = groups[groups.dimension == "launch_decade"]
    im = Image.new("RGB", (1100, 266 + 45 * len(data)), "#ffffff")
    draw = ImageDraw.Draw(im)
    ink, muted = "#172f42", "#425868"

    def write(x, y, text, size=19, color=ink, anchor="lm"):
        draw.text((x, y), text, font=ImageFont.load_default(size=size), fill=color, anchor=anchor)

    write(38, 42, "Where orbital metadata runs out", 33)
    write(38, 84, "Share missing or excluded within each launch cohort of Earth-orbit candidates", 21)
    write(38, 142, "Launch")
    write(218, 142, "Objects", anchor="rm")
    specs = [(260, "Radar cross section missing", "#9d4929"),
             (680, "Apsides unusable or flagged", "#14665f")]
    for x, title, _ in specs:
        write(x, 142, title)
    for k, row in enumerate(data.itertuples()):
        y = 185 + 45 * k
        write(38, y, f"{row.value}s")
        write(218, y, f"{row.rows:,}", anchor="rm")
        for (x, _, color), n in zip(specs, (row.missing_rcs, row.rows - row.clear_geometry)):
            rate = n / row.rows
            draw.rectangle((x, y - 7, x + 280, y + 7), fill="#e7ecee")
            if rate:
                draw.rectangle((x, y - 7, x + round(rate * 280), y + 7), fill=color)
            write(x + 366, y, f"{rate:.1%}", anchor="rm")
    write(38, im.height - 61, "Both scales run from 0 to 100%. SATCAT, 5 October 2026. First and last decades are partial.", 17, muted)
    write(38, im.height - 31, "Cohorts use catalog launch dates, including parent launches for fragments. They describe the snapshot.", 17, muted)
    return im


if __name__ == "__main__":
    plot(pd.read_csv(EVIDENCE / "coverage.csv", dtype={"value": str})).save(EVIDENCE / "coverage.png")
