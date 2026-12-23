import unittest
import json
import pandas as pd
from src.data.audit import PROJECT_ROOT, audit_dataframe, compare_ids, norad_column, verify_sources, date_summary, numeric_summary


class AuditTests(unittest.TestCase):
    def test_root_and_manifest(self):
        manifest = json.loads((PROJECT_ROOT / "config/sources.json").read_text(encoding="utf-8"))
        sources = verify_sources()
        self.assertCountEqual([(s["id"], s["format"]) for s in sources],
                              [("satcat", "csv"), ("ucs", "xlsx")])
        esa, = manifest["context"]
        self.assertEqual(esa["id"], "esa")
        self.assertNotIn("path", esa)
        self.assertTrue(esa["url"].startswith("https://www.sdo.esoc.esa.int/publications/"))
        self.assertRegex(esa["sha256"], r"^[a-f0-9]{64}$")

    def test_overlap_excludes_invalid_and_tracks_duplicates(self):
        a = pd.Series(["1", "2", "2", "bad", None, "3.5", "-1"])
        b = pd.Series([2, 4, 4])
        result = compare_ids(a, b)
        self.assertEqual(result["overlap"], 1)
        self.assertEqual(result["left_unique"], 2)
        self.assertEqual(result["left_invalid_or_missing"], 4)
        self.assertEqual(result["left_duplicate_valid_rows"], 1)
        self.assertEqual(result["right_duplicate_valid_rows"], 1)

    def test_empty_join_denominator(self):
        self.assertIsNone(compare_ids(pd.Series([None]), pd.Series([1]))["left_overlap_fraction"])

    def test_column_selection_is_not_guessed(self):
        self.assertEqual(norad_column(pd.DataFrame(columns=["NORAD_CAT_ID"])), "NORAD_CAT_ID")
        self.assertIsNone(norad_column(pd.DataFrame(columns=["NORAD A", "NORAD B"])))

    def test_missingness_and_dates(self):
        frame = pd.DataFrame({"A": [1, None, 1]})
        self.assertEqual(audit_dataframe(frame)["duplicate_rows"], 1)
        self.assertAlmostEqual(audit_dataframe(frame)["missing_pct"]["A"], 33.33)
        summary = date_summary(pd.Series(["2020-01-01", "bad", None]))
        self.assertEqual(summary["unparsed_nonmissing"], 1)
        self.assertEqual(summary["missing"], 1)

    def test_numeric_diagnostic(self):
        summary = numeric_summary(pd.Series([None, "bad", -1, 0, 100]))
        self.assertEqual(summary["missing"], 1)
        self.assertEqual(summary["negative"], 1)
        self.assertEqual(summary["zero"], 1)
        self.assertEqual(summary["invalid_or_nonfinite_nonmissing"], 1)


if __name__ == "__main__":
    unittest.main()
