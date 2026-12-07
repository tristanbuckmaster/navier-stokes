"""Exact and adversarial checks for overlapping signed-source debt budgets."""
import copy
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from signed_picone_global import minimize_global_source_budget
from signed_picone_joint_budget import (
    CERTIFICATE_SCHEMA, PROBLEM_SCHEMA, check_joint_source_bound,
    check_joint_witness, load_json, problem_digest, verify_certificate,
)


def budget(weights, cap):
    return {"weights": [[i, weight] for i, weight in enumerate(weights) if weight],
            "upper": cap}


def example():
    problem = {
        "schema": PROBLEM_SCHEMA,
        "times": [0, 1, 2, 3],
        "coefficient_lower": [1, 1, 1],
        "signed_mass_lower": [1, 1, 1],
        "budgets": [budget([1, 1, 1], 1), budget([1, 1, 0], "1/4")],
        "initial_lower": 3,
    }
    certificate = {
        "schema": CERTIFICATE_SCHEMA,
        "problem_sha256": problem_digest(problem),
        "values": [1, 2, 1, 0],
        "multipliers": [1, 2],
        "negative_masses": ["1/4", 0, "3/4"],
    }
    return problem, certificate


class JointBudgetTests(unittest.TestCase):
    def test_overlap_changes_an_inconclusive_scalar_witness_to_strict(self):
        problem, certificate = example()
        result = verify_certificate(problem, certificate)
        self.assertEqual(result["kinetic_cost"], "3")
        self.assertEqual(result["witness_cost"], "5/2")
        self.assertEqual(result["strict_margin"], "1/2")
        source = result["joint_source_certificate"]
        self.assertEqual(source["weighted_source_lower_bound"], "1/2")
        self.assertTrue(source["finite_optimality_certified"])
        self.assertTrue(result["strict_margin_positive"])
        self.assertFalse(result["same_trajectory_envelopes_verified"])
        self.assertFalse(result["navier_stokes_blowup_proved"])
        global_only = minimize_global_source_budget([1, 1, 0], [4, 4, 1], [1] * 3, 1)
        self.assertEqual(global_only.lower_bound, -1)
        self.assertEqual(F(problem["initial_lower"]) - (3 - global_only.lower_bound), -1)

    def test_one_row_reproduces_independent_global_optimizer(self):
        for lo, hi, masses, cap in (
            ([1, 2], [4, 5], [2, -3], F(1)),
            ([0, 1, 2], [1, 4, 2], [-2, 3, -1], F(7, 3)),
            ([1, 2], [1, 2], [-5, 1], F(0)),
            ([0, 0], [5, 7], [-3, -1], F(10)),
        ):
            reference = minimize_global_source_budget(lo, hi, masses, cap)
            actual = check_joint_source_bound(
                lo, hi, masses, [budget([1] * len(lo), cap)],
                [reference.dual_threshold], reference.negative_masses)
            self.assertEqual(actual.lower_bound, reference.lower_bound)
            self.assertEqual(actual.primal_dual_gap, 0)

    def test_negative_mass_kink_and_exact_dual_domain(self):
        # N<=1, L=-2, w in [1,4]; optimum N=1 gives -4.
        rows = [budget([1], 1)]
        receipt = check_joint_source_bound([1], [4], [-2], rows, [4], [1])
        self.assertEqual(receipt.lower_bound, -4)
        self.assertEqual(receipt.primal_dual_gap, 0)
        # At the unbounded-tail slope d=u-l=3, the lower bound is weaker.
        weaker = check_joint_source_bound([1], [4], [-2], rows, [3], [1])
        self.assertEqual(weaker.lower_bound, -5)
        self.assertEqual(weaker.primal_dual_gap, 1)
        self.assertFalse(weaker.as_dict()["finite_optimality_certified"])
        with self.assertRaisesRegex(ValueError, "marginal"):
            check_joint_source_bound([1], [4], [-2], rows, [F(299, 100)])

    def test_uncovered_constant_weight_is_finite_but_varying_weight_is_not(self):
        rows = [budget([1, 0], 2)]
        good = check_joint_source_bound([0, 2], [1, 2], [0, -3], rows, [1], [2, 3])
        self.assertEqual(good.lower_bound, -8)
        self.assertEqual(good.primal_dual_gap, 0)
        with self.assertRaisesRegex(ValueError, "marginal"):
            check_joint_source_bound([0, 2], [1, 3], [0, -3], rows, [1])

    def test_zero_caps_redundant_rows_and_empty_row(self):
        rows = [budget([1, 1], 0), budget([2, 2], 0), budget([0, 0], 9)]
        result = check_joint_source_bound([1, 0], [3, 4], [-2, 5], rows, [4, 0, 0], [0, 0])
        self.assertEqual(result.lower_bound, 0)
        self.assertEqual(result.primal_dual_gap, 0)

    def test_nonoptimal_primal_is_not_claimed_optimal(self):
        result = check_joint_source_bound([0], [1], [0], [budget([1], 2)], [1], [0])
        self.assertEqual(result.lower_bound, -2)
        self.assertEqual(result.primal_dual_gap, 2)
        self.assertFalse(result.as_dict()["finite_optimality_certified"])
        dual_only = check_joint_source_bound([0], [1], [0], [budget([1], 2)], [1])
        self.assertIsNone(dual_only.primal_value)
        self.assertFalse(dual_only.as_dict()["finite_optimality_certified"])

    def test_independent_feasible_mass_enumeration(self):
        # Enumerate exact P,N masses, including P greater than the minimal
        # positive mass; this checks the lower bound without the optimizer.
        rows = [budget([1, 1], 1), budget([2, 1], F(3, 2))]
        lower, upper, masses = [1, 0], [3, 4], [F(-1, 2), F(1, 2)]
        receipt = check_joint_source_bound(lower, upper, masses, rows, [4, 0])
        feasible = 0
        grid = [F(i, 4) for i in range(9)]
        for n0, n1, p0, p1 in itertools.product(grid, repeat=4):
            if n0 + n1 > 1 or 2 * n0 + n1 > F(3, 2):
                continue
            if p0 - n0 < masses[0] or p1 - n1 < masses[1]:
                continue
            objective = p0 - 3 * n0 - 4 * n1
            self.assertGreaterEqual(objective, receipt.lower_bound)
            feasible += 1
        self.assertGreater(feasible, 100)

    def test_budget_and_multiplier_row_scaling_leave_bound_unchanged(self):
        a = check_joint_source_bound([0, 1], [3, 4], [1, -2],
                                     [budget([1, 2], 3)], [3])
        b = check_joint_source_bound([0, 1], [3, 4], [1, -2],
                                     [budget([7, 14], 21)], [F(3, 7)])
        self.assertEqual(a.lower_bound, b.lower_bound)
        self.assertEqual(a.effective_prices, b.effective_prices)

    def test_zero_dual_rows_preserve_exact_receipt(self):
        lower, upper, masses = [1, 0], [3, 4], [F(-1, 2), F(1, 2)]
        active = [budget([1, 1], 1)]
        negative = [F(1, 4), F(1, 4)]
        reference = check_joint_source_bound(
            lower, upper, masses, active, [4], negative).as_dict()
        rows = active + [budget([2, 2], 2), budget([0, 0], 0)]
        actual = check_joint_source_bound(
            lower, upper, masses, rows, [4, 0, 0], negative).as_dict()
        reference["dual_multipliers"] = ["4", "0", "0"]
        self.assertEqual(actual, reference)
        self.assertEqual(actual["weighted_source_lower_bound"], "-4")
        self.assertEqual(actual["feasible_primal_value"], "-7/4")
        self.assertEqual(actual["primal_dual_gap"], "9/4")
        # All-zero multipliers remain valid when every weight is constant.
        constant = check_joint_source_bound(
            [2], [2], [-3], [budget([1], 3)], [0], [3])
        self.assertEqual(constant.lower_bound, -6)
        self.assertEqual(constant.effective_prices, (F(0),))
        self.assertEqual(constant.primal_dual_gap, 0)

    def test_malformed_zero_dual_rows_are_still_rejected(self):
        malformed = (
            {"weights": [[0, 1], [0, 2]], "upper": 1},
            {"weights": [[True, 1]], "upper": 1},
            {"weights": [[1, 1]], "upper": 1},
            {"weights": [[0, 0]], "upper": 1},
            {"weights": [[0, -1]], "upper": 1},
            {"weights": [[0, 1.0]], "upper": 1},
            {"weights": [[0, 1]], "upper": -1},
            {"weights": "not a sparse list", "upper": 1},
            {"weights": [[0, 1]], "upper": 1, "extra": 0},
        )
        for row in malformed:
            with self.subTest(row=row), self.assertRaises(ValueError):
                check_joint_source_bound(
                    [0], [1], [0], [budget([1], 1), row], [1, 0])
        # Inactive rows also count against the total sparse-input limit.
        with patch("signed_picone_joint_budget.MAX_NONZEROS", 1):
            with self.assertRaisesRegex(ValueError, "sparse budget entries"):
                check_joint_source_bound(
                    [0], [1], [0], [budget([1], 1), budget([1], 1)], [1, 0])

    def test_zero_dual_row_still_restricts_primal_allocation(self):
        rows = [budget([1, 1], 1), budget([1, 0], 0)]
        with self.assertRaisesRegex(ValueError, "violates a joint budget"):
            check_joint_source_bound(
                [1, 0], [3, 4], [F(-1, 2), F(1, 2)], rows, [4, 0],
                [F(1, 4), F(1, 4)])

    def test_tiny_nonzero_dual_multiplier_retains_its_contribution(self):
        scale = 2**80
        result = check_joint_source_bound(
            [0], [1], [0], [budget([scale], scale)], [F(1, scale)], [1])
        self.assertEqual(result.effective_prices, (F(1),))
        self.assertEqual(result.lower_bound, -1)
        self.assertEqual(result.primal_dual_gap, 0)

    def test_time_stretch_does_not_rescale_integrated_masses(self):
        p, c = example()
        first = verify_certificate(p, c)
        p["times"] = [0, 2, 4, 6]
        p["coefficient_lower"] = ["1/2"] * 3
        c["problem_sha256"] = problem_digest(p)
        second = verify_certificate(p, c)
        self.assertEqual(first["kinetic_cost"], second["kinetic_cost"])
        self.assertEqual(first["witness_cost"], second["witness_cost"])

    def test_dual_and_primal_tampering_rejected(self):
        p, c = example()
        for field, value in (("multipliers", [0, 0]),
                             ("multipliers", [-1, 4]),
                             ("negative_masses", [1, 0, 0]),
                             ("negative_masses", [-1, 0, 0])):
            bad = copy.deepcopy(c)
            bad[field] = value
            with self.assertRaises(ValueError):
                verify_certificate(p, bad)

    def test_problem_binding_drift_rejected(self):
        p, c = example()
        p["initial_lower"] = 100
        with self.assertRaisesRegex(ValueError, "different problem"):
            verify_certificate(p, c)

    def test_strict_schema_and_exact_scalar_inputs(self):
        p, c = example()
        for key in ("times", "coefficient_lower", "signed_mass_lower", "budgets"):
            bad = copy.deepcopy(p)
            bad[key] = "123"
            with self.assertRaisesRegex(ValueError, "JSON lists"):
                verify_certificate(bad, c)
        for key in ("values", "multipliers", "negative_masses"):
            bad = copy.deepcopy(c)
            bad[key] = {"0": 1}
            with self.assertRaisesRegex(ValueError, "JSON lists"):
                verify_certificate(p, bad)
        for value in (True, 1.0, float("nan")):
            with self.assertRaises(ValueError):
                check_joint_source_bound([value], [3], [1], [budget([1], 1)], [3])
        for weights in ([[0, 1], [0, 2]], [[True, 1]], [[2, 1]], [[0, -1]]):
            with self.assertRaises(ValueError):
                check_joint_source_bound([0], [1], [1],
                                         [{"weights": weights, "upper": 1}], [1])

    def test_duplicate_json_keys_and_cli_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"schema":1,"schema":2}')
            with self.assertRaisesRegex(ValueError, "duplicate"):
                load_json(path)
            p, c = example()
            problem_path = Path(directory) / "problem.json"
            cert_path = Path(directory) / "certificate.json"
            problem_path.write_text(json.dumps(p))
            cert_path.write_text(json.dumps(c))
            script = Path(__file__).with_name("signed_picone_joint_budget.py")
            run = subprocess.run([sys.executable, "-B", str(script), str(problem_path),
                                  str(cert_path)], capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertTrue(json.loads(run.stdout)["valid"])
            c["problem_sha256"] = "0" * 64
            cert_path.write_text(json.dumps(c))
            run = subprocess.run([sys.executable, "-B", str(script), str(problem_path),
                                  str(cert_path)], capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, 2)
            self.assertFalse(json.loads(run.stdout)["valid"])


if __name__ == "__main__":
    unittest.main()
