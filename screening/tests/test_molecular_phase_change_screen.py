import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from molecular_phase_change_screen import candidates  # noqa: E402


class MolecularScreenTests(unittest.TestCase):
    def setUp(self):
        self.by_name = {candidate.name: candidate for candidate in candidates()}

    def test_trih_formula_limit_matches_reported_near_saturation(self):
        trih = self.by_name["TriH"]
        self.assertTrue(math.isclose(trih.dry_carbamate_limit_mmol_g, 9.0777, rel_tol=1e-4))
        self.assertLess(8.9 / trih.dry_carbamate_limit_mmol_g, 1.0)

    def test_tamm_has_higher_dry_limit_than_trih(self):
        tamm = self.by_name["tetrakis(aminomethyl)methane (TAMM)"]
        self.assertGreater(tamm.dry_carbamate_limit_mmol_g, 15.0)
        self.assertGreater(tamm.dry_carbamate_limit_mmol_g, self.by_name["TriH"].dry_carbamate_limit_mmol_g)

    def test_tamm_requires_less_than_sixty_percent_to_beat_trih(self):
        tamm = self.by_name["tetrakis(aminomethyl)methane (TAMM)"]
        self.assertLess(tamm.utilization_needed(8.9), 0.60)


if __name__ == "__main__":
    unittest.main()

