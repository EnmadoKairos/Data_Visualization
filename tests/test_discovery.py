"""Analytical invariants, independent checks and M3 figure data contracts."""
import unittest

import numpy as np
import pandas as pd

from src.data.canonical import harmonize
from src.data.quality import EVIDENCE, read_inputs
from src.research.discovery import OUT, analyses, concentration
from src.research.geometry import below, interval


class ModelTests(unittest.TestCase):
    def test_exact_and_reversed_endpoints(self):
        self.assertEqual(below(500, 500, 500), 0)
        self.assertEqual(below(500, 500, 501), 1)
        self.assertEqual(below(499, 500, 500), 1)
        self.assertLess(below(400, 800, 600), .5)
        for p, a in [(800, 400), (0, 400), (np.nan, 800), (400, np.inf)]:
            with self.assertRaises(ValueError):
                below(p, a, 600)

    def test_band_edges(self):
        x = pd.DataFrame(dict(perigee_km=[300, 400, 400, 500], apogee_km=[400, 400, 600, 500]))
        x["midpoint_km"] = (x.perigee_km + x.apogee_km) / 2
        r = interval(x, 400, 500)
        self.assertEqual((r["whole"], r["midpoint"], r["touches"]), (1, 1, 3))
        self.assertTrue(1 < r["time_sum"] < 1.5)
        with self.assertRaises(ValueError):
            interval(x, 400, 400)

    def test_independent_orbital_quadrature(self):
        # Integrate r² d(theta) in true anomaly, independent of mean anomaly code.
        for p, a, height in [(300, 700, 500), (353, 29977, 2000),
                             (120, 592196, 2000), (799, 801, 799.5)]:
            low, high = 6378 + p, 6378 + a
            e = (high - low) / (high + low)
            scale = 2 * low * high / (low + high)
            theta = np.arccos((scale / (6378 + height) - 1) / e)

            def area(end):
                angle = np.linspace(0, end, 10001)
                return np.trapezoid((scale / (1 + e*np.cos(angle)))**2, angle)

            self.assertAlmostEqual(below(p, a, height), area(theta) / area(np.pi), places=6)

    def test_label_concentration(self):
        result = concentration(pd.DataFrame({"code": ["A", "A", "B", "TBD"]}), ["code"])
        self.assertEqual(result["hhi"], .375)
        self.assertEqual(result["top3"], 4)


class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s, u, dates = read_inputs()
        cls.master, ledger = harmonize(s, u, dates)
        cls.tables = analyses(cls.master, ledger, dates)

    def test_every_table(self):
        for name, df in self.tables.items():
            with self.subTest(table=name):
                self.assertEqual(df.to_csv(index=False, lineterminator="\n", float_format="%.8g"),
                                 (OUT / f"{name}.csv").read_text(encoding="utf-8"))

    def test_midpoint_and_joint(self):
        m2 = pd.read_csv(EVIDENCE / "altitude.csv")
        profiles = self.tables["profiles"].query("upper - lower == 100")
        self.assertTrue((profiles.whole <= profiles.midpoint).all())
        self.assertTrue((profiles.midpoint <= profiles.touches).all())
        self.assertTrue((profiles.whole <= profiles.time_sum).all())
        self.assertTrue((profiles.time_sum <= profiles.touches).all())
        cells = self.tables["joint"].groupby(["kind", "altitude"]).objects.sum()
        for row in m2.itertuples():
            key = row.object_type, row.altitude_lower_km
            self.assertEqual(cells.get(key, 0), row.objects)
            self.assertEqual(profiles.set_index(["kind", "lower"]).midpoint.loc[key], row.objects)

    def test_population_flow(self):
        b = self.tables["boundary"]
        self.assertEqual((b.contained.sum(), b.crossing.sum()), (28340, 2483))
        self.assertAlmostEqual(b.time_sum.sum(), 449.8937104, places=5)
        self.assertEqual(self.tables["cohorts"].objects.sum(), 28340)
        hist = self.tables["crossing_time"]
        for r in b.itertuples():
            subset = hist[hist.kind == r.kind]
            self.assertEqual(subset.objects.sum(), r.crossing)
            self.assertEqual(subset[subset.lower_pct < 10].objects.sum(), r.fraction_lt_10pct)
        ribbons = self.tables["ribbons"]
        self.assertTrue((ribbons.perigee_km <= ribbons.midpoint_km).all())
        self.assertTrue((ribbons.midpoint_km <= ribbons.apogee_km).all())
        for kind, group in ribbons.groupby("kind"):
            self.assertEqual(len(group), 100)
            self.assertEqual(group.n.sum(), b.set_index("kind").loc[kind, "contained"])
            self.assertTrue(group.midpoint_km.is_monotonic_increasing)

    def test_temporal_and_actor_counts(self):
        events = pd.read_csv(EVIDENCE / "annual_events.csv")
        for r in self.tables["history"].itertuples():
            self.assertLess(r.end, 2026)
            years = events.year.between(r.start, r.end)
            self.assertEqual(r.payloads, events[years].payload_launch_all_centers.sum())
        for _, group in self.tables["status"].groupby("dimension"):
            self.assertEqual(group.n.sum(), 17470)
            self.assertEqual(group.unknown.sum(), 1104)
            self.assertTrue((group.n == group.active + group.nonoperational + group.unknown).all())
        exclusions = self.tables["exclusions"]
        self.assertEqual(exclusions[exclusions.population == "all"].excluded.sum(), 806)
        self.assertTrue((exclusions.excluded == exclusions.missing + exclusions.invalid
                         + exclusions.flagged_valid).all())
        leaders = self.tables["concentration"].set_index(["source", "unit", "rule"])
        self.assertEqual(leaders.loc[("SATCAT", "owner", "primary"), "top1"], 12735)
        self.assertEqual(leaders.loc[("UCS", "country_operator", "standalone"), "n"], 6754)

    def test_stress_tests(self):
        t = self.tables["contrasts"].set_index(["kind", "rule"])
        self.assertEqual(t.loc[("payload", "no_starlink"), "population"], 6322)
        self.assertEqual(t.loc[("debris", "without_1999-025"), "midpoint"], 3089)
        for row in self.tables["peaks"].itertuples():
            x = self.master[self.master.leo & self.master.object_type.eq(row.kind)]
            self.assertEqual(row.count, x.midpoint_km.between(
                row.lower, row.lower + row.width, inclusive="left").sum())
