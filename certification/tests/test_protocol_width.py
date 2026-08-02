import math
import unittest

from certification.protocol_width import (
    box_uncertain_protocol_width_upper,
    finite_cycle_capacity_upper,
    kinetic_attenuation,
    multicomponent_capacity_upper,
    necessary_leg_time,
    protocol_width,
)


class ProtocolWidthTests(unittest.TestCase):
    def test_binding_polynomial_special_case(self):
        states = [[float(occupancy)] for occupancy in range(4)]
        ratio = 7.0
        self.assertAlmostEqual(protocol_width(states, [math.log(ratio)]), 3 * math.log(ratio))

    def test_water_can_cancel_or_amplify_protocol_width(self):
        states = [[0.0, 0.0], [1.0, 2.0], [2.0, 1.0]]
        dry = protocol_width(states, [1.0, 0.0])
        humid = protocol_width(states, [1.0, -0.5])
        self.assertEqual(dry, 2.0)
        self.assertEqual(humid, 1.5)

    def test_box_maximum_is_at_a_vertex(self):
        states = [[0.0, 0.0], [1.0, 2.0], [2.0, 1.0]]
        upper = box_uncertain_protocol_width_upper(states, [-1.0, -2.0], [2.0, 3.0])
        brute_vertices = max(
            protocol_width(states, vertex)
            for vertex in ([-1.0, -2.0], [-1.0, 3.0], [2.0, -2.0], [2.0, 3.0])
        )
        self.assertEqual(upper, brute_vertices)

    def test_kinetic_factor_matches_recurrence(self):
        rate_a, time_a, rate_r, time_r = 0.4, 3.0, 0.7, 2.0
        factor = kinetic_attenuation(rate_a, time_a, rate_r, time_r)
        theta_a, theta_r = 0.9, 0.1
        state = 0.5
        for _ in range(1000):
            end = theta_a + (state - theta_a) * math.exp(-rate_a * time_a)
            state = theta_r + (end - theta_r) * math.exp(-rate_r * time_r)
        self.assertAlmostEqual(end - state, (theta_a - theta_r) * factor, places=12)

    def test_joint_upper_and_leg_time(self):
        capacity = finite_cycle_capacity_upper(10.0, 4.0, 1.0, 2.0, 1.0, 2.0)
        self.assertGreater(capacity, 0.0)
        self.assertLess(capacity, 10.0 * math.tanh(1.0))
        self.assertAlmostEqual(necessary_leg_time(0.9, 1.0), math.log(10.0))


if __name__ == "__main__":
    unittest.main()

