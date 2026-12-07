"""Keep signed pressure and nonnegative curvature debt budgets separate.

Exact finite scalar receivers only; no supplied field or budget is verified
as a same-trajectory Navier--Stokes quantity.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from signed_picone import WitnessReceipt, rational, witness_cost
from signed_picone_global import minimize_global_source_budget
from signed_picone_integrated import p1_square_range


@dataclass(frozen=True)
class SplitSourceReceipt:
    pressure_receipt: object
    nonnegative_debt_budget: F
    maximum_weight: F
    lower_bound: F

    def as_dict(self):
        return {
            "pressure_source_allocation": self.pressure_receipt.as_dict(),
            "nonnegative_debt_budget": str(self.nonnegative_debt_budget),
            "maximum_weight": str(self.maximum_weight),
            "weighted_debt_upper_bound": str(self.maximum_weight * self.nonnegative_debt_budget),
            "weighted_source_lower_bound": str(self.lower_bound),
            "pressure_and_nonnegative_debt_constraints_separate": True,
            "same_trajectory_source_constraints_verified": False,
            "extremal_sources_are_pde_realizable": False,
            "navier_stokes_blowup_proved": False,
        }


def split_source_lower(weight_lower, weight_upper, pressure_signed_mass_lower,
                       pressure_negative_mass_budget, nonnegative_debt_budget):
    """Bound integral w(P-E) with one global pressure cap and one debt cap.

    On cell i, integral P >= p_i and 0 <= lower_i <= w <= upper_i.
    Across all cells, integral P_- <= N, integral E <= e, and E >= 0.
    The bound G_P(N)-max_i(upper_i)*e is sharp in the independent scalar
    class when the weight bounds are essential extrema. Loose envelopes
    remain valid, without a sharpness assertion for the actual weight.
    """
    lower = tuple(rational(value) for value in weight_lower)
    upper = tuple(rational(value) for value in weight_upper)
    debt = rational(nonnegative_debt_budget)
    if debt < 0:
        raise ValueError("nonnegative-debt budget must be nonnegative")
    pressure = minimize_global_source_budget(
        lower, upper, pressure_signed_mass_lower, pressure_negative_mass_budget)
    maximum = max(upper)
    bound = pressure.lower_bound - maximum * debt
    return SplitSourceReceipt(pressure, debt, maximum, bound)


@dataclass(frozen=True)
class DebtFrontierReceipt:
    kind: str
    zero_debt_margin: F
    critical_debt_budget: object

    def admits_budget(self, nonnegative_debt_budget):
        debt = rational(nonnegative_debt_budget)
        if debt < 0:
            raise ValueError("nonnegative-debt budget must be nonnegative")
        if self.kind == "none":
            return False
        if self.kind == "unlimited":
            return True
        return debt < self.critical_debt_budget

    def as_dict(self):
        return {
            "debt_frontier_kind": self.kind,
            "zero_debt_margin": str(self.zero_debt_margin),
            "critical_debt_budget": (None if self.critical_debt_budget is None
                                     else str(self.critical_debt_budget)),
            "strict_debt_inequality_required": self.kind == "finite",
            "critical_debt_equality_is_inconclusive": self.kind == "finite",
            "navier_stokes_blowup_proved": False,
        }


def split_debt_frontier(weight_lower, weight_upper, pressure_signed_mass_lower,
                        pressure_negative_mass_budget, source_margin_offset):
    """Determine the strict debt target with pressure constraints held fixed."""
    source = split_source_lower(weight_lower, weight_upper, pressure_signed_mass_lower,
                                pressure_negative_mass_budget, 0)
    margin = rational(source_margin_offset) + source.lower_bound
    return _debt_frontier(margin, source.maximum_weight)


def _debt_frontier(margin, maximum_weight):
    if margin <= 0:
        return DebtFrontierReceipt("none", margin, None)
    if maximum_weight == 0:
        return DebtFrontierReceipt("unlimited", margin, None)
    return DebtFrontierReceipt("finite", margin, margin / maximum_weight)


@dataclass(frozen=True)
class SplitIntegratedWitnessReceipt:
    scalar_receipt: WitnessReceipt
    kinetic_cost: F
    source_receipt: SplitSourceReceipt
    debt_frontier: DebtFrontierReceipt

    def as_dict(self):
        result = self.scalar_receipt.as_dict()
        result.update({
            "kinetic_cost": str(self.kinetic_cost),
            "split_source": self.source_receipt.as_dict(),
            "debt_frontier": self.debt_frontier.as_dict(),
            "source_data_are_integrated_masses": True,
            "pressure_negative_and_nonnegative_debt_caps_are_global": True,
            "witness_optimized": False,
        })
        return result


def check_split_integrated_witness(
    times, coefficient_lower, pressure_signed_mass_lower,
    pressure_negative_mass_budget, nonnegative_debt_budget, values, initial_lower,
):
    """Score one endpoint-(1,0) P1 witness without bundling source budgets."""
    times = tuple(rational(value) for value in times)
    coefficients = tuple(rational(value) for value in coefficient_lower)
    values = tuple(rational(value) for value in values)
    masses = tuple(rational(value) for value in pressure_signed_mass_lower)
    kinetic = witness_cost(times, coefficients, [0] * len(coefficients), values)
    ranges = [p1_square_range(values[i], values[i + 1])
              for i in range(len(coefficients))]
    lower, upper = [lo for lo, _ in ranges], [hi for _, hi in ranges]
    source = split_source_lower(lower, upper, masses, pressure_negative_mass_budget,
                                nonnegative_debt_budget)
    initial = rational(initial_lower)
    cost = kinetic - source.lower_bound
    frontier = _debt_frontier(initial - kinetic + source.pressure_receipt.lower_bound,
                              source.maximum_weight)
    return SplitIntegratedWitnessReceipt(
        WitnessReceipt(initial, cost, initial - cost), kinetic, source, frontier)
