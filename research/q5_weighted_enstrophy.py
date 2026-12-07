"""Picone-weighted physical enstrophy budgets, with exact rational arithmetic.

The inputs must enclose one actual trajectory on the entire time cells.
This module does not certify those inputs, a PDE solution, or blow-up.
"""
from dataclasses import dataclass
from fractions import Fraction as F

try:
    from .signed_picone import MAX_CELLS, WitnessReceipt, rational, witness_cost
    from .signed_picone_integrated import p1_square_range
    from .signed_picone_global import minimize_global_source_budget
except ImportError:
    from signed_picone import MAX_CELLS, WitnessReceipt, rational, witness_cost
    from signed_picone_integrated import p1_square_range
    from signed_picone_global import minimize_global_source_budget


def square_variation(left, right):
    """Return integrals of (phi^2)'_+ and (phi^2)'_- on one affine cell.

    A zero crossing has both a decreasing and an increasing portion. Merely
    taking the positive/negative endpoint difference is incorrect there.
    These quantities are variations, not average derivative densities.
    """
    left, right = rational(left), rational(right)
    if left * right < 0:
        return right * right, left * left
    difference = right * right - left * left
    return max(F(0), difference), max(F(0), -difference)


@dataclass(frozen=True)
class WeightedEnstrophyReceipt:
    weighted_viscous_dissipation_upper: F
    balance_upper: F
    coarse_upper: F
    unweighted_viscous_dissipation_upper: F
    weighted_stretching_upper: F
    enstrophy_variation_upper: F
    positive_weight_variations: tuple
    negative_weight_variations: tuple

    def as_dict(self):
        return {
            "weighted_viscous_dissipation_upper": str(self.weighted_viscous_dissipation_upper),
            "weighted_enstrophy_balance_upper": str(self.balance_upper),
            "maximum_weight_times_total_dissipation_upper": str(self.coarse_upper),
            "unweighted_viscous_dissipation_upper": str(self.unweighted_viscous_dissipation_upper),
            "weighted_stretching_upper": str(self.weighted_stretching_upper),
            "enstrophy_variation_upper": str(self.enstrophy_variation_upper),
            "positive_weight_variations": [str(x) for x in self.positive_weight_variations],
            "negative_weight_variations": [str(x) for x in self.negative_weight_variations],
            "quantity_bounded": "integral phi^2 * nu * d dt; reduced physical enstrophy",
            "cell_enstrophy_bounds_hold_throughout_cell": "required_not_verified",
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def weighted_enstrophy_budget(times, values, initial_enstrophy_upper,
                              cell_enstrophy_lower, cell_enstrophy_upper,
                              stretching_mass_upper, stretching_negative_caps,
                              *, terminal_enstrophy_lower=0):
    """Bound integral phi^2 nu*d using o'=sigma-nu*d, o,d>=0.

    phi is a continuous P1 witness with traces (1,0). In cell i, inputs
    require lower_i<=o(t)<=upper_i, integral sigma<=S_i, and integral
    sigma_-<=N_i. S_i and N_i are already time integrals. No sign of
    stretching is assumed. Bounds on o at sampled times alone do not suffice.
    """
    times = tuple(rational(x) for x in times)
    values = tuple(rational(x) for x in values)
    lower = tuple(rational(x) for x in cell_enstrophy_lower)
    upper = tuple(rational(x) for x in cell_enstrophy_upper)
    stretch = tuple(rational(x) for x in stretching_mass_upper)
    negative = tuple(rational(x) for x in stretching_negative_caps)
    start, end = map(rational, (initial_enstrophy_upper, terminal_enstrophy_lower))
    n = len(lower)
    if not 1 <= n <= MAX_CELLS or any(len(v) != n for v in (upper, stretch, negative)):
        raise ValueError("one complete set of bounds required per supported time cell")
    # Reuse the independently checked mesh and endpoint validation.
    witness_cost(times, [1] * n, [0] * n, values)
    if start < 0 or end < 0 or any(lo < 0 or hi < lo for lo, hi in zip(lower, upper)):
        raise ValueError("enstrophy enclosures must be nonnegative and ordered")
    if any(cap < 0 or bound < -cap for bound, cap in zip(stretch, negative)):
        raise ValueError("signed stretching upper bound contradicts its negative-mass cap")
    if start < lower[0] or end > upper[-1]:
        raise ValueError("endpoint and time-cell enstrophy enclosures conflict")
    if any(max(lower[i], lower[i + 1]) > min(upper[i], upper[i + 1])
           for i in range(n - 1)):
        raise ValueError("adjacent enstrophy envelopes exclude a continuous common trace")

    ranges = tuple(p1_square_range(values[i], values[i + 1]) for i in range(n))
    variations = tuple(square_variation(values[i], values[i + 1]) for i in range(n))
    weighted_stretch = sum((hi * bound + (hi - lo) * cap
                            for (lo, hi), bound, cap in zip(ranges, stretch, negative)), F(0))
    variation_bound = sum((hi * pos - lo * neg
                           for lo, hi, (pos, neg) in zip(lower, upper, variations)), F(0))
    total_dissipation = start - end + sum(stretch, F(0))
    balance = start + weighted_stretch + variation_bound
    if min(total_dissipation, balance) < 0:
        raise ValueError("enclosures contradict nonnegative enstrophy dissipation")
    coarse = max(hi for _, hi in ranges) * total_dissipation
    return WeightedEnstrophyReceipt(
        min(balance, coarse), balance, coarse, total_dissipation,
        weighted_stretch, variation_bound,
        tuple(pos for pos, _ in variations), tuple(neg for _, neg in variations))


def check_enstrophy_picone_witness(
        times, values, initial_mean_lower, viscosity, curvature_factor_upper,
        initial_enstrophy_upper, cell_enstrophy_lower, cell_enstrophy_upper,
        stretching_mass_upper, stretching_negative_caps,
        pressure_mass_lower, pressure_negative_budget,
        *, terminal_enstrophy_lower=0):
    """Check one conditional quartic Picone witness with physical debt.

    In addition to the scalar inequality m'>=m^2+P-E, require the SAME
    trajectory to obey E<=nu^2*C*d with the supplied C>=0 throughout the
    interval. E is the already-divided nonnegative curvature debt. Thus
    its weighted cap is nu*C times the weighted viscous dissipation cap.
    For the original physical receiver, C=28*M^2/z_lower. A smaller C
    requires a separate justified spatial bound; this function proves none.
    """
    times = tuple(rational(x) for x in times)
    values = tuple(rational(x) for x in values)
    nu, factor, initial = map(rational, (viscosity, curvature_factor_upper, initial_mean_lower))
    if nu <= 0 or factor < 0:
        raise ValueError("positive viscosity and nonnegative curvature factor required")
    enstrophy = weighted_enstrophy_budget(
        times, values, initial_enstrophy_upper, cell_enstrophy_lower,
        cell_enstrophy_upper, stretching_mass_upper, stretching_negative_caps,
        terminal_enstrophy_lower=terminal_enstrophy_lower)
    n = len(times) - 1
    kinetic = witness_cost(times, [1] * n, [0] * n, values)
    ranges = [p1_square_range(values[i], values[i + 1]) for i in range(n)]
    pressure = minimize_global_source_budget(
        [lo for lo, _ in ranges], [hi for _, hi in ranges],
        pressure_mass_lower, pressure_negative_budget)
    debt = nu * factor * enstrophy.weighted_viscous_dissipation_upper
    cost = kinetic - pressure.lower_bound + debt
    result = WitnessReceipt(initial, cost, initial - cost).as_dict()
    result.update({
        "enstrophy_receipt": enstrophy.as_dict(),
        "pressure_receipt": pressure.as_dict(),
        "kinetic_cost": str(kinetic),
        "weighted_curvature_debt_upper": str(debt),
        "curvature_factor_upper": str(factor),
        "curvature_factor_validated": False,
        "witness_optimized": False,
    })
    return result
