"""Sharp integrated-source envelopes for signed Picone witnesses.

Inputs are time-integrated signed masses and negative-variation caps, not
pointwise source densities. All PDE hypotheses remain external obligations.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from signed_picone import WitnessReceipt, rational, witness_cost


def p1_square_range(left, right):
    """Exact min/max of the square of a real affine function on one cell."""
    left, right = rational(left), rational(right)
    upper = max(left * left, right * right)
    lower = F(0) if left * right <= 0 else min(left * left, right * right)
    return lower, upper


def sharp_weighted_source_lower(weight_lower, weight_upper,
                                signed_mass_lower, negative_mass_upper):
    """Infimum of integral(w*f) for the declared scalar mass constraints.

    Require 0 <= weight_lower <= w <= weight_upper,
    integral(f) >= signed_mass_lower and integral(f_-) <= negative_mass_upper.
    The bound is valid for any such envelopes. Sharpness additionally requires
    actual essential extrema on a positive-width nonatomic cell.
    """
    lower, upper, mass, debt = map(rational, (
        weight_lower, weight_upper, signed_mass_lower, negative_mass_upper))
    if lower < 0 or upper < lower or debt < 0:
        raise ValueError("invalid nonnegative weight range or negative-mass cap")
    return lower * max(F(0), mass + debt) - upper * debt


@dataclass(frozen=True)
class IntegratedWitnessReceipt:
    scalar_receipt: WitnessReceipt
    kinetic_cost: F
    weighted_source_lower: F
    cell_source_lowers: tuple
    cell_weight_ranges: tuple

    def as_dict(self):
        result = self.scalar_receipt.as_dict()
        result.update({
            "kinetic_cost": str(self.kinetic_cost),
            "weighted_source_lower": str(self.weighted_source_lower),
            "cell_source_lowers": [str(v) for v in self.cell_source_lowers],
            "cell_weight_ranges": [[str(lo), str(hi)]
                                   for lo, hi in self.cell_weight_ranges],
            "source_data_are_integrated_masses": True,
            "negative_caps_are_independent_cell_caps": True,
            "extremal_sources_are_pde_realizable": False,
        })
        return result


def check_integrated_witness(times, coefficient_lower, signed_mass_lower,
                             negative_mass_upper, values, initial_lower):
    """Bound a signed Picone witness using separate integrated cell constraints.

    Do not repeat one global negative-mass budget as if it were a separately
    allocated budget in each cell when claiming sharpness. This function uses
    the Cartesian product of the declared per-cell constraints.
    """
    times = tuple(rational(v) for v in times)
    coefficients = tuple(rational(v) for v in coefficient_lower)
    masses = tuple(rational(v) for v in signed_mass_lower)
    debts = tuple(rational(v) for v in negative_mass_upper)
    values = tuple(rational(v) for v in values)
    n = len(coefficients)
    if len(masses) != n or len(debts) != n:
        raise ValueError("one signed mass and negative cap required per cell")
    kinetic = witness_cost(times, coefficients, [0] * n, values)
    ranges = tuple(p1_square_range(values[i], values[i + 1]) for i in range(n))
    bounds = tuple(sharp_weighted_source_lower(lo, hi, mass, debt)
                   for (lo, hi), mass, debt in zip(ranges, masses, debts))
    source_lower = sum(bounds, F(0))
    cost = kinetic - source_lower
    initial = rational(initial_lower)
    scalar = WitnessReceipt(initial, cost, initial - cost)
    return IntegratedWitnessReceipt(scalar, kinetic, source_lower, bounds, ranges)


def demo():
    result = check_integrated_witness(
        [0, F(1, 2), 1], [1, 1], [F(1, 2), F(1, 2)],
        [F(1, 16), F(1, 16)], [1, F(1, 2), 0], F(19, 20))
    return {
        "task": "NS-11-INTEGRATED",
        "fixture": "synthetic cell-integrated source bounds; no PDE trajectory",
        **result.as_dict(),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
