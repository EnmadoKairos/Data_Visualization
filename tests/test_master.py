"""Boundary fixtures, independent raw controls and frozen compact evidence."""
import csv
from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from src.data.aggregates import annual, outputs, sensitivity
from src.data.audit import PROJECT_ROOT, sha256_file
from src.data.build_master import build, verify_counts
from src.data.canonical import RULES, harmonize
from src.data.quality import EVIDENCE, catalog_ids, read_inputs

DATES = {"satcat": "2026-10-05", "ucs": "2023-05-01"}


def catalog(*changes):
    defaults = dict(OBJECT_TYPE="PAY", OPS_STATUS_CODE="+", OWNER="TBD",
                    LAUNCH_DATE="2020-01-01", DECAY_DATE=None,
                    ORBIT_CENTER="EA", ORBIT_TYPE="ORB", DATA_STATUS_CODE=None,
                    PERIGEE="400", APOGEE="600", PERIOD="94.6", INCLINATION="90", RCS=None)
    return pd.DataFrame([dict(defaults, NORAD_CAT_ID=str(i), OBJECT_ID=f"2020-001{chr(64+i)}")
                         | change for i, change in enumerate(changes, 1)], dtype="string")


def listings(*numbers):
    return pd.DataFrame([{
        "NORAD Number": i, "COSPAR Number": f"2020-001{chr(64+i)} ",
        "Class of Orbit": "LEo", "Operator/Owner": " Sample ",
        "Country of Operator/Owner": "A/B", "Source Used for Orbital Data": "Estimated",
        "Date of Launch": "2020-01-02", "Perigee (km)": 350, "Apogee (km)": 500,
        "Period (minutes)": 90, "Inclination (degrees)": 45,
    } for i in numbers], dtype=object)


class FixtureTests(unittest.TestCase):
    def test_numeric_keys(self):
        ids = catalog_ids(pd.Series([None, 0, " +5", "1e2", -1, 1.1, "1234567890", "00001",
                                     " 123456 ", 42.0, "000000000"]))
        self.assertEqual(list(ids.dropna()), [1, 123456, 42])

    def test_boundaries(self):
        s = catalog({"APOGEE": "1999"}, {"APOGEE": "2000"},
                    {"PERIGEE": "2000", "APOGEE": "2000"},
                    {"APOGEE": "3600"}, {"DATA_STATUS_CODE": "NEA"},
                    {"PERIGEE": None}, {"PERIGEE": "-1"}, {"APOGEE": "100"}, {})
        m, _ = harmonize(s, listings(1), DATES)
        self.assertEqual(list(m.partition), [
            "contained", "crossing", "above", "crossing", "flagged_elements",
            "invalid_apsides", "invalid_apsides", "invalid_apsides", "contained"])
        self.assertEqual(list(m.altitude_lower_km.dropna()), [1100, 500])
        self.assertEqual(list(m.geometry_review.iloc[4:8]), ["flagged", "missing", "invalid", "invalid"])
        counts = sensitivity(m).set_index("rule").selected
        self.assertEqual(list(counts.loc[["contained", "inclusive", "midpoint", "perigee",
                                         "allow_flagged"]]), [2, 4, 3, 4, 3])

    def test_snapshot_logic_and_status(self):
        s = catalog({"LAUNCH_DATE": "2026-10-06"}, {"DECAY_DATE": "2026-10-05"},
                    {"DECAY_DATE": "2026-10-06"}, {"DECAY_DATE": "2019-12-01"},
                    {"DECAY_DATE": "bad"}, {"LAUNCH_DATE": None},
                    {"ORBIT_CENTER": "MO"}, {"ORBIT_TYPE": "DOC"},
                    {"OPS_STATUS_CODE": "D"}, {"OPS_STATUS_CODE": "?"},
                    {"OPS_STATUS_CODE": None}, {"OBJECT_TYPE": "R/B"},
                    {"OBJECT_TYPE": "DEB"}, {"OPS_STATUS_CODE": "-"},
                    {"OPS_STATUS_CODE": "B"}, {"LAUNCH_DATE": "2026-10-05"})
        m, _ = harmonize(s, listings(2), DATES)
        self.assertEqual(list(m.candidate), [False] * 9 + [True] * 7)
        self.assertEqual(list(m.payload_status.tail(7)),
                         ["unknown", "unknown", "not_applicable", "not_applicable",
                          "nonoperational", "active", "active"])
        self.assertTrue(m.decay_invalid.iloc[4])
        self.assertFalse(m.no_decay.iloc[4])
        self.assertEqual(m.ucs_link.iloc[-1], "no_key")

    def test_identity_conflict_and_unmatched(self):
        s = catalog({}, {}, {}, {}, {}, {"OBJECT_TYPE": "DEB"}, {"DECAY_DATE": "2023-05-01"})
        u = listings(1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9)
        u.loc[3, "COSPAR Number"] = "2020-002X"
        u.loc[4, "COSPAR Number"] = "2020-001D"
        u.loc[6, "Date of Launch"] = "2020-01-03"
        u.loc[10, "NORAD Number"] = "x"
        m, ledger = harmonize(s, u, DATES)
        self.assertEqual(list(ledger.link_reason), [
            "consistent", "exact_repeat", "ambiguous_key", "ambiguous_key",
            "ambiguous_designator", "ambiguous_designator", "launch_gap", "not_payload",
            "outside_window", "no_satcat", "invalid_key"])
        self.assertEqual(list(m.ucs_operator_label.dropna()), ["Sample"])
        self.assertEqual(m.ucs_link.eq("withheld").sum(), 6)
        self.assertEqual(m.ucs_country_label.iloc[0], "A/B")
        self.assertEqual(m.owner_code.iloc[0], "TBD")
        self.assertEqual(m.perigee_km.iloc[0], 400)
        self.assertEqual(len(m), len(s))
        with self.assertRaises(ValueError):
            harmonize(pd.concat([s, s], ignore_index=True), u, DATES)

    def test_no_snapshot_leakage(self):
        s = catalog({"OBJECT_TYPE": "DEB", "DECAY_DATE": "2021-01-01"},
                    {"OBJECT_TYPE": "R/B", "ORBIT_CENTER": "MO"},
                    {"DECAY_DATE": "2020-01-01"}, {"DECAY_DATE": "2026-10-06"})
        m, _ = harmonize(s, listings(1), DATES)
        baseline = annual(m, DATES["satcat"])
        self.assertEqual(baseline.payload_launch_all_centers.sum(), 2)
        self.assertEqual(baseline.rocket_body_launch_all_centers.sum(), 1)
        self.assertEqual(baseline.ea_decay_all_types.sum(), 2)
        self.assertEqual(baseline.loc[baseline.year.eq(2021), "ea_decay_all_types"].item(), 1)
        s["OPS_STATUS_CODE"], s["APOGEE"], s["ORBIT_TYPE"] = "-", "35000", "LAN"
        changed, _ = harmonize(s, listings(2), DATES)
        pd.testing.assert_frame_equal(baseline, annual(changed, DATES["satcat"]))


class SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s, u, cls.d = read_inputs()
        cls.m, cls.u = harmonize(s, u, cls.d)
        cls.public, cls.local = outputs(cls.m, cls.u, cls.d)

    def test_independent_csv_counts(self):
        counts, bands, owners = Counter(), Counter(), Counter()
        with (PROJECT_ROOT / "data/raw/celestrak/satcat_2026-10-05.csv").open(
                encoding="utf-8-sig", newline="") as stream:
            for r in csv.DictReader(stream):
                if (r["ORBIT_CENTER"] != "EA" or r["ORBIT_TYPE"] != "ORB"
                        or r["DECAY_DATE"] or r["OPS_STATUS_CODE"] == "D"
                        or r["DATA_STATUS_CODE"] or not r["APOGEE"] or not r["PERIGEE"]):
                    continue
                a, p = int(r["APOGEE"]), int(r["PERIGEE"])
                if 0 < p <= a < 2000:
                    counts[r["OBJECT_TYPE"]] += 1
                    bands[((p + a) // 200) * 100] += 1
                    if r["OBJECT_TYPE"] == "PAY":
                        owners[r["OWNER"]] += 1
        self.assertEqual(counts, {"PAY": 17470, "R/B": 992, "DEB": 9825, "UNK": 53})
        self.assertEqual(self.m[self.m.leo].OBJECT_TYPE.value_counts().to_dict(), counts)
        bins = self.public["altitude"].groupby("altitude_lower_km").objects.sum()
        self.assertEqual(bins[bins > 0].to_dict(), bands)
        self.assertEqual(self.public["owner_payload"].groupby("owner_code").objects.sum().to_dict(),
                         owners)

    def test_ledger(self):
        checks = verify_counts(self.m, self.u, {**self.public, **self.local})
        self.assertEqual(checks["ucs_consistent"], 7177)
        self.assertEqual(checks["ucs_actors"], 6754)
        self.assertEqual(checks["leo"], 28340)
        self.assertEqual(self.m[self.m.candidate].geometry_review.value_counts().to_dict(),
                         {"missing": 332, "flagged": 474, "eligible": 34101})
        self.assertEqual((self.m.geometry_review.eq("missing") & self.m.elements_flag).sum(), 327)
        self.assertTrue(self.m.loc[self.m.ucs_link != "consistent", "ucs_row"].isna().all())
        self.assertEqual(self.u.ucs_row.nunique(), 7560)
        self.assertEqual(checks | {"rules": RULES,
                                   "snapshots": self.d},
                         json.loads((EVIDENCE / "reconciliation.json").read_text()))

    def test_compact_aggregates(self):
        for name, table in self.public.items():
            with self.subTest(name=name):
                self.assertEqual(table.to_csv(index=False, lineterminator="\n"),
                                 (EVIDENCE / f"{name}.csv").read_text(encoding="utf-8"))

    def test_saved_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            local, evidence = Path(tmp) / "local", Path(tmp) / "summary"
            build(local, evidence)
            manifest = json.loads((local / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest["tables"]), 10)
            for filename, table in manifest["tables"].items():
                folder = local if Path(filename).stem in self.local else evidence
                path = folder / filename
                self.assertEqual(sha256_file(path), table["sha256"])
                with path.open(encoding="utf-8", newline="") as stream:
                    rows = csv.reader(stream)
                    self.assertCountEqual(next(rows), table["columns"])
                    self.assertEqual(sum(1 for _ in rows), table["rows"])
