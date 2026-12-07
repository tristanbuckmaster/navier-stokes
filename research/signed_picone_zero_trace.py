"""Exact zero-trace signed Picone certificates (NS-11-SIGNED-ZERO).

A nonzero zero-trace witness with nonpositive cost rules out finite scalar
continuation under the stated same-trajectory Riccati/envelope hypotheses.
It needs no lower bound on the initial scalar value. This module does not
verify those hypotheses or establish Navier--Stokes blow-up.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from signed_picone import rational, witness_cost


@dataclass(frozen=True)
class ZeroTraceReceipt:
    quadratic_cost: F
    values: tuple

    @property
    def nonpositive(self):
        return self.quadratic_cost <= 0

    def as_dict(self):
        return {
            "quadratic_cost": str(self.quadratic_cost),
            "witness": [str(value) for value in self.values],
            "nonzero_zero_trace_witness": True,
            "quadratic_cost_nonpositive": self.nonpositive,
            "initial_lower_required": False,
            "conclusion": ("conditional_scalar_noncontinuation"
                           if self.nonpositive else "inconclusive"),
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def check_zero_trace(times, coefficient_lower, source_lower, values):
    """Check a nonzero exact P1 witness with endpoint values zero.

    The public reference evaluator accepts endpoint values 1, 0. Exact
    polarization recovers this zero-trace quadratic form without a second
    implementation of the cell energy. Mesh/input bounds are inherited from
    that evaluator. A zero witness is rejected, even though its cost is zero.
    """
    times = tuple(rational(value) for value in times)
    coefficients = tuple(rational(value) for value in coefficient_lower)
    sources = tuple(rational(value) for value in source_lower)
    values = tuple(rational(value) for value in values)
    baseline = (F(1),) + (F(0),) * (len(times) - 1)
    baseline_cost = witness_cost(times, coefficients, sources, baseline)
    if len(values) != len(times) or values[0] != 0 or values[-1] != 0:
        raise ValueError("witness must match mesh and have endpoint values 0, 0")
    if not any(values):
        raise ValueError("zero-trace witness must be nonzero")
    plus = tuple(left + right for left, right in zip(baseline, values))
    minus = tuple(left - right for left, right in zip(baseline, values))
    cost = (witness_cost(times, coefficients, sources, plus)
            + witness_cost(times, coefficients, sources, minus)) / 2
    return ZeroTraceReceipt(cost - baseline_cost, values)


def demo():
    return {
        "task": "NS-11-SIGNED-ZERO",
        "fixture": "scalar only; supplied lower envelopes are unverified",
        "negative_direction": check_zero_trace(
            [0, "1/2", 1], [1, 1], [16, 16], [0, 1, 0]).as_dict(),
        "neutral_null_block": check_zero_trace(
            [0, 1, 2, 3], [1, 1, 1], [-6, 6, -6],
            [0, 1, 1, 0]).as_dict(),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
