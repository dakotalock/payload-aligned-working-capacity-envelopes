import csv
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


class ProtocolCaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            [sys.executable, str(ROOT / "analysis" / "run_protocol_cases.py")],
            check=True,
            cwd=ROOT,
        )

    def test_water_only_decoy_does_not_raise_payload_envelope(self):
        with (ROOT / "results" / "payload_alignment_cases.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            rows = [
                row
                for row in csv.DictReader(handle)
                if row["case"] == "water_only_state"
            ]
        payload_bounds = [float(row["payload_aware_upper_fraction"]) for row in rows]
        coarse_bounds = [float(row["coarse_capacity_upper_fraction"]) for row in rows]
        self.assertAlmostEqual(min(payload_bounds), max(payload_bounds))
        self.assertGreater(coarse_bounds[-1], coarse_bounds[0])

    def test_inverse_thresholds_are_ordered(self):
        with (ROOT / "results" / "inverse_protocol_certificates.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            rows = list(csv.DictReader(handle))
        tamms = [row for row in rows if row["case"].startswith("TAMM")]
        self.assertGreater(
            float(tamms[1]["minimum_log_likelihood_oscillation"]),
            float(tamms[0]["minimum_log_likelihood_oscillation"]),
        )

    def test_constrained_baseline_maximum_is_between_vertex_and_class_values(self):
        with (ROOT / "results" / "polytope_baseline_case.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            rows = {
                row["quantity"]: float(row["value"])
                for row in csv.DictReader(handle)
            }
        self.assertGreater(
            rows["constrained_segment_maximum"], rows["second_vertex_working"]
        )
        self.assertLess(
            rows["constrained_segment_maximum"],
            rows["unrestricted_class_envelope"],
        )


if __name__ == "__main__":
    unittest.main()
