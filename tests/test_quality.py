import unittest

import pandas as pd

from src.data.quality import dates, diagnostics, orbit_checks, read_inputs


class QualityTests(unittest.TestCase):
    def test_strict_dates(self):
        parsed, bad = dates(pd.Series([None, "", "2022-02-29", "11/29/018", "1/9//2023",
                                       "2020-02-29", pd.Timestamp("1990-01-01"), 41000]))
        self.assertEqual(list(bad), [False, False, True, True, True, False, False, True])
        self.assertEqual(parsed.notna().sum(), 2)

    def test_geometry_and_units(self):
        f = orbit_checks(pd.Series([0, -1, 200, 400, None, 300]),
                         pd.Series([50, 20, 100, 400, 50, float("inf")]),
                         pd.Series([-1, 0, 181, 180, None, "bad"]),
                         pd.Series([0, -3, 5, 92.56, None, 2]))
        self.assertEqual(f.apsides_valid.sum(), 1)
        self.assertEqual(f.inclination_deg.notna().sum(), 2)
        self.assertEqual(f.eccentricity_proxy.iloc[3], 0)
        self.assertLess(f.period_error_fraction.iloc[3], .01)
        self.assertEqual(f.reversed_apsides.sum(), 1)

    def test_quality_partitions(self):
        s, u, d = read_inputs()
        report, tables = diagnostics(s, u, d)
        self.assertEqual(len(tables["fields"]), 85)
        self.assertEqual(sum(report["link_reasons_all_rows_ordered"].values()), len(u))
        for table, n in [("coverage", 34907), ("ucs_coverage", len(u))]:
            self.assertTrue(tables[table].groupby("dimension").rows.sum().eq(n).all())
        self.assertEqual(report["satcat_all"]["rcs_from_2018"], 0)
        self.assertEqual(report["catalog_launch_dates_fengyun_prefix"], {"1999-05-10": 3531})
        self.assertEqual(report["ucs_all"]["period_error_gt_5pct"], 621)
