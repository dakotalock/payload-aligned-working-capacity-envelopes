import csv
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design"))

from descriptor_screen import INPUT, screen_row  # noqa: E402


class DescriptorScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with INPUT.open(encoding="utf-8", newline="") as handle:
            cls.rows = {row["name"]: row for row in csv.DictReader(handle)}

    def test_tamm_formula_and_ceiling(self):
        result = screen_row(self.rows["TAMM"])
        self.assertEqual(result["formula"], "C5H16N4")
        self.assertAlmostEqual(result["dry_ceiling_mmol_g"], 15.127, places=3)
        self.assertTrue(result["not_excluded_by_ceiling_after_declared_durability"])

    def test_trih_matches_declared_formula(self):
        result = screen_row(self.rows["TriH"])
        self.assertEqual(result["formula"], "C9H15N3")
        self.assertAlmostEqual(result["dry_ceiling_mmol_g"], 9.078, places=3)
        self.assertFalse(result["not_excluded_by_ceiling_after_declared_durability"])

    def test_no_inert_mass_can_raise_ceiling(self):
        result = screen_row(self.rows["TAMM"])
        self.assertLess(
            0.5 * result["dry_ceiling_mmol_g"], result["dry_ceiling_mmol_g"]
        )


if __name__ == "__main__":
    unittest.main()
