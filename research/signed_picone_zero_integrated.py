"""Zero-trace Picone certificates from integrated signed-source constraints.

Both endpoints are zero and the witness must be nonzero. Exact nonpositive
upper cost gives a conditional scalar contradiction without an initial-value
bound. Supplied source/coefficient constraints are not verified PDE data.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from signed_picone import rational
from signed_picone_global import minimize_global_source_budget
from signed_picone_integrated import p1_square_range, sharp_weighted_source_lower
from signed_picone_zero_trace import ZeroTraceReceipt, check_zero_trace


@dataclass(frozen=True)
class ZeroTraceIntegratedReceipt:
    scalar_receipt: ZeroTraceReceipt
    kinetic_cost: F
    weighted_source_lower: F
    cell_weight_ranges: tuple
    cell_source_lowers: tuple
    source_receipt: object

    def as_dict(self):
        result = self.scalar_receipt.as_dict()
        result.update({
            "quadratic_cost_is_conservative_upper_bound": True,
            "kinetic_cost": str(self.kinetic_cost),
            "weighted_source_lower": str(self.weighted_source_lower),
            "cell_weight_ranges": [[str(lo), str(hi)]
                                   for lo, hi in self.cell_weight_ranges],
            "source_data_are_integrated_masses": True,
            "negative_mass_budget_is_global": self.source_receipt is not None,
            "negative_caps_are_independent_cell_caps": self.source_receipt is None,
            "extremal_sources_are_pde_realizable": False,
        })
        if self.source_receipt is None:
            result["cell_source_lowers"] = [str(value) for value in self.cell_source_lowers]
        else:
            result["source_allocation"] = self.source_receipt.as_dict()
        return result


def _kinetic_and_ranges(times, coefficient_lower, values):
    coefficients = tuple(rational(value) for value in coefficient_lower)
    kinetic = check_zero_trace(times, coefficients, [0] * len(coefficients), values)
    ranges = tuple(p1_square_range(kinetic.values[i], kinetic.values[i + 1])
                   for i in range(len(coefficients)))
    return kinetic, ranges


def check_zero_trace_integrated(times, coefficient_lower, signed_mass_lower,
                                negative_mass_upper, values):
    """Use separately supplied integrated negative-mass caps on each cell."""
    kinetic, ranges = _kinetic_and_ranges(times, coefficient_lower, values)
    masses = tuple(rational(value) for value in signed_mass_lower)
    debts = tuple(rational(value) for value in negative_mass_upper)
    if len(masses) != len(ranges) or len(debts) != len(ranges):
        raise ValueError("one signed mass and negative cap required per cell")
    bounds = tuple(sharp_weighted_source_lower(lo, hi, mass, debt)
                   for (lo, hi), mass, debt in zip(ranges, masses, debts))
    source = sum(bounds, F(0))
    scalar = ZeroTraceReceipt(kinetic.quadratic_cost - source, kinetic.values)
    return ZeroTraceIntegratedReceipt(
        scalar, kinetic.quadratic_cost, source, ranges, bounds, None)


def check_zero_trace_global_integrated(times, coefficient_lower,
                                       signed_mass_lower, negative_mass_budget,
                                       values):
    """Use one shared integrated negative-mass budget, allocated exactly.

    The existing global optimizer certifies the finite allocation by exact
    primal-dual equality. This does not search over witness values.
    """
    kinetic, ranges = _kinetic_and_ranges(times, coefficient_lower, values)
    source = minimize_global_source_budget(
        [lo for lo, _ in ranges], [hi for _, hi in ranges],
        signed_mass_lower, negative_mass_budget)
    scalar = ZeroTraceReceipt(kinetic.quadratic_cost - source.lower_bound,
                              kinetic.values)
    return ZeroTraceIntegratedReceipt(
        scalar, kinetic.quadratic_cost, source.lower_bound, ranges, (), source)
