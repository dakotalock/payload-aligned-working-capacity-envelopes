import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from capacity_screen import (  # noqa: E402
    catalyst_only_reported_capacity,
    declared_candidates,
    fair_consumptive_capacity,
)


class CapacityScreenTests(unittest.TestCase):
    def setUp(self):
        self.by_name = {candidate.name: candidate for candidate in declared_candidates()}

    def test_lithium_hydroxide_stoichiometry(self):
        self.assertTrue(
            math.isclose(self.by_name["LiOH"].mmol_per_g, 20.879, rel_tol=2e-4)
        )

    def test_magnesium_oxide_stoichiometry(self):
        self.assertTrue(
            math.isclose(self.by_name["MgO"].grams_co2_per_gram, 1.092, rel_tol=5e-4)
        )

    def test_fair_capacity_counts_all_consumed_mass(self):
        one_reagent = fair_consumptive_capacity(1.0, [10.0])
        two_reagents = fair_consumptive_capacity(1.0, [10.0, 15.0])
        self.assertEqual(one_reagent, 100.0)
        self.assertEqual(two_reagents, 40.0)

    def test_catalyst_only_metric_is_unbounded_with_batches(self):
        small = catalyst_only_reported_capacity(0.01, 10, 1.0)
        large = catalyst_only_reported_capacity(0.01, 1000, 1.0)
        self.assertGreater(large, 50 * small)

    def test_hydride_screen_does_not_create_a_capture_claim(self):
        hydride = self.by_name["LiH"]
        self.assertGreater(hydride.grams_co2_per_gram, 5.0)
        self.assertIn("sacrificial", hydride.fatal_gate)


if __name__ == "__main__":
    unittest.main()

