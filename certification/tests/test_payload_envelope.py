import math
import random
import unittest

from certification.payload_envelope import (
    baseline_l1_neighborhood_upper,
    box_support,
    finite_cycle_payload_upper,
    fixed_baseline_working,
    multicomponent_payload_upper,
    payload_aware_upper,
    polytope_edge_upper,
    required_pair_score_gap,
    robust_box_payload_upper,
)


class PayloadEnvelopeTests(unittest.TestCase):
    def test_two_state_equality(self):
        payloads = [0.0, 3.0]
        scores = [-1.0, 2.0]
        self.assertAlmostEqual(
            payload_aware_upper(payloads, scores), 3.0 * math.tanh(3.0 / 4.0)
        )

    def test_misaligned_states_cannot_raise_payload(self):
        self.assertEqual(payload_aware_upper([0.0, 1.0], [1.0, 0.0]), 0.0)

    def test_stronger_than_global_width_when_extremes_carry_same_payload(self):
        payloads = [0.0, 1.0, 0.0]
        scores = [-10.0, 0.0, 10.0]
        exact = payload_aware_upper(payloads, scores)
        coarse = math.tanh(20.0 / 4.0)
        self.assertLess(exact, coarse)
        self.assertAlmostEqual(exact, math.tanh(10.0 / 4.0))

    def test_multicomponent_projection(self):
        value = multicomponent_payload_upper(
            [0.0, 2.0], [[0.0, 0.0], [1.0, 2.0]], [1.0, -0.25]
        )
        self.assertAlmostEqual(value, 2.0 * math.tanh(0.5 / 4.0))

    def test_box_support(self):
        self.assertAlmostEqual(box_support([2.0, -1.0], [1.0, 3.0], [0.5, 2.0]), 2.0)

    def test_robust_box_matches_vertex_enumeration(self):
        payloads = [0.0, 1.5, 0.4]
        states = [[0.0, 0.0], [1.0, 2.0], [-1.0, 1.0]]
        center = [0.3, -0.2]
        radius = [0.4, 0.5]
        robust = robust_box_payload_upper(payloads, states, center, radius)
        vertices = []
        for first in (-1.0, 1.0):
            for second in (-1.0, 1.0):
                protocol = [
                    center[0] + first * radius[0],
                    center[1] + second * radius[1],
                ]
                vertices.append(multicomponent_payload_upper(payloads, states, protocol))
        self.assertAlmostEqual(robust, max(vertices))

    def test_numerical_random_baselines_respect_envelope(self):
        generator = random.Random(481516)
        for _ in range(100):
            payloads = [generator.uniform(-1.0, 3.0) for _ in range(6)]
            scores = [generator.uniform(-4.0, 4.0) for _ in range(6)]
            upper = payload_aware_upper(payloads, scores)
            for _ in range(50):
                raw = [generator.expovariate(1.0) for _ in range(6)]
                total = sum(raw)
                baseline = [value / total for value in raw]
                tilted_raw = [
                    probability * math.exp(score)
                    for probability, score in zip(baseline, scores)
                ]
                tilted_total = sum(tilted_raw)
                tilted = [value / tilted_total for value in tilted_raw]
                working = sum(
                    (after - before) * payload
                    for after, before, payload in zip(tilted, baseline, payloads)
                )
                self.assertLessEqual(working, upper + 1.0e-12)

    def test_required_gap_round_trip(self):
        target = 4.0
        payload_gap = 7.5
        score_gap = required_pair_score_gap(target, payload_gap)
        self.assertAlmostEqual(payload_gap * math.tanh(score_gap / 4.0), target)

    def test_finite_cycle_joint_certificate(self):
        equilibrium = payload_aware_upper([0.0, 2.0], [0.0, 3.0])
        value = finite_cycle_payload_upper(
            [0.0, 2.0], [0.0, 3.0], 1.0, 2.0, 0.5, 3.0
        )
        expected_factor = (
            (1.0 - math.exp(-2.0))
            * (1.0 - math.exp(-1.5))
            / (1.0 - math.exp(-3.5))
        )
        self.assertAlmostEqual(value, equilibrium * expected_factor)

    def test_fixed_baseline_and_zero_radius(self):
        payloads = [0.0, 1.0, 0.3]
        scores = [-0.5, 1.2, 0.1]
        baseline = [0.2, 0.5, 0.3]
        fixed = fixed_baseline_working(payloads, scores, baseline)
        self.assertAlmostEqual(
            baseline_l1_neighborhood_upper(payloads, scores, baseline, 0.0),
            fixed,
        )

    def test_l1_neighborhood_bound_random_perturbations(self):
        payloads = [0.0, 2.0, 0.6]
        scores = [-0.4, 0.8, 0.2]
        baseline = [0.3, 0.4, 0.3]
        radius = 0.08
        upper = baseline_l1_neighborhood_upper(
            payloads, scores, baseline, radius
        )
        generator = random.Random(729)
        for _ in range(200):
            first, second = generator.sample(range(3), 2)
            amount = generator.uniform(0.0, radius / 2.0)
            candidate = list(baseline)
            amount = min(amount, candidate[first])
            candidate[first] -= amount
            candidate[second] += amount
            self.assertLessEqual(
                fixed_baseline_working(payloads, scores, candidate),
                upper + 1.0e-12,
            )

    def test_polytope_edge_algorithm_recovers_simplex_envelope(self):
        payloads = [0.0, 1.7, 0.4]
        scores = [-0.6, 1.3, 0.2]
        vertices = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
        edges = [(0, 1), (0, 2), (1, 2)]
        self.assertAlmostEqual(
            polytope_edge_upper(payloads, scores, vertices, edges),
            payload_aware_upper(payloads, scores),
        )

    def test_polytope_edge_algorithm_matches_dense_segment_scan(self):
        payloads = [0.0, 2.0, 0.5]
        scores = [-0.3, 1.1, 0.4]
        vertices = [[0.55, 0.25, 0.20], [0.15, 0.55, 0.30]]
        exact = polytope_edge_upper(payloads, scores, vertices, [(0, 1)])
        scanned = max(
            fixed_baseline_working(
                payloads,
                scores,
                [
                    (1.0 - index / 20000.0) * left
                    + (index / 20000.0) * right
                    for left, right in zip(vertices[0], vertices[1])
                ],
            )
            for index in range(20001)
        )
        self.assertAlmostEqual(exact, scanned, places=8)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            payload_aware_upper([], [])
        with self.assertRaises(ValueError):
            robust_box_payload_upper([1.0], [[0.0]], [0.0], [-0.1])
        with self.assertRaises(ValueError):
            required_pair_score_gap(1.0, 1.0)
        with self.assertRaises(ValueError):
            baseline_l1_neighborhood_upper([0.0], [0.0], [1.0], -0.1)
        with self.assertRaises(ValueError):
            polytope_edge_upper([0.0], [0.0], [], [])


if __name__ == "__main__":
    unittest.main()
