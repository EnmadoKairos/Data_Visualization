"""Separate midpoint assignments, altitude intervals and idealized time fractions."""
import numpy as np
import pandas as pd

from src.data.canonical import LIMIT, WIDTH


def below(perigee, apogee, h, radius=6378.):
    """Fraction strictly below h for a fixed two-body ellipse. Inputs in km."""
    p, a = np.broadcast_arrays(np.asarray(perigee, float), np.asarray(apogee, float))
    if radius <= 0 or not (np.isfinite(p) & np.isfinite(a) & (p > 0) & (a >= p)).all():
        raise ValueError("Invalid apsides or reference radius")
    mid, half = (p + a) / 2, (a - p) / 2
    # r = a_sma (1 - e cos E). Integrate both symmetric passages by mean anomaly.
    cosine = (mid - h) / np.where(half == 0, 1, half)
    angle = np.arccos(cosine.clip(-1, 1))
    fraction = (angle - half / (mid + radius) * np.sin(angle)) / np.pi
    return np.where(h <= p, 0., np.where(h >= a, 1., fraction))


def interval(x, lo, hi):
    p, a = x.perigee_km, x.apogee_km
    if hi <= lo:
        raise ValueError("Expected a positive-width interval")
    return dict(lower=lo, upper=hi, population=len(x),
                whole=((p >= lo) & (a < hi)).sum(),
                midpoint=((x.midpoint_km >= lo) & (x.midpoint_km < hi)).sum(),
                touches=((p < hi) & (a >= lo)).sum(),
                time_sum=(below(p, a, hi) - below(p, a, lo)).sum())


def profiles(leo):
    rows, spans, joints, peaks, ribbons = [], [], [], [], []
    for kind, x in leo.groupby("object_type"):
        grid = [interval(x, h, h + WIDTH) for h in range(0, LIMIT, WIDTH)]
        if sum(r["midpoint"] for r in grid) != len(x) or not np.isclose(
                sum(r["time_sum"] for r in grid), len(x), rtol=0, atol=1e-7):
            raise ValueError("Incomplete altitude profile")
        for r in grid + [interval(x, 700, 900)]:
            rows.append(dict(kind=kind, **r))
        # A median interval per equal-count slice, not a row sampled for its appearance.
        if kind in ("payload", "debris"):
            ordered = x.sort_values(["midpoint_km", "norad"])
            slices = ordered.groupby(100 * np.arange(len(x)) // len(x))
            band = slices[["perigee_km", "midpoint_km", "apogee_km"]].median()
            band["n"] = slices.size()
            ribbons.append(band.rename_axis("slice").reset_index().assign(kind=kind))
        span = x.apogee_km - x.perigee_km
        spans.append(dict(kind=kind, n=len(x), median=span.median(), p90=span.quantile(.9),
                          ge100=span.ge(100).sum(), median_e=x.eccentricity_proxy.median(),
                          spanning_bins=((x.apogee_km // WIDTH) != (x.perigee_km // WIDTH)).sum()))
        good = x.dropna(subset=["inclination_deg"])
        axes = pd.DataFrame(dict(altitude=good.altitude_lower_km.astype(int),
                                 inclination=(good.inclination_deg // 5 * 5).clip(upper=175).astype(int)))
        cells = axes.groupby(["altitude", "inclination"]).size().reset_index(name="objects")
        joints.append(cells.assign(kind=kind, measured=len(good), missing=len(x) - len(good)))
        for width in (50, 100, 200):
            for shift in (0, width // 2):
                counts = ((x.midpoint_km - shift) // width * width + shift).value_counts()
                for lower in sorted(counts[counts.eq(counts.max())].index):
                    peaks.append(dict(kind=kind, width=width, offset=shift, lower=int(lower),
                                      count=counts.max(), n=len(x)))
    return {"profiles": pd.DataFrame(rows), "spans": pd.DataFrame(spans),
            "joint": pd.concat(joints, ignore_index=True), "peaks": pd.DataFrame(peaks),
            "ribbons": pd.concat(ribbons, ignore_index=True) if ribbons else pd.DataFrame()}


def boundary(m):
    """An object can traverse LEO for only part of its orbit. Keep sums separate."""
    rows, dist = [], []
    for kind, x in m[m.partition.isin(["contained", "crossing"])].groupby("object_type"):
        c = x[x.partition.eq("crossing")]
        p, a = c.perigee_km, c.apogee_km
        f = below(p, a, LIMIT)
        rows.append(dict(kind=kind, contained=len(x)-len(c), crossing=len(c),
                         apogee_ge_10000=a.ge(10000).sum(), midpoint_lt_2000=c.midpoint_km.lt(LIMIT).sum(),
                         median_e=c.eccentricity_proxy.median(), median_apogee=a.median(),
                         median_perigee=p.median(), median_fraction=np.median(f) if len(f) else None,
                         fraction_lt_10pct=(f < .1).sum(), fraction_gt_50pct=(f > .5).sum(),
                         above40000=a.gt(40000).sum(), time_sum_le40000=f[a.le(40000)].sum(),
                         time_sum=f.sum(), radius6371=below(p, a, LIMIT, 6371).sum(),
                         below1999=below(p, a, LIMIT-1).sum(), below2001=below(p, a, LIMIT+1).sum()))
        for i, count in enumerate(np.histogram(f, bins=np.arange(21)/20)[0]):
            dist.append(dict(kind=kind, lower_pct=5*i, objects=count))
    return {"boundary": pd.DataFrame(rows), "crossing_time": pd.DataFrame(dist)}


def contrasts(m):
    """Stress tests of the two focal altitude ranges across plausible subsets."""
    rows = []
    for kind, lo, hi in [("payload", 400, 500), ("debris", 700, 900)]:
        base = m[m.object_type.eq(kind) & m.candidate & m.apsides_valid]
        x = base[base.leo]
        cases = dict(primary=x, allow_flagged=base[base.apogee_km.lt(LIMIT)],
                     perigee_rule=base[base.geometry_eligible & base.perigee_km.lt(LIMIT)],
                     inclination95_100=x[x.inclination_deg.between(95, 100, inclusive="left")],
                     span_lt100=x[(x.apogee_km - x.perigee_km).lt(100)])
        if kind == "payload":
            cases.update(no_starlink=x[~x.OBJECT_NAME.str.startswith("STARLINK-")],
                         active=x[x.payload_status.eq("active")],
                         plus_only=x[x.OPS_STATUS_CODE.eq("+")], no_us=x[x.owner_code.ne("US")])
            restricted = cases["no_starlink"]
        else:
            ids = x.OBJECT_ID.str[:8]
            for group in ids.value_counts().nlargest(5).index:
                cases["without_" + group] = x[ids.ne(group)]
            cases["without_top5"] = x[~ids.isin(ids.value_counts().nlargest(5).index)]
            restricted = cases["without_" + ids.value_counts().index[0]]
        cases["inclination95_100_without_dominant"] = restricted[
            restricted.inclination_deg.between(95, 100, inclusive="left")]
        for name, y in cases.items():
            modes = (y.midpoint_km // WIDTH * WIDTH).value_counts()
            rows.append(dict(kind=kind, rule=name, **interval(y, lo, hi),
                             peak100_lower=min(modes.index[modes == modes.max()]),
                             peak100_n=modes.max()))
    return pd.DataFrame(rows)
