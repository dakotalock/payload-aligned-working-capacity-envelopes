import math
import unittest

from certification.record_window import (
    effective_capacity,
    exact_working_capacity,
    finite_binding_unit_upper,
    logistic,
    minimum_driving_separation,
    minimum_cooperative_domain_size,
    record_centering_window,
    robust_lower_capacity,
    robust_upper_capacity,
    support_fraction_floor,
)


class RecordWindowTests(unittest.TestCase):
    def test_closed_form_matches_endpoint_logistics(self):
        ceiling = 15.1273
        midpoint = -0.4
        separation = 3.2
        expected = ceiling * (
            logistic(midpoint + separation / 2.0)
            - logistic(midpoint - separation / 2.0)
        )
        self.assertAlmostEqual(
            exact_working_capacity(ceiling, midpoint, separation), expected, places=12
        )

    def test_minimum_separation_is_sharp(self):
        ceiling = 15.1273
        target = 9.8
        separation = minimum_driving_separation(target, ceiling)
        self.assertAlmostEqual(
            exact_working_capacity(ceiling, 0.0, separation), target, places=11
        )
        self.assertIsNone(record_centering_window(target, ceiling, separation - 1e-8))
        window = record_centering_window(target, ceiling, separation)
        self.assertIsNotNone(window)
        self.assertAlmostEqual(window.half_width, 0.0, places=7)

    def test_centering_window_boundaries_are_exact(self):
        target = 8.9
        ceiling = 15.1273
        separation = 4.0
        window = record_centering_window(target, ceiling, separation)
        self.assertIsNotNone(window)
        self.assertAlmostEqual(
            exact_working_capacity(ceiling, window.upper, separation), target, places=11
        )
        self.assertAlmostEqual(window.lower, -window.upper, places=14)

    def test_robust_bounds(self):
        lower = robust_lower_capacity(12.0, 3.0, 0.5)
        self.assertLessEqual(
            lower, exact_working_capacity(12.0, 0.2, 3.0)
        )
        upper = robust_upper_capacity(15.0, 3.0)
        self.assertAlmostEqual(upper, exact_working_capacity(15.0, 0.0, 3.0))

    def test_effective_capacity_and_support_floor(self):
        effective = effective_capacity(
            15.1273, product_recovery=0.95, late_cycle_retention=0.90
        )
        self.assertAlmostEqual(effective, 12.9338415, places=7)
        floor = support_fraction_floor(
            9.8, 15.1273, product_recovery=0.95, late_cycle_retention=0.90
        )
        self.assertAlmostEqual(floor, 9.8 / 12.9338415, places=12)

    def test_finite_binding_unit_bound_and_inverse(self):
        ceiling = 15.1273
        ratio = 4.0
        target = 9.8
        required = minimum_cooperative_domain_size(target, ceiling, ratio)
        self.assertEqual(required, 3)
        self.assertLess(finite_binding_unit_upper(ceiling, 2, ratio), target)
        self.assertGreaterEqual(finite_binding_unit_upper(ceiling, required, ratio), target)

    def test_finite_unit_bound_has_correct_limits(self):
        self.assertAlmostEqual(finite_binding_unit_upper(10.0, 3, 1.0), 0.0)
        self.assertGreater(finite_binding_unit_upper(10.0, 3, 100.0), 9.0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            minimum_driving_separation(10.0, 10.0)
        with self.assertRaises(ValueError):
            support_fraction_floor(20.0, 15.0)
        with self.assertRaises(ValueError):
            robust_lower_capacity(10.0, -1.0, 0.0)
        with self.assertRaises(ValueError):
            finite_binding_unit_upper(10.0, 0, 2.0)
        with self.assertRaises(ValueError):
            robust_upper_capacity(1.0, float("nan"))
        with self.assertRaises(ValueError):
            record_centering_window(0.5, 1.0, float("nan"))
        self.assertTrue(math.isfinite(logistic(-1000.0)))

    def test_default_recovery_and_large_arguments(self):
        self.assertEqual(support_fraction_floor(1.0, 2.0), 0.5)
        self.assertTrue(math.isfinite(exact_working_capacity(1.0, 1000.0, 1000.0)))
        window = record_centering_window(0.5, 1.0, 2000.0)
        self.assertIsNotNone(window)
        self.assertTrue(math.isfinite(window.upper))


if __name__ == "__main__":
    unittest.main()
