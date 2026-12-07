"""Exact global negative-mass budgets for signed Picone source receivers.

This solves a finite scalar mass-allocation problem. It does not establish
source estimates along a PDE trajectory or prove Navier--Stokes blow-up.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import heapq

from signed_picone import MAX_CELLS, WitnessReceipt, rational, witness_cost
from signed_picone_integrated import p1_square_range


def _problem(weight_lower, weight_upper, signed_mass_lower, negative_mass_budget):
    lower = tuple(rational(value) for value in weight_lower)
    upper = tuple(rational(value) for value in weight_upper)
    mass = tuple(rational(value) for value in signed_mass_lower)
    budget = rational(negative_mass_budget)
    if not 1 <= len(lower) <= MAX_CELLS:
        raise ValueError("cell count outside supported range")
    if len(upper) != len(lower) or len(mass) != len(lower):
        raise ValueError("weight and signed-mass lengths disagree")
    if budget < 0:
        raise ValueError("negative-mass budget must be nonnegative")
    if any(lo < 0 or hi < lo for lo, hi in zip(lower, upper)):
        raise ValueError("weight bounds must satisfy 0 <= lower <= upper")
    return lower, upper, mass, budget


@dataclass(frozen=True)
class GlobalSourceReceipt:
    lower_bound: F
    negative_masses: tuple
    positive_masses: tuple
    negative_mass_budget: F
    dual_threshold: F
    dual_value: F

    def as_dict(self):
        return {
            "weighted_source_lower_bound": str(self.lower_bound),
            "negative_mass_allocation": [str(value) for value in self.negative_masses],
            "positive_mass_allocation": [str(value) for value in self.positive_masses],
            "negative_mass_budget": str(self.negative_mass_budget),
            "negative_mass_used": str(sum(self.negative_masses, F(0))),
            "dual_threshold": str(self.dual_threshold),
            "dual_value": str(self.dual_value),
            "exact_primal_dual_equality": self.lower_bound == self.dual_value,
            "scope": "conditional_finite_scalar_mass_allocation",
            "same_trajectory_source_constraints_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def check_global_allocation(
    weight_lower, weight_upper, signed_mass_lower, negative_mass_budget,
    negative_masses, dual_threshold,
):
    """Certify a proposed optimum by feasibility and exact primal-dual equality.

    This checker does not run or trust the greedy optimizer. For lambda >=
    max_i(u_i-l_i), the dual lower bound is
      sum l_i*max(0,L_i) - lambda*D
          - sum max(0,-L_i)*max(0,u_i-lambda).
    Equality with a feasible allocation certifies the finite mass LP optimum.
    """
    lower, upper, mass, budget = _problem(
        weight_lower, weight_upper, signed_mass_lower, negative_mass_budget
    )
    negative = tuple(rational(value) for value in negative_masses)
    threshold = rational(dual_threshold)
    if len(negative) != len(lower):
        raise ValueError("negative-mass allocation length disagrees")
    if any(value < 0 for value in negative) or sum(negative, F(0)) > budget:
        raise ValueError("negative-mass allocation is infeasible")
    if threshold < max(hi - lo for lo, hi in zip(lower, upper)):
        raise ValueError("dual threshold is below an unbounded marginal gain")
    positive = tuple(max(F(0), bound + value) for bound, value in zip(mass, negative))
    primal = sum(
        (lo * pos - hi * neg for lo, hi, pos, neg
         in zip(lower, upper, positive, negative)), F(0)
    )
    dual = sum((lo * max(F(0), bound) for lo, bound in zip(lower, mass)), F(0))
    dual -= threshold * budget
    dual -= sum(
        (max(F(0), -bound) * max(F(0), hi - threshold)
         for hi, bound in zip(upper, mass)), F(0)
    )
    if primal != dual:
        raise ValueError("allocation fails exact primal-dual equality")
    return GlobalSourceReceipt(primal, negative, positive, budget, threshold, dual)


def minimize_global_source_budget(
    weight_lower, weight_upper, signed_mass_lower, negative_mass_budget,
):
    """Return the sharp finite mass-allocation lower bound and a dual receipt.

    Each cell's source has integral >= L_i. Its negative mass N_i has no
    separate cap; all cells share sum N_i <= D. Weight bounds are nonnegative.

    Marginal benefit is u_i until N_i reaches max(0,-L_i), then u_i-l_i.
    A heap exposes only the next available segment, so precedence is respected.
    There are at most N finite-segment removals and one unbounded removal:
    O(N log N) exact arithmetic operations, without a bound on rational bit size.
    """
    lower, upper, mass, budget = _problem(
        weight_lower, weight_upper, signed_mass_lower, negative_mass_budget
    )
    heap = []
    for index, (lo, hi, bound) in enumerate(zip(lower, upper, mass)):
        initial_capacity = max(F(0), -bound)
        if initial_capacity:
            heap.append((-hi, index, initial_capacity))
        else:
            heap.append((-(hi - lo), index, None))
    heapq.heapify(heap)
    allocation = [F(0) for _ in lower]
    remaining = budget
    threshold = -heap[0][0]
    while remaining > 0:
        negative_gain, index, capacity = heapq.heappop(heap)
        threshold = -negative_gain
        take = remaining if capacity is None else min(remaining, capacity)
        allocation[index] += take
        remaining -= take
        if capacity is not None and take == capacity:
            heapq.heappush(heap, (-(upper[index] - lower[index]), index, None))
    return check_global_allocation(
        lower, upper, mass, budget, allocation, threshold
    )


@dataclass(frozen=True)
class GlobalIntegratedWitnessReceipt:
    scalar_receipt: WitnessReceipt
    kinetic_cost: F
    source_receipt: GlobalSourceReceipt

    def as_dict(self):
        result = self.scalar_receipt.as_dict()
        result.update({
            "kinetic_cost": str(self.kinetic_cost),
            "source_allocation": self.source_receipt.as_dict(),
            "source_data_are_integrated_masses": True,
            "negative_mass_budget_is_global": True,
            "extremal_sources_are_pde_realizable": False,
        })
        return result


def check_global_integrated_witness(
    times, coefficient_lower, signed_mass_lower, negative_mass_budget,
    values, initial_lower,
):
    """Score a supplied P1 Picone witness with one shared negative-mass budget.

    This minimizes the adverse source allocation at a fixed witness; it does
    not minimize over witness values or establish any PDE input envelope.
    """
    times = tuple(rational(value) for value in times)
    coefficients = tuple(rational(value) for value in coefficient_lower)
    values = tuple(rational(value) for value in values)
    kinetic = witness_cost(times, coefficients, [0] * len(coefficients), values)
    ranges = [p1_square_range(values[i], values[i + 1])
              for i in range(len(coefficients))]
    source = minimize_global_source_budget(
        [lo for lo, _ in ranges], [hi for _, hi in ranges],
        signed_mass_lower, negative_mass_budget,
    )
    cost = kinetic - source.lower_bound
    initial = rational(initial_lower)
    scalar = WitnessReceipt(initial, cost, initial - cost)
    return GlobalIntegratedWitnessReceipt(scalar, kinetic, source)
