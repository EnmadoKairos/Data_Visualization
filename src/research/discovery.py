"""Regenerate compact M3 analyses with python -m src.research.discovery."""
import pandas as pd

from src.data.canonical import harmonize
from src.data.quality import EVIDENCE, read_inputs
from .geometry import boundary, contrasts, profiles

OUT = EVIDENCE / "m3"


def concentration(frame, cols):
    counts = frame.groupby(cols, dropna=False).size().sort_values(ascending=False)
    return dict(n=len(frame), labels=len(counts), leader="/".join(map(str, counts.index[0]))
                if len(cols) > 1 else counts.index[0], top1=counts.iloc[0],
                top3=counts.head(3).sum(), top10=counts.head(10).sum(),
                hhi=((counts / len(frame)) ** 2).sum())


def actors(m, u):
    payload = m[m.object_type.eq("payload") & m.candidate]
    x = payload[payload.leo]
    cases = dict(primary=x, active=x[x.payload_status.eq("active")],
                 plus_only=x[x.OPS_STATUS_CODE.eq("+")], no_tbd=x[x.owner_code.ne("TBD")],
                 no_starlink=x[~x.OBJECT_NAME.str.startswith("STARLINK-")],
                 allow_flagged=payload[payload.apsides_valid & payload.apogee_km.lt(2000)],
                 perigee_rule=payload[payload.geometry_eligible & payload.perigee_km.lt(2000)])
    rows = [dict(source="SATCAT", unit="owner", rule=k, **concentration(y, ["owner_code"]))
            for k, y in cases.items()]
    listings = u[u.eligible_listing & u.orbit_label.eq("LEO")]
    for k, y in [("standalone", listings), ("linked", listings[listings.link_reason.eq("consistent")])]:
        for unit, cols in [("country", ["country_label"]),
                           ("country_operator", ["country_label", "operator_label"])]:
            rows.append(dict(source="UCS", unit=unit, rule=k, **concentration(y, cols)))
    masks = []
    for pop, z in [("all", m[m.candidate]), ("payload", payload)]:
        for actor, y in [("US", z[z.owner_code.eq("US")]), ("other", z[z.owner_code.ne("US")])]:
            masks.append(dict(population=pop, group=actor, candidates=len(y),
                              missing=y.geometry_review.eq("missing").sum(),
                              invalid=y.geometry_review.eq("invalid").sum(),
                              flagged_valid=y.geometry_review.eq("flagged").sum(),
                              excluded=(~y.geometry_eligible).sum(), primary=y.leo.sum()))
    return {"concentration": pd.DataFrame(rows), "exclusions": pd.DataFrame(masks)}


def cohorts(leo):
    payload = leo[leo.object_type.eq("payload")]
    flags = pd.DataFrame(dict(n=1, active=payload.payload_status.eq("active"),
                              nonoperational=payload.payload_status.eq("nonoperational"),
                              unknown=payload.payload_status.eq("unknown"),
                              starlink=payload.OBJECT_NAME.str.startswith("STARLINK-")))
    owner = payload.owner_code.where(payload.owner_code.isin(["US", "CIS", "PRC", "UK"]), "other")
    year = payload.launch.dt.year
    parts = []
    for dimension, key in [("owner", owner), ("launch_decade", year // 10 * 10),
                           ("altitude", payload.altitude_lower_km),
                           ("named_group", flags.starlink.map({True: "STARLINK-", False: "other"}))]:
        part = flags.groupby(key, dropna=False).sum().reset_index(names="group")
        if part.n.sum() != len(payload):
            raise ValueError("Incomplete status breakdown")
        parts.append(part.assign(dimension=dimension))
    cohorts = leo.groupby([leo.launch.dt.year // 10 * 10, "object_type"]).size()
    return {"status": pd.concat(parts, ignore_index=True),
            "cohorts": cohorts.rename_axis(["launch_decade", "kind"]).reset_index(name="objects")}


def history(m, cutoff):
    """Retrospective all-center, all-status PAY. Keep launch groups distinct from missions."""
    pay = m[m.OBJECT_TYPE.eq("PAY") & m.launch.le(cutoff)]
    rows = []
    for start, end in [(2016, 2020), (2021, 2025), (2019, 2019), (2025, 2025)]:
        x = pay[pay.launch.dt.year.between(start, end)]
        counts = x.OBJECT_ID.str[:8].value_counts()
        rows.append(dict(start=start, end=end, payloads=len(x), designator_groups=len(counts),
                         median_per_group=counts.median(), groups_ge10=counts.ge(10).sum(),
                         payloads_in_ge10=counts[counts.ge(10)].sum(),
                         without_starlink=(~x.OBJECT_NAME.str.startswith("STARLINK-")).sum()))
    return pd.DataFrame(rows)


def analyses(m, u, dates):
    leo = m[m.leo]
    return {**profiles(leo), **boundary(m), "contrasts": contrasts(m),
            **actors(m, u), **cohorts(leo), "history": history(m, dates["satcat"])}


def main():
    s, u, dates = read_inputs()
    tables = analyses(*harmonize(s, u, dates), dates)
    OUT.mkdir(exist_ok=True, parents=True)
    for name, table in tables.items():
        table.to_csv(OUT / f"{name}.csv", index=False, lineterminator="\n", float_format="%.8g")
    print("M3 table rows", {name: len(df) for name, df in tables.items()})


if __name__ == "__main__":
    main()
