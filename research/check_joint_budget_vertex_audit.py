"""Independent exact LP-vertex audit of finite joint Picone source budgets.

This is a deterministic, bounded software regression over 40 synthetic cases.
The primal oracle enumerates vertices in (P0, P1, N0, N1) directly; it does not
use the checker's reduced objective or its analytic dual formula. A separate
dual-region enumeration proposes multipliers for the certificate checker.
No source bounds, profile, PDE trajectory or blow-up claim is verified here.

Run from the repository root after the joint-budget module is installed:
    python3 -B research/check_joint_budget_vertex_audit.py
    python3 -B -O research/check_joint_budget_vertex_audit.py

Every check raises explicitly and therefore remains active under Python -O.
This tiny fixed-dimension enumerator is not a scalable general LP algorithm.
"""
from fractions import Fraction as F
from itertools import combinations
import hashlib
import json
import random

from signed_picone_joint_budget import check_joint_source_bound


SEED = 12126
CASE_COUNT = 40


def _require(condition, message):
    if not condition:
        raise AssertionError(message)


def _dot(left, right):
    return sum((x * y for x, y in zip(left, right)), F(0))


def _solve_square(rows, rhs):
    """Exact Gaussian elimination; None denotes a singular intersection."""
    n = len(rhs)
    matrix = [list(map(F, row)) + [F(bound)] for row, bound in zip(rows, rhs)]
    for column in range(n):
        pivot = next((i for i in range(column, n) if matrix[i][column]), None)
        if pivot is None:
            return None
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        divisor = matrix[column][column]
        matrix[column] = [value / divisor for value in matrix[column]]
        for i in range(n):
            if i != column:
                factor = matrix[i][column]
                matrix[i] = [x - factor * y for x, y in zip(matrix[i], matrix[column])]
    return tuple(row[-1] for row in matrix)


def _primal_vertex_optimum(lower, upper, mass, weights, caps):
    # Variables are (P0, P1, N0, N1), and every row is A x <= b.
    # P,N >= 0; P-N >= L; C N <= D.
    planes = [
        ([-1, 0, 0, 0], 0), ([0, -1, 0, 0], 0),
        ([0, 0, -1, 0], 0), ([0, 0, 0, -1], 0),
        ([-1, 0, 1, 0], -mass[0]), ([0, -1, 0, 1], -mass[1]),
    ]
    planes.extend(([0, 0, *row], cap) for row, cap in zip(weights, caps))
    objective = [*lower, -upper[0], -upper[1]]
    feasible_vertices = []
    for indices in combinations(range(len(planes)), 4):
        point = _solve_square([planes[i][0] for i in indices],
                              [planes[i][1] for i in indices])
        if point is not None and all(_dot(row, point) <= cap for row, cap in planes):
            feasible_vertices.append((_dot(objective, point), point))
    _require(feasible_vertices, "synthetic primal has no feasible vertex")
    # The two individual caps bound N. Nonnegative positive-mass costs let
    # P be reduced to its smallest feasible value. Thus a finite minimum is
    # attained at a vertex of this pointed polyhedron, including zero costs.
    return min(feasible_vertices)


def _dual_candidates(lower, upper, weights):
    # lambda >= 0, prices C^T lambda >= u-l. The piecewise dual formula has
    # additional region boundaries at price_i = u_i. Enumerate their vertices
    # only to propose candidates; correctness comes from the separate checker
    # and comparison with the independently enumerated four-variable primal.
    planes = [([1, 0, 0], 0), ([0, 1, 0], 0), ([0, 0, 1], 0)]
    for cell in range(2):
        column = [weights[row][cell] for row in range(3)]
        planes.extend(((column, upper[cell] - lower[cell]), (column, upper[cell])))
    for indices in combinations(range(len(planes)), 3):
        multipliers = _solve_square([planes[i][0] for i in indices],
                                    [planes[i][1] for i in indices])
        if multipliers is None or any(value < 0 for value in multipliers):
            continue
        prices = [sum((weights[row][cell] * multipliers[row] for row in range(3)), F(0))
                  for cell in range(2)]
        if all(prices[i] >= upper[i] - lower[i] for i in range(2)):
            yield multipliers


def run_audit():
    rng = random.Random(SEED)
    records = []
    checked_certificates = 0
    for case in range(CASE_COUNT):
        lower = [F(rng.randrange(4)) for _ in range(2)]
        upper = [value + rng.randrange(4) for value in lower]
        mass = [F(rng.randrange(-3, 4)) for _ in range(2)]
        weights = [[F(1), F(0)], [F(0), F(1)],
                   [F(rng.randrange(1, 4)), F(rng.randrange(1, 4))]]
        caps = [F(rng.randrange(6)) for _ in range(3)]
        oracle_value, primal = _primal_vertex_optimum(lower, upper, mass, weights, caps)
        budgets = [{"weights": [[i, str(value)] for i, value in enumerate(row) if value],
                    "upper": str(cap)} for row, cap in zip(weights, caps)]
        receipts = []
        for multipliers in _dual_candidates(lower, upper, weights):
            receipt = check_joint_source_bound(
                lower, upper, mass, budgets, multipliers, primal[2:])
            _require(receipt.lower_bound <= oracle_value,
                     f"case {case}: accepted dual exceeds independent primal optimum")
            _require(receipt.primal_value == oracle_value,
                     f"case {case}: checker disagrees with independent primal value")
            receipts.append(receipt)
        _require(receipts, f"case {case}: no feasible dual candidate found")
        best = max(receipts, key=lambda receipt: receipt.lower_bound)
        _require(best.lower_bound == oracle_value,
                 f"case {case}: best dual differs from independent primal optimum")
        _require(best.primal_dual_gap == 0,
                 f"case {case}: optimal certificate has a nonzero gap")
        flags = best.as_dict()
        _require(flags["finite_optimality_certified"] is True,
                 f"case {case}: finite optimality was not recognized")
        _require(flags["same_trajectory_source_constraints_verified"] is False,
                 f"case {case}: synthetic regression claimed trajectory verification")
        _require(flags["navier_stokes_blowup_proved"] is False,
                 f"case {case}: synthetic regression claimed PDE blow-up")
        checked_certificates += len(receipts)
        records.append({
            "lower": list(map(str, lower)), "upper": list(map(str, upper)),
            "mass": list(map(str, mass)), "budgets": budgets,
            "primal_optimum": str(oracle_value),
        })
    data = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("ascii")
    return {
        "seed": SEED, "synthetic_cases": len(records),
        "checked_dual_certificates": checked_certificates,
        "case_results_sha256": hashlib.sha256(data).hexdigest(),
        "all_finite_optima_equal": True,
        "scope": "finite_synthetic_rational_LP_regression",
        "same_trajectory_source_constraints_verified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
