"""Conditional corrected-observer Picone bounds from one Fisher-action cap.

The scalar hypotheses are n=m+b, n'=m*m+F, b>=0 and integral(b)<=B on
the same finite interval. Source budgets concern F, not the source of a
different Riccati observer. This module checks finite rational arithmetic;
it never verifies those hypotheses on a Navier--Stokes trajectory.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from signed_picone import MAX_CELLS, WitnessReceipt, rational, witness_cost
from signed_picone_joint_budget import MAX_BUDGETS, check_joint_source_bound


def _array(values, name, maximum):
    if not isinstance(values, (list, tuple)) or not 1 <= len(values) <= maximum:
        raise ValueError(f"{name} must be a bounded nonempty list or tuple")
    return tuple(rational(value) for value in values)


@dataclass(frozen=True)
class FisherWitnessGeometry:
    times: tuple
    values: tuple
    kinetic_cost: F
    weight_supremum: F
    cell_weight_suprema: tuple
    cell_square_ranges: tuple


def p1_fisher_geometry(times, values):
    """Exact E=int(phi'^2) and ess sup(-2*phi*phi') for decreasing P1 phi.

    The witness is continuous, nonnegative and nonincreasing with traces
    phi(s)=1 and phi(T)=0. One-sided cell limits determine the essential
    supremum, including when the derivative jumps at an interior node.
    """
    times = _array(times, "times", MAX_CELLS + 1)
    values = _array(values, "values", MAX_CELLS + 1)
    n = len(times) - 1
    if n < 1 or len(values) != len(times):
        raise ValueError("witness and mesh dimensions disagree")
    # Reuse the checked mesh, traces and exact unit-coefficient kinetic cost.
    kinetic = witness_cost(times, [1] * n, [0] * n, values)
    if any(value < 0 for value in values) or any(
            left < right for left, right in zip(values, values[1:])):
        raise ValueError("Fisher-action witness must be nonnegative and nonincreasing")
    maxima, ranges = [], []
    for i, (left, right) in enumerate(zip(values, values[1:])):
        width = times[i + 1] - times[i]
        maxima.append(2 * left * (left - right) / width)
        ranges.append((right * right, left * left))
    return FisherWitnessGeometry(
        times, values, kinetic, max(maxima), tuple(maxima), tuple(ranges))


def conditional_first_passage_action_upper(p, deficit_increment_upper):
    """Return Delta/[2(p-1)] ONLY under the external first-passage premises.

    On the exact interval of use require p>1, b>=0, m<=K almost everywhere,
    D'=2(p-1)*(K-m+b), and D(T)-D(s)<=Delta. Then integral(b)<=the result.
    In particular the identity without m<=K does not imply this bound.
    Arithmetic validation here does not establish any of these PDE premises.
    """
    p, delta = rational(p), rational(deficit_increment_upper)
    if p <= 1 or delta < 0:
        raise ValueError("require p>1 and a nonnegative deficit increment cap")
    return delta / (2 * (p - 1))


def check_fisher_action_witness(
        times, signed_mass_lower, budgets, values, initial_lower, multipliers,
        *, fisher_action_upper, fisher_initial_lower=0, negative_masses=None):
    """Combine a joint source dual for F with a conditional Fisher-action cap.

    On this same mesh/interval assume finite absolutely continuous m,b,
    n=m+b, n'=m^2+F a.e., F integrable, b>=0, integral(b)<=B, and
    b(s)>=b0_lower>=0. ``initial_lower`` bounds m(s), NOT n(s) or m(s)-b(s).

    The source budgets are those accepted by check_joint_source_bound:
    integral(cell_i,F)>=L_i and C*N<=D, N_i=integral(cell_i,F_-).
    They must include the complete corrected source in the same convention.
    The quadratic coefficient is exactly one; no variable coefficient is
    silently imported from the uncorrected scalar receiver.

    For phi represented by values, the certified upper is
      E_phi - source_lower + ess_sup(-2*phi*phi')*B - b0_lower.
    A strict initial margin is conditional scalar noncontinuation only.
    """
    geometry = p1_fisher_geometry(times, values)
    action, opening = rational(fisher_action_upper), rational(fisher_initial_lower)
    if action < 0 or opening < 0:
        raise ValueError("Fisher action cap and opening lower bound must be nonnegative")
    if action == 0 and opening > 0:
        raise ValueError("zero action is incompatible with a positive continuous opening")
    initial = rational(initial_lower)
    masses = _array(signed_mass_lower, "signed_mass_lower", MAX_CELLS)
    prices = _array(multipliers, "multipliers", MAX_BUDGETS)
    allocation = (None if negative_masses is None else
                  _array(negative_masses, "negative_masses", MAX_CELLS))
    source = check_joint_source_bound(
        [lo for lo, _ in geometry.cell_square_ranges],
        [hi for _, hi in geometry.cell_square_ranges],
        masses, budgets, prices, allocation)
    correction = geometry.weight_supremum * action - opening
    cost = geometry.kinetic_cost - source.lower_bound + correction
    receipt = WitnessReceipt(initial, cost, initial - cost).as_dict()
    receipt.update({
        "task": "NS-11-FISHER-ACTION",
        "observer_identity": "n=m+b; n'=m^2+F",
        "initial_lower_applies_to": "m(s)",
        "source_budget_applies_to": "complete corrected source F",
        "quadratic_coefficient": "1",
        "time_interval": [str(geometry.times[0]), str(geometry.times[-1])],
        "witness_values": [str(value) for value in geometry.values],
        "kinetic_cost": str(geometry.kinetic_cost),
        "fisher_weight_supremum": str(geometry.weight_supremum),
        "fisher_weight_integral": "1",
        "cell_fisher_weight_suprema": [str(value)
                                       for value in geometry.cell_weight_suprema],
        "fisher_action_upper": str(action),
        "fisher_initial_lower": str(opening),
        "fisher_correction_upper": str(correction),
        "joint_source_certificate": source.as_dict(),
        "source_data_are_integrated_masses": True,
        "same_trajectory_corrected_identity_verified": False,
        "same_trajectory_fisher_bounds_verified": False,
        "pde_realizability_of_extremizers_verified": False,
    })
    return receipt


def demo():
    """A synthetic strict scalar margin; no first-passage PDE data are used."""
    result = check_fisher_action_witness(
        [0, F(1, 2), 1], [0, 0],
        [{"weights": [[0, 1], [1, 1]], "upper": 0}],
        [1, F(1, 2), 0], F(5, 4), [1],
        fisher_action_upper=F(1, 10), negative_masses=[0, 0])
    return {
        "fixture": "synthetic corrected scalar assumptions only; no PDE trajectory",
        "conditional_witness": result,
        "p365_first_passage_arithmetic_only": {
            "p": 365,
            "deficit_increment_upper": "253/20000",
            "fisher_action_upper": str(conditional_first_passage_action_upper(
                365, F(253, 20000))),
            "requires_peak_compression_dominates_mean": True,
            "first_passage_pde_premises_verified": False,
            "used_in_synthetic_witness": False,
        },
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
