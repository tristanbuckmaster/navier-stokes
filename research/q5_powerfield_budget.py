"""Conditional Q5 curvature budgets from the powered field psi=eta**(p/2).

Every spatial integral is for psi in the full Euclidean lift. Time inputs
are integrals of spatially normalized quantities on one common interval.
The exact rational arithmetic does not certify those analytic premises.
"""

from fractions import Fraction as F

from q5_power_curvature import power_coefficients
from signed_picone import rational


def _nonnegative(value, name):
    value = rational(value)
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def powerfield_coefficients(power):
    """Return centered Young coefficients with theta=3/p, for rational p>=2."""
    coefficients = power_coefficients(power)
    p = coefficients["observer_power"]
    return dict(coefficients, normalized_h2_coefficient=(p + 3)**2 / p**2,
                fisher_square_subtraction=(3*p*p + 10*p + 3) / (3*p*p),
                young_parameter=3/p, fourth_gradient_constant=F(9))


def _receipt(coefficients, variance, **details):
    return dict(coefficients, **details,
                curvature_variance_upper=variance,
                curvature_debt_upper=variance / coefficients["variance_debt_denominator"],
                spatial_integrals_verified=False,
                same_trajectory_time_budget_verified=False,
                canonical_seed_identity_verified=False,
                navier_stokes_blowup_proved=False)


def powerfield_snapshot_bound(power, viscosity, mass, gradient_integral,
                              laplacian_square_integral):
    """Use Z=integral psi², K=integral |grad psi|², H=integral (Delta psi)².

    Q=H/Z and I=K/Z, so the centered upper bound is
    16 nu² [a(p) Q - c(p) I²]. The necessary condition I²<=Q is checked;
    positivity, H² membership, finite fourth-gradient integral and the
    relation psi=eta**(p/2) remain unverified input hypotheses.
    """
    coefficients = powerfield_coefficients(power)
    nu = _nonnegative(viscosity, "viscosity")
    z = rational(mass)
    gradient = _nonnegative(gradient_integral, "gradient integral")
    h2 = _nonnegative(laplacian_square_integral, "Laplacian-square integral")
    if z <= 0:
        raise ValueError("powered-field mass must be positive")
    q, i = h2/z, gradient/z
    if i*i > q:
        raise ValueError("supplied moments violate I²<=Q")
    uncentered = 16*nu*nu*coefficients["normalized_h2_coefficient"]*q
    variance = uncentered - 16*nu*nu*coefficients["fisher_square_subtraction"]*i*i
    return _receipt(coefficients, variance, normalized_h2=q, normalized_fisher=i,
                    curvature_uncentered_upper=uncentered,
                    scope="conditional_single_snapshot_powered_field")


def powerfield_time_budget(power, viscosity, normalized_h2_mass_upper,
                           normalized_fisher_square_mass_lower=0):
    """Use an upper bound for integral Q(t)dt and a lower bound for integral I(t)²dt.

    Both budgets must concern the same eta, p, and time interval, with
    Z(t)=integral eta(t)**p applied BEFORE time integration. The lower
    Fisher-square budget may be zero. This function inserts no time width.
    """
    coefficients = powerfield_coefficients(power)
    nu = _nonnegative(viscosity, "viscosity")
    q = _nonnegative(normalized_h2_mass_upper, "normalized H² mass upper bound")
    j = _nonnegative(normalized_fisher_square_mass_lower,
                     "normalized Fisher-square mass lower bound")
    if j > q:
        raise ValueError("input budgets contradict integral I²<=integral Q")
    uncentered = 16*nu*nu*coefficients["normalized_h2_coefficient"]*q
    variance = uncentered - 16*nu*nu*coefficients["fisher_square_subtraction"]*j
    receipt = _receipt(coefficients, variance,
                       normalized_h2_mass_upper=q,
                       normalized_fisher_square_mass_lower=j,
                       curvature_uncentered_mass_upper=uncentered,
                       scope="conditional_common_interval_powered_field_budgets")
    # Explicit mass keys are the interface to power_source_mass_inputs.
    receipt["curvature_variance_mass_upper"] = receipt.pop("curvature_variance_upper")
    receipt["curvature_debt_mass_upper"] = receipt.pop("curvature_debt_upper")
    return receipt


def powerfield_time_budget_from_fisher_mass(
        power, viscosity, normalized_h2_mass_upper, normalized_fisher_mass_lower,
        interval_width):
    """Use integral I² >= (integral I)²/width with an exact positive width.

    I is nonnegative. Thus a nonnegative lower bound on integral I gives
    a valid lower bound on integral I². Squaring a time integral without
    the width divisor is not valid in general.
    """
    fisher = _nonnegative(normalized_fisher_mass_lower,
                          "normalized Fisher mass lower bound")
    width = rational(interval_width)
    if width <= 0:
        raise ValueError("interval width must be positive")
    receipt = powerfield_time_budget(
        power, viscosity, normalized_h2_mass_upper, fisher*fisher/width)
    return dict(receipt, normalized_fisher_mass_lower=fisher, interval_width=width,
                fisher_square_lower_bound_method="Cauchy_Schwarz_in_time")
