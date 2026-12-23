"""Tests for scripts/sinbo_mim_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_mim_dfm as mim  # noqa: E402


class TestWall(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(mim.wall(1.5, "ss174")["verdict"], "ok")

    def test_too_thin(self):
        self.assertEqual(mim.wall(0.5, "ss174")["verdict"], "too thin")

    def test_tungsten_min(self):
        self.assertEqual(mim.wall(0.9, "w")["verdict"], "too thin")


class TestDraftShrinkHoleSize(unittest.TestCase):
    def test_draft(self):
        self.assertEqual(mim.draft(30)["recommended_draft_deg"], 1.0)

    def test_shrink_allowance(self):
        r = mim.shrink(50)
        self.assertAlmostEqual(r["shrink_allowance_mm"], 1.0)

    def test_shrink_tolerance_warns(self):
        self.assertTrue(mim.shrink(50, 0.1)["warnings"])

    def test_shrink_ok(self):
        self.assertEqual(mim.shrink(50, 1.5)["warnings"], [])

    def test_hole_ok(self):
        self.assertEqual(mim.hole(2, 4)["verdict"], "ok")

    def test_hole_caution(self):
        self.assertEqual(mim.hole(2, 8)["verdict"], "caution")

    def test_hole_too_deep(self):
        self.assertEqual(mim.hole(2, 10)["verdict"], "too deep")

    def test_hole_too_small(self):
        self.assertEqual(mim.hole(1.0, 2)["verdict"], "too small")

    def test_size_fits(self):
        self.assertTrue(mim.size(80, 60, 40)["fits"])

    def test_size_exceeds(self):
        self.assertFalse(mim.size(150, 60, 40)["fits"])

    def test_weight_exceeds(self):
        self.assertFalse(mim.size(80, 60, 40, weight=150)["fits"])


class TestCLI(unittest.TestCase):
    def test_wall_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = mim.main(["wall", "--thickness", "1.5", "--material", "ss174", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = mim.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("MM-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()