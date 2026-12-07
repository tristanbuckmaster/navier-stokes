"""Exact conditional Q5 curvature budgets from weighted Hessian estimates.

Inputs can be pointwise bounds or integrals on one common time set. These
functions do not establish any input estimate along a Navier--Stokes solution.
"""

from fractions import Fraction as F

from q5_power_curvature import power_coefficients
from signed_picone import rational


def _nonnegative(value, name):
    value = rational(value)
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def _dimension(dimension):
    if isinstance(dimension, bool) or not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer")
    return dimension


def _parameters(power, viscosity, young_parameter):
    coefficients = power_coefficients(power)
    nu = _nonnegative(viscosity, "viscosity")
    theta = rational(young_parameter)
    if theta <= 0:
        raise ValueError("Young parameter must be positive")
    return coefficients, nu, theta


def _receipt(coefficients, variance, **details):
    return dict(coefficients, **details,
                curvature_variance_mass_upper=variance,
                curvature_debt_mass_upper=variance / coefficients["variance_debt_denominator"],
                same_trajectory_input_bounds_verified=False,
                navier_stokes_blowup_proved=False)


def log_hessian_budget(power, viscosity, hessian_mass_upper,
                       score_variance_mass_upper, young_parameter):
    """Use H=E|Hess log eta|² and J=Var(|grad log eta|²).

    Either both upper bounds are instantaneous or both integrate over the
    same time set. The exact p=2 identity is used without Young slack.
    """
    coefficients, nu, theta = _parameters(power, viscosity, young_parameter)
    p = coefficients["observer_power"]
    h = _nonnegative(hessian_mass_upper, "log-Hessian bound")
    j = _nonnegative(score_variance_mass_upper, "score-variance bound")
    if p == 2:
        h_coefficient, j_coefficient = F(16), F(4)
    else:
        h_coefficient = 4 * p*p * (1 + theta)
        j_coefficient = p*p * (p*p*(1+theta) + (p-2)**2*(1+1/theta)) / 4
    variance = nu*nu * (h_coefficient*h + j_coefficient*j)
    return _receipt(coefficients, variance, log_hessian_coefficient=h_coefficient,
                    score_variance_coefficient=j_coefficient)


def log_hessian_only_budget(power, viscosity, hessian_mass_upper,
                            young_parameter, *, dimension=5):
    """Use J <= E G² <= (dimension+8) H/p² before log_hessian_budget."""
    d = _dimension(dimension)
    p = power_coefficients(power)["observer_power"]
    h = _nonnegative(hessian_mass_upper, "log-Hessian bound")
    return log_hessian_budget(p, viscosity, h, F(d+8)*h/(p*p), young_parameter)


def raw_hessian_budget(power, viscosity, raw_hessian_mass_upper,
                       young_parameter, *, dimension=5):
    """Bound whole curvature from Q=E|Hess eta/eta|², for p>3.

    Uses E G² <= (dimension+8) Q/(p-3)² and the raw weighted Bochner
    identity. The p=4 cancellation is retained exactly. No L-infinity or
    lower-normalizer estimate is inferred from a raw-Hessian budget.
    """
    coefficients, nu, theta = _parameters(power, viscosity, young_parameter)
    p = coefficients["observer_power"]
    if p <= 3:
        raise ValueError("raw weighted-Hessian receiver requires p>3")
    d = _dimension(dimension)
    q = _nonnegative(raw_hessian_mass_upper, "raw-Hessian bound")
    fourth_score_per_q = F(d+8)/(p-3)**2
    if p == 4:
        q_coefficient, score_coefficient = F(64), F(80)
    else:
        q_coefficient = 4*p*p*(1+theta)
        score_coefficient = p*p*((p-2)*(p+6)*(1+theta) + (p-4)**2*(1+1/theta))/4
    coefficient = q_coefficient + score_coefficient*fourth_score_per_q
    return _receipt(coefficients, nu*nu*coefficient*q,
                    raw_hessian_coefficient=coefficient,
                    fourth_score_per_raw_hessian=fourth_score_per_q,
                    dimension=d)
