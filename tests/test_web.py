"""Independent D3 controls against individual records, including edge contacts."""
import hashlib
import json
import unittest

import numpy as np

from src.data.canonical import harmonize
from src.data.quality import read_inputs
from src.research.web import KINDS, SITE, STEP, dataset, render, table


class WebEdition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = dataset()
        master, _ = harmonize(*read_inputs())
        cls.leo = master[master.leo]

    def test_artifact_and_closed_schema(self):
        html = render(self.data)
        self.assertEqual(html, (SITE / "index.html").read_text(encoding="utf-8"))
        self.assertLess(len(html.encode()), 110_000)
        self.assertNotIn("<script src=", html)
        self.assertEqual(set(self.data), {*KINDS, "step", "years", "boundary", "fractions"})
        for k in KINDS:
            pop = self.data[k]
            self.assertEqual(set(pop), {"pairs", "mid", "kept", "rows", "n"})
            self.assertEqual(sum(r[2] for r in pop["pairs"]), pop["n"])
            self.assertEqual(sum(pop["mid"]), pop["n"])
            self.assertEqual(len(pop["rows"]), 100)
            self.assertEqual(sum(r[3] for r in pop["rows"]), pop["n"])

    def test_all_bands_oracle(self):
        # Same fixed-size digest checked by Node against actual browser logic.
        # Enumerate in lower-major order, directly comparing ungrouped heights.
        expected = json.loads((SITE / "tests" / "oracle.json").read_text())
        for kind in KINDS:
            x = self.leo[self.leo.object_type.eq(kind)]
            p, a = (x[c].to_numpy(dtype=float) for c in ("perigee_km", "apogee_km"))
            mid = (p + a) / 2
            digest = hashlib.sha256()
            for lo in range(0, 2000, STEP):
                inside, centered, above = p >= lo, mid >= lo, a >= lo
                for hi in range(lo + STEP, 2001, STEP):
                    values = [np.count_nonzero(mask & (v < hi)) for mask, v in
                              [(inside, a), (centered, mid), (above, p)]]
                    digest.update(("%d,%d,%d\n" % tuple(values)).encode())
            self.assertEqual(digest.hexdigest(), expected[kind])

    def test_group_exclusions_and_rank_data(self):
        for kind in KINDS:
            pop = self.data[kind]
            x = self.leo[self.leo.object_type.eq(kind)]
            field, label = (("OBJECT_NAME", "STARLINK-") if kind == "payload"
                            else ("OBJECT_ID", "1999-025"))
            kept = x[~x[field].str.startswith(label)]
            counts = np.histogram(kept.midpoint_km, bins=range(0, 2001, 100))[0]
            self.assertEqual(pop["kept"], counts.tolist())
            ribbon = table("ribbons").query("kind == @kind")
            self.assertEqual(pop["rows"], ribbon.iloc[:, 1:5].values.tolist())

    def test_context_and_model(self):
        data = self.data
        self.assertEqual(sum(data["years"][:5]), 2664)
        self.assertEqual(sum(data["years"][5:]), 14317)
        self.assertEqual(sum(data["fractions"]), 597)
        self.assertEqual(sum(data["fractions"][:2]), 473)
        self.assertEqual(sum(v["contained"] for v in data["boundary"].values()), 28340)
        self.assertEqual(sum(v["crossing"] for v in data["boundary"].values()), 2483)
