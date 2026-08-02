import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pmam_candidate import PMAmArchitecture, ideal_aqueous_bicarbonate_occupancy  # noqa: E402


class PMAmCandidateTests(unittest.TestCase):
    def test_uncrosslinked_stoichiometric_limits(self):
        architecture = PMAmArchitecture()
        self.assertTrue(math.isclose(architecture.maximum_mmol_g(0.5), 17.216, rel_tol=1e-4))
        self.assertTrue(math.isclose(architecture.maximum_mmol_g(1.0), 34.433, rel_tol=1e-4))

    def test_crosslinking_reduces_capacity(self):
        plain = PMAmArchitecture().maximum_mmol_g(1.0)
        linked = PMAmArchitecture(0.02, 2.0, 57.07).maximum_mmol_g(1.0)
        self.assertLess(linked, plain)

    def test_basicity_increases_ideal_loading(self):
        weak = ideal_aqueous_bicarbonate_occupancy(9.0, 5.0)
        strong = ideal_aqueous_bicarbonate_occupancy(13.0, 5.0)
        self.assertGreater(strong, weak)

    def test_concentration_penalizes_fractional_loading(self):
        dilute = ideal_aqueous_bicarbonate_occupancy(11.0, 1.0)
        concentrated = ideal_aqueous_bicarbonate_occupancy(11.0, 20.0)
        self.assertGreater(dilute, concentrated)


if __name__ == "__main__":
    unittest.main()

