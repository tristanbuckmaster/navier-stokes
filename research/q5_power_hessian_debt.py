"""High-power Q5 curvature debt from a same-observer Hessian budget.

The weighted identity is analytic under stated integration-by-parts hypotheses.
This module checks exact supplied moments; it does not verify PDE inputs.
"""
from fractions import Fraction as F

from signed_picone import rational


def weighted_identity_coefficients(power):
    p = rational(power)
    if p < 4:
        raise ValueError("this weighted identity interface requires power >= 4")
    return {
        "observer_power": p,
        "laplacian_weight": 4 * p * p * (p - 4) / (3 * (p - 2)),
        "hessian_weight": 8 * p * p * (p - 1) / (3 * (p - 2)),
        "gradient_quartic_weight": p * p * (p - 1) * (9 - p) / 3,
    }


def check_weighted_hessian_identity(power, laplacian_moment, hessian_moment,
                                    gradient_quartic_moment, curvature_moment):
    """Check J_p=c_A A_p+c_B H_p+c_I I_p for exact supplied spatial moments."""
    coefficients = weighted_identity_coefficients(power)
    a, h, i, j = map(rational, (laplacian_moment, hessian_moment,
                               gradient_quartic_moment, curvature_moment))
    if min(a, h, i, j) < 0:
        raise ValueError("weighted squared moments must be nonnegative")
    computed = (coefficients["laplacian_weight"] * a
                + coefficients["hessian_weight"] * h
                + coefficients["gradient_quartic_weight"] * i)
    if computed != j:
        raise ValueError("supplied moments fail the exact weighted identity")
    return dict(coefficients, curvature_moment=j,
                high_power_sign_condition=coefficients["observer_power"] >= 9,
                spatial_integrals_verified=False,
                navier_stokes_blowup_proved=False)


def high_power_hessian_debt_bound(power, viscosity, normalizer_lower,
                                  peak_upper, hessian_squared_budget):
    """Bound debt, not raw curvature variance, for an integer observer p>=9.

    For a snapshot use a bound on ||D² eta||_2². For a time integral use its
    time-integrated bound, with uniform Z_p >= normalizer_lower and
    ||eta||_infinity <= peak_upper on that same interval.
    Integer p keeps all operations rational; the analytic theorem allows real p>=9.
    """
    p, nu, z, peak, hessian = map(
        rational, (power, viscosity, normalizer_lower, peak_upper,
                   hessian_squared_budget))
    if p < 9 or p.denominator != 1:
        raise ValueError("exact rational debt API requires an integer power >= 9")
    if nu < 0 or z <= 0 or peak <= 0 or hessian < 0:
        raise ValueError("invalid viscosity, normalizer, peak or Hessian budget")
    coefficient = p * p / (2 * p - 1)
    bound = coefficient * nu * nu * peak ** (int(p) - 2) * hessian / z
    return {
        "observer_power": p,
        "hessian_debt_coefficient": coefficient,
        "curvature_debt_upper": bound,
        "already_bounds_debt_not_variance": True,
        "same_trajectory_norm_budgets_verified": False,
        "navier_stokes_blowup_proved": False,
    }

