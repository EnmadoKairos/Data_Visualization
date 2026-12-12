import unittest
from collections import Counter

import openpyxl

import pandas as pd

from src.data.quality import PROJECT_ROOT, dates, diagnostics, orbit_checks, read_inputs


class QualityTests(unittest.TestCase):
    def test_workbook_layout_and_formula_columns(self):
        path = PROJECT_ROOT / "data/raw/ucs/UCS_Satellite_Database_2023-05-01.xlsx"
        book = openpyxl.load_workbook(path, read_only=True, data_only=False)
        try:
            for name in ("Sheet2", "Sheet3"):
                sheet = book[name]
                self.assertEqual((sheet.sheet_state, sheet.max_row, sheet.max_column,
                                  sheet["A1"].value), ("hidden", 1, 1, None))
            formulas = Counter(cell.column_letter for row in book["Sheet1"] for cell in row
                               if cell.data_type == "f")
            self.assertEqual(formulas, {"N": 7536, "AD": 1})
        finally:
            book.close()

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
        self.assertEqual(list(f.apsides_state),
                         ["invalid", "invalid", "invalid", "valid", "missing", "invalid"])
        self.assertEqual(f.period_state.iloc[4], "missing")
        self.assertEqual(f.inclination_state.iloc[5], "invalid")

    def test_partial_and_malformed_pairs(self):
        f = orbit_checks(pd.Series([" ", "bad", "inf", "42"]), pd.Series(["x", 12, 42, 42]),
                         pd.Series([None, 0, 180, 181]), pd.Series([1, 0, None, "NaN"]))
        self.assertEqual(list(f.apsides_state), ["missing", "invalid", "invalid", "valid"])
        self.assertEqual(f.apogee_state.iloc[0], "invalid")
        self.assertEqual(list(f.period_state), ["valid", "invalid", "missing", "invalid"])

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
