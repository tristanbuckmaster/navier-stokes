"""Exact strict-margin budget frontiers for a fixed signed Picone witness.

This certifies the finite source-mass receiver's budget threshold. Source
constraints and witness data are not certified as coming from any PDE.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import heapq

from signed_picone import rational, witness_cost
from signed_picone_integrated import p1_square_range
from signed_picone_global import _problem, check_global_allocation


@dataclass(frozen=True)
class BudgetFrontierReceipt:
    kind: str
    zero_budget_margin: F
    critical_budget: object
    boundary_source_receipt: object
    limiting_margin: object

    def admits_budget(self, negative_mass_budget):
        """Whether this fixed receiver has strict positive scalar margin."""
        budget = rational(negative_mass_budget)
        if budget < 0:
            raise ValueError("negative-mass budget must be nonnegative")
        if self.kind == "none":
            return False
        if self.kind == "unlimited":
            return True
        return budget < self.critical_budget

    def as_dict(self):
        return {
            "frontier_kind": self.kind,
            "zero_budget_margin": str(self.zero_budget_margin),
            "critical_budget": None if self.critical_budget is None else str(self.critical_budget),
            "strict_budget_inequality_required": self.kind == "finite",
            "critical_budget_equality_is_inconclusive": self.kind == "finite",
            "limiting_margin": None if self.limiting_margin is None else str(self.limiting_margin),
            "boundary_source_receipt": (None if self.boundary_source_receipt is None
                                        else self.boundary_source_receipt.as_dict()),
            "scope": "conditional_fixed_witness_global_source_budget_frontier",
            "same_trajectory_source_constraints_verified": False,
            "witness_optimized": False,
            "navier_stokes_blowup_proved": False,
        }


def check_budget_frontier(
    weight_lower, weight_upper, signed_mass_lower, source_margin_offset,
    kind, critical_budget=None, negative_masses=None, dual_threshold=None,
):
    """Independently check a proposed frontier without running its search.

The scalar margin is offset + G(D). A finite frontier is certified by an
exact feasible allocation with positive dual slope and zero boundary margin.
The same dual line is positive below the boundary; feasibility is preserved
above it, where the worst-case margin is therefore nonpositive.
"""
    lower, upper, mass, _ = _problem(weight_lower, weight_upper, signed_mass_lower, 0)
    offset = rational(source_margin_offset)
    base = sum((lo * max(F(0), bound) for lo, bound in zip(lower, mass)), F(0))
    margin = offset + base
    terminal_gain = max(hi - lo for lo, hi in zip(lower, upper))
    limiting = None
    if terminal_gain == 0:
        limiting = margin - sum((hi * max(F(0), -bound)
                                 for hi, bound in zip(upper, mass)), F(0))
    if kind in ("none", "unlimited"):
        if any(value is not None for value in
               (critical_budget, negative_masses, dual_threshold)):
            raise ValueError("nonfinite frontier must not carry a boundary certificate")
        if kind == "none" and margin > 0:
            raise ValueError("zero-budget margin is strictly positive")
        if kind == "unlimited" and (limiting is None or limiting <= 0):
            raise ValueError("unlimited frontier lacks a strictly positive limiting margin")
        return BudgetFrontierReceipt(kind, margin, None, None, limiting)
    if kind != "finite":
        raise ValueError("unknown frontier kind")
    if any(value is None for value in (critical_budget, negative_masses, dual_threshold)):
        raise ValueError("finite frontier requires a complete boundary certificate")
    budget, threshold = rational(critical_budget), rational(dual_threshold)
    if margin <= 0 or budget <= 0 or threshold <= 0:
        raise ValueError("finite frontier requires positive initial margin, budget, and dual slope")
    boundary = check_global_allocation(lower, upper, mass, budget, negative_masses, threshold)
    if offset + boundary.lower_bound != 0:
        raise ValueError("boundary margin must be exactly zero")
    return BudgetFrontierReceipt("finite", margin, budget, boundary, limiting)


def source_budget_frontier(
    weight_lower, weight_upper, signed_mass_lower, source_margin_offset,
):
    """Find the exact budget interval with positive offset + G(D).

Marginal benefits are consumed until they equal the available zero-budget
margin. This takes O(N log N) rational arithmetic operations and is followed
by an independent primal-dual check. No rational bit-cost bound is asserted.
"""
    lower, upper, mass, _ = _problem(weight_lower, weight_upper, signed_mass_lower, 0)
    offset = rational(source_margin_offset)
    base = sum((lo * max(F(0), bound) for lo, bound in zip(lower, mass)), F(0))
    margin = offset + base
    if margin <= 0:
        return check_budget_frontier(lower, upper, mass, offset, "none")
    terminal_gain = max(hi - lo for lo, hi in zip(lower, upper))
    maximum_finite_benefit = sum((hi * max(F(0), -bound)
                                 for hi, bound in zip(upper, mass)), F(0))
    if terminal_gain == 0 and margin > maximum_finite_benefit:
        return check_budget_frontier(lower, upper, mass, offset, "unlimited")

    heap = []
    for index, (lo, hi, bound) in enumerate(zip(lower, upper, mass)):
        capacity = max(F(0), -bound)
        heap.append((-hi, index, capacity) if capacity
                    else (-(hi - lo), index, None))
    heapq.heapify(heap)
    allocation = [F(0) for _ in lower]
    remaining = margin
    while remaining > 0:
        negative_gain, index, capacity = heapq.heappop(heap)
        threshold = -negative_gain
        if threshold <= 0:
            raise ArithmeticError("finite frontier search exhausted positive marginal gains")
        take = remaining / threshold
        if capacity is not None:
            take = min(take, capacity)
        allocation[index] += take
        remaining -= threshold * take
        if remaining and capacity is not None and take == capacity:
            heapq.heappush(heap, (-(upper[index] - lower[index]), index, None))
    return check_budget_frontier(
        lower, upper, mass, offset, "finite", sum(allocation, F(0)),
        allocation, threshold,
    )


@dataclass(frozen=True)
class IntegratedBudgetFrontierReceipt:
    kinetic_cost: F
    initial_lower: F
    frontier: BudgetFrontierReceipt

    def as_dict(self):
        result = self.frontier.as_dict()
        result.update({
            "kinetic_cost": str(self.kinetic_cost),
            "initial_lower_bound": str(self.initial_lower),
            "source_data_are_integrated_masses": True,
            "negative_mass_budget_is_global": True,
            "extremal_sources_are_pde_realizable": False,
        })
        return result


def integrated_witness_budget_frontier(
    times, coefficient_lower, signed_mass_lower, values, initial_lower,
):
    """Return the negative-mass target for one supplied P1 Picone witness."""
    times = tuple(rational(value) for value in times)
    coefficients = tuple(rational(value) for value in coefficient_lower)
    values = tuple(rational(value) for value in values)
    kinetic = witness_cost(times, coefficients, [0] * len(coefficients), values)
    ranges = [p1_square_range(values[i], values[i + 1])
              for i in range(len(coefficients))]
    initial = rational(initial_lower)
    frontier = source_budget_frontier(
        [lo for lo, _ in ranges], [hi for _, hi in ranges],
        signed_mass_lower, initial - kinetic,
    )
    return IntegratedBudgetFrontierReceipt(kinetic, initial, frontier)
