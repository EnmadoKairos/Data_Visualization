"""M1 diagnostics for the frozen inputs. Run python -m src.data.quality."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from .audit import PROJECT_ROOT, verify_sources

EVIDENCE = PROJECT_ROOT / "results/evidence"
KEY = "NORAD Number"
DESIGNATOR = "COSPAR Number"
OPERATOR = "Operator/Owner"
COUNTRY = "Country of Operator/Owner"
ESTIMATE = "Source Used for Orbital Data"


def read_inputs(root=PROJECT_ROOT):
    sources = {x["id"]: x for x in verify_sources(root)}
    # Preserve literal codes and mixed types. In particular, never infer NA from text.
    sat = pd.read_csv(root / sources["satcat"]["path"], dtype="string",
                      keep_default_na=False, na_values=[""])
    with pd.ExcelFile(root / sources["ucs"]["path"]) as book:
        if book.sheet_names != ["Sheet1", "Sheet2", "Sheet3"]:
            raise ValueError("Recheck workbook layout")
        ucs = pd.read_excel(book, sheet_name="Sheet1", header=0, dtype=object,
                            keep_default_na=False, na_values=[""])
    return sat, ucs, {k: v["snapshot"] for k, v in sources.items()}


def label(x):
    return x.astype("string").str.strip().replace("", pd.NA)


def catalog_ids(x):
    """CelesTrak decimal keys up to nine digits, including integral Excel values."""
    digits = label(x).str.replace(r"\.0+$", "", regex=True)
    parsed = pd.to_numeric(digits.where(digits.str.fullmatch(r"[0-9]{1,9}")),
                           errors="coerce").astype("Int64")
    return parsed.where(parsed.gt(0))


def dates(x):
    """Only ISO dates or Excel datetimes at midnight. Never guess malformed years."""
    text = label(x).str.replace(r" 00:00:00$", "", regex=True)
    parsed = pd.to_datetime(text.where(text.str.fullmatch(r"\d{4}-\d{2}-\d{2}")),
                            format="%Y-%m-%d", errors="coerce")
    return parsed, text.notna() & parsed.isna()


def orbit_checks(low, high, inc, period):
    p, a, i, t = [pd.to_numeric(x, errors="coerce").astype(float)
                  for x in (low, high, inc, period)]
    valid = np.isfinite(p) & np.isfinite(a) & (p > 0) & (a >= p)
    def state(raw, ok):
        return np.select([label(raw).isna(), ~ok], ["missing", "invalid"], default="valid")

    p_state = state(low, np.isfinite(p) & (p > 0))
    a_state = state(high, np.isfinite(a) & (a > 0))
    pair = np.select([(p_state == "missing") | (a_state == "missing"), ~valid],
                     ["missing", "invalid"], default="valid")
    mid = ((a + p) / 2).where(valid)
    # Broad unit/consistency check only. Rounded JPL constants, spherical Earth.
    expected = 2 * np.pi * np.sqrt((6378 + mid)**3 / 398600) / 60
    return pd.DataFrame(dict(
        perigee_km=p, apogee_km=a, midpoint_km=mid,
        perigee_state=p_state, apogee_state=a_state, apsides_state=pair,
        inclination_state=state(inc, i.between(0, 180)),
        period_state=state(period, np.isfinite(t) & (t > 0)),
        apsides_valid=valid, reversed_apsides=a < p,
        inclination_deg=i.where(i.between(0, 180)),
        bad_inclination=label(inc).notna() & ~i.between(0, 180),
        period_minutes=t.where(np.isfinite(t) & (t > 0)),
        period_error_fraction=(t / expected - 1).abs().where(np.isfinite(t) & (t > 0)),
        eccentricity_proxy=((a - p) / (12756 + a + p)).where(valid),
    ))


def sat_checks(s, snapshot):
    launch, bad_launch = dates(s.LAUNCH_DATE)
    decay, bad_decay = dates(s.DECAY_DATE)
    no_decay = label(s.DECAY_DATE).isna()
    earth_orbit = (s.ORBIT_CENTER.eq("EA") & s.ORBIT_TYPE.eq("ORB")).fillna(False)
    flags = pd.DataFrame(dict(
        launch=launch, decay=decay, launch_invalid=bad_launch, decay_invalid=bad_decay,
        launch_in_scope=launch.le(snapshot), decay_before_launch=decay.lt(launch),
        future_decay=decay.gt(snapshot), no_decay=no_decay, earth_orbit=earth_orbit,
        candidate=earth_orbit & no_decay & launch.le(snapshot)
        & ~s.OPS_STATUS_CODE.fillna("").eq("D"),
        elements_flag=label(s.DATA_STATUS_CODE).notna(),
        status_unknown=label(s.OPS_STATUS_CODE).fillna("?").eq("?"),
        rcs_missing=s.RCS.isna(),
    ))
    return pd.concat([flags, orbit_checks(s.PERIGEE, s.APOGEE, s.INCLINATION, s.PERIOD)], axis=1)


def ucs_checks(u):
    launch, bad = dates(u["Date of Launch"])
    flags = pd.DataFrame(dict(
        launch=launch, launch_invalid=bad, exact_repeat=u.duplicated(),
        designator=label(u[DESIGNATOR]).str.upper(),
        orbit_label=label(u["Class of Orbit"]).str.upper(),
        estimated=label(u[ESTIMATE]).eq("Estimated").fillna(False),
        operator_label=label(u[OPERATOR]), country_label=label(u[COUNTRY])))
    return pd.concat([flags, orbit_checks(u["Perigee (km)"], u["Apogee (km)"],
                                        u["Inclination (degrees)"], u["Period (minutes)"])], axis=1)


def compare_records(s, u, sf, uf, asof):
    """One row per workbook row, including repeats. Record all independent conflicts."""
    keys, pieces = catalog_ids(s.NORAD_CAT_ID), label(s.OBJECT_ID).str.upper()
    if keys.isna().any() or not keys.is_unique or pieces.isna().any() or not pieces.is_unique:
        raise ValueError("SATCAT requires unique catalog numbers and designators")
    ids = catalog_ids(u[KEY])
    other = pd.DataFrame(dict(norad=keys, sat_designator=pieces,
                              sat_type=s.OBJECT_TYPE, sat_launch=sf.launch, sat_decay=sf.decay))
    j = pd.DataFrame(dict(norad=ids)).join(other.set_index("norad"), on="norad",
                                           validate="many_to_one")
    distinct = ~uf.exact_repeat
    for field, column in [("key", ids), ("designator", uf.designator)]:
        unique_rows = column[distinct].dropna()
        j[f"ambiguous_{field}"] = column.isin(unique_rows[unique_rows.duplicated(False)])
    j["designator_match"] = uf.designator.eq(j.sat_designator).fillna(False)
    j["launch_gap_days"] = (uf.launch - j.sat_launch).dt.days.abs().astype("Int64")
    j["outside_ucs_window"] = j.sat_launch.gt(asof) | j.sat_decay.le(asof) | uf.launch.gt(asof)
    j["link_reason"] = np.select([
        uf.exact_repeat, ids.isna(), j.sat_type.isna(), j.ambiguous_key,
        j.ambiguous_designator, ~j.designator_match, j.sat_type.fillna("").ne("PAY"),
        j.outside_ucs_window, j.launch_gap_days.isna(), j.launch_gap_days.gt(1).fillna(False)
    ], ["exact_repeat", "invalid_key", "no_satcat", "ambiguous_key",
        "ambiguous_designator", "designator_conflict", "not_payload",
        "outside_window", "date_unavailable", "launch_gap"], default="consistent")
    return j


def strata(s, f):
    base = f[f.candidate]
    metrics = pd.DataFrame(dict(
        rows=1, invalid_apsides=~base.apsides_valid, elements_flag=base.elements_flag,
        missing_inclination=base.inclination_deg.isna(), missing_rcs=base.rcs_missing,
        status_unknown=base.status_unknown,
        clear_geometry=base.apsides_valid & ~base.elements_flag,
        period_outlier=base.period_error_fraction.gt(.05)))
    parts = []
    for field in ("OBJECT_TYPE", "OPS_STATUS_CODE", "OWNER", "launch_decade"):
        groups = ((base.launch.dt.year // 10 * 10).astype(str) if field == "launch_decade"
                  else s.loc[base.index, field].fillna("blank"))
        group = metrics.groupby(groups, dropna=False).sum()
        if group.rows.sum() != len(base):
            raise ValueError("Lost coverage stratum")
        parts.append(group.rename_axis("value").reset_index().assign(dimension=field))
    return pd.concat(parts, ignore_index=True)


def inventory(raw, source):
    rows = []
    for name, x in raw.items():
        clean = label(x)
        rows.append(dict(source=source, field=name, rows=len(x), blank=clean.isna().sum(),
                         distinct=clean.nunique(), trimmed=(x.astype("string") != clean).sum(),
                         types=" ".join(sorted({type(v).__name__ for v in x.dropna()}))))
    return pd.DataFrame(rows)


def workbook_strata(u, uf, j):
    metrics = pd.DataFrame(dict(
        rows=1, estimated=uf.estimated, missing_orbit_source=label(u[ESTIMATE]).isna(),
        no_lifetime=u["Expected Lifetime (yrs.)"].isna(),
        no_launch_mass=u["Launch Mass (kg.)"].isna(),
        period_checked=uf.period_error_fraction.notna(),
        period_outlier=uf.period_error_fraction.gt(.05),
        invalid_apsides=~uf.apsides_valid, consistent_link=j.link_reason.eq("consistent")))
    parts = []
    for name, group in {
        "orbit_label": uf.orbit_label, "estimated": uf.estimated.astype(str),
        "launch_decade": (uf.launch.dt.year // 10 * 10).astype("Int64").astype("string"),
        "operator": uf.operator_label.where(uf.operator_label.map(
            uf.operator_label.value_counts()).ge(50), "other (<50 rows)"),
    }.items():
        part = metrics.groupby(group.fillna("unknown")).sum()
        parts.append(part.rename_axis("value").reset_index().assign(dimension=name))
    return pd.concat(parts, ignore_index=True)


def counts(**items):
    return {k: int(v.sum()) for k, v in items.items()}


def frequencies(x):
    return {str(k): int(n) for k, n in x.fillna("blank").value_counts().items()}


def diagnostics(s, u, dates_by_source):
    sf, uf = sat_checks(s, dates_by_source["satcat"]), ucs_checks(u)
    j = compare_records(s, u, sf, uf, dates_by_source["ucs"])
    c = sf[sf.candidate]
    leo = uf.orbit_label.eq("LEO")
    fy = s.OBJECT_NAME.str.startswith("FENGYUN 1C DEB") & s.OBJECT_TYPE.eq("DEB")
    ecc = pd.to_numeric(u.Eccentricity, errors="coerce")
    summary = {
        "snapshots": dates_by_source,
        "date_ranges": {name: [str(x.min().date()), str(x.max().date())]
                        for name, x in [("sat_launch", sf.launch), ("sat_decay", sf.decay),
                                        ("ucs_launch", uf.launch)]},
        "last_launch_with_rcs": s.LAUNCH_DATE[s.RCS.notna()].max(),
        "last_number_with_rcs": int(pd.to_numeric(s.NORAD_CAT_ID[s.RCS.notna()]).max()),
        "satcat_all": counts(
            blank_decay=sf.no_decay, earth_orb=sf.earth_orbit,
            earth_orb_with_decay=sf.earth_orbit & ~sf.no_decay,
            decay_D_disagree=s.OPS_STATUS_CODE.fillna("").eq("D") != ~sf.no_decay,
            invalid_launch=sf.launch_invalid, invalid_decay=sf.decay_invalid,
            missing_launch=sf.launch.isna(), future_launch=sf.launch.gt(dates_by_source["satcat"]),
            decay_before_launch=sf.decay_before_launch, future_decay=sf.future_decay,
            same_day=sf.launch.eq(sf.decay), six_plus_digits=s.NORAD_CAT_ID.str.len().ge(6),
            launch_from_2018=sf.launch.ge("2018-01-01"),
            rcs_from_2018=sf.launch.ge("2018-01-01") & s.RCS.notna(),
            designator_repeat=s.OBJECT_ID.duplicated(),
            designator_year_mismatch=s.OBJECT_ID.str[:4].ne(s.LAUNCH_DATE.str[:4]),
            nonpay_plus=s.OBJECT_TYPE.ne("PAY") & s.OPS_STATUS_CODE.eq("+"),
            candidate=sf.candidate),
        "catalog_launch_dates_fengyun_prefix": frequencies(s.LAUNCH_DATE[fy]),
        "satcat_codes": {k: frequencies(s[k]) for k in [
            "ORBIT_CENTER", "ORBIT_TYPE", "OBJECT_TYPE", "OPS_STATUS_CODE", "DATA_STATUS_CODE"]},
        "candidate": counts(
            invalid=~c.apsides_valid, reversed=c.reversed_apsides,
            flagged_elements=c.elements_flag, flagged_valid=c.elements_flag & c.apsides_valid,
            inclination_invalid=c.bad_inclination, period_checked=c.period_error_fraction.notna(),
            period_error_gt_5pct=c.period_error_fraction.gt(.05),
            period_error_gt_1pct=c.period_error_fraction.gt(.01),
            eccentricity_ge_0_1=c.eccentricity_proxy.ge(.1)),
        "ucs_all": counts(
            exact_repeat=uf.exact_repeat, launch_invalid=uf.launch_invalid,
            launch_blank=u["Date of Launch"].isna(), future_launch=uf.launch.gt(dates_by_source["ucs"]),
            estimated=uf.estimated, estimated_leo=uf.estimated & leo, label_leo=leo,
            leo_invalid=leo & ~uf.apsides_valid, leo_apogee_ge_2000=leo & uf.apogee_km.ge(2000),
            nonleo_contained=~leo & uf.apsides_valid & uf.apogee_km.lt(2000),
            reversed=uf.reversed_apsides, inclination_invalid=uf.bad_inclination,
            eccentricity_out_of_range=(ecc.lt(0) | ecc.ge(1)),
            period_checked=uf.period_error_fraction.notna(),
            period_error_gt_5pct=uf.period_error_fraction.gt(.05),
            period_error_gt_1pct=uf.period_error_fraction.gt(.01),
            registry_NR_prefix=label(u["Country/Org of UN Registry"]).str.startswith("NR"),
            padded_operator=uf.operator_label.ne(u[OPERATOR])),
        "ucs_classes_raw": frequencies(u["Class of Orbit"]),
        "link_reasons_all_rows_ordered": frequencies(j.link_reason),
        "independent_checks_after_exact_repeats": counts(
            **{name: mask & ~uf.exact_repeat for name, mask in dict(
                ambiguous=j.ambiguous_key, ambiguous_designator=j.ambiguous_designator,
                designator_disagree=~j.designator_match, not_payload=j.sat_type.ne("PAY"),
                late_launch=j.sat_launch.gt(dates_by_source["ucs"]),
                early_decay=j.sat_decay.le(dates_by_source["ucs"]),
                gap_gt_1=j.launch_gap_days.gt(1), exact_day=j.launch_gap_days.eq(0),
                one_day=j.launch_gap_days.eq(1)).items()}),
    }
    states = []
    for source, frame in [("satcat_candidates", c), ("ucs_all", uf)]:
        flag = frame.elements_flag.map({True: "flagged", False: "clear"}) if source == "satcat_candidates" else "not_applicable"
        for field in ("perigee", "apogee", "apsides", "inclination", "period"):
            table = frame.assign(flag=flag, state=frame[field + "_state"])
            counts_by_state = table.groupby(["flag", "state"]).size().reset_index(name="rows")
            states.append(counts_by_state.assign(source=source, parameter=field))
    return summary, {"parameter_states": pd.concat(states, ignore_index=True),
                     "coverage": strata(s, sf), "ucs_coverage": workbook_strata(u, uf, j),
                     "fields": pd.concat([inventory(s, "satcat"), inventory(u, "ucs")])}


def save_json(path, data):
    path.write_text(json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8", newline="\n")


def main():
    report, tables = diagnostics(*read_inputs())
    EVIDENCE.mkdir(exist_ok=True, parents=True)
    save_json(EVIDENCE / "quality.json", report)
    for name, df in tables.items():
        df.to_csv(EVIDENCE / f"{name}.csv", index=False, lineterminator="\n")
    print("Quality checks complete", report["link_reasons_all_rows_ordered"])


if __name__ == "__main__":
    main()
