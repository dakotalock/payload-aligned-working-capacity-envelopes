import math
import random
import unittest

from certification.likelihood_bound import (
    likelihood_working_capacity_upper,
    log_likelihood_oscillation,
    payload_difference,
    required_likelihood_oscillation,
    total_variation,
)


class LikelihoodBoundTests(unittest.TestCase):
    def test_sharp_two_state_family(self):
        omega = 3.2
        root_ratio = math.exp(omega / 2.0)
        regeneration = [root_ratio / (1.0 + root_ratio), 1.0 / (1.0 + root_ratio)]
        adsorption = [1.0 / (1.0 + root_ratio), root_ratio / (1.0 + root_ratio)]
        self.assertAlmostEqual(
            log_likelihood_oscillation(adsorption, regeneration), omega, places=12
        )
        self.assertAlmostEqual(
            total_variation(adsorption, regeneration), math.tanh(omega / 4.0), places=12
        )
        self.assertAlmostEqual(
            payload_difference(adsorption, regeneration, [0.0, 10.0]),
            likelihood_working_capacity_upper(10.0, omega),
            places=12,
        )

    def test_random_distributions_respect_bound(self):
        generator = random.Random(20260802)
        for _ in range(2000):
            size = generator.randint(2, 12)
            raw_p = [generator.expovariate(1.0) + 1e-6 for _ in range(size)]
            raw_q = [generator.expovariate(1.0) + 1e-6 for _ in range(size)]
            p = [value / sum(raw_p) for value in raw_p]
            q = [value / sum(raw_q) for value in raw_q]
            omega = log_likelihood_oscillation(p, q)
            self.assertLessEqual(
                total_variation(p, q),
                likelihood_working_capacity_upper(1.0, omega) + 1e-12,
            )
            payload = [generator.random() for _ in range(size)]
            self.assertLessEqual(
                abs(payload_difference(p, q, payload)),
                likelihood_working_capacity_upper(1.0, omega) + 1e-12,
            )

    def test_inverse_is_exact(self):
        target = 9.8
        ceiling = 12.9339
        omega = required_likelihood_oscillation(target, ceiling)
        self.assertAlmostEqual(
            likelihood_working_capacity_upper(ceiling, omega), target, places=11
        )

    def test_invalid_support_is_rejected(self):
        with self.assertRaises(ValueError):
            log_likelihood_oscillation([1.0, 0.0], [0.5, 0.5])
        with self.assertRaises(ValueError):
            likelihood_working_capacity_upper(1.0, -1.0)


if __name__ == "__main__":
    unittest.main()

