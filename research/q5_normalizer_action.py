"""Conditional uniform Q5 normalizer floors from compression-prefix/Fisher bounds.

The exact mass ODE is already in the power-density hierarchy. This module
checks a rational lower-floor proposal and transfers an unnormalized
powered-field H² time budget. Every analytic input remains unverified.
"""

from q5_good_start import MAX_INPUT_BITS, log_interval
from q5_power_curvature import power_coefficients
from signed_picone import rational


def _q(value):
    value = rational(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > MAX_INPUT_BITS:
        raise ValueError("rational input exceeds supported bit length")
    return value


def _positive_log_interval(value, terms):
    """Extend the existing exact logarithm enclosure to all positive rationals."""
    if value >= 1:
        return log_interval(value, terms)
    lower, upper = log_interval(1/value, terms)
    return -upper, -lower


def check_prefix_normalizer_floor(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, normalized_fisher_action_upper,
        proposed_normalizer_lower, log_terms=12):
    """Check Z(t)>=z_* on one common interval, conditional on prefix bounds.

    C <= integral_s^t m_p for EVERY t in [s,T], and
    integral_s^T I_p <= F, where I_p=||grad eta**(p/2)||²/Z_p.
    Therefore log(Z(t)/Z(s)) >= 2(p-1)*(C-2*nu*F/p).
    An endpoint-only compression integral is NOT an admissible input for C.
    """
    p, nu, z0, compression, fisher, floor = map(
        _q, (power, viscosity, initial_mass_lower, compression_prefix_integral_lower,
             normalized_fisher_action_upper, proposed_normalizer_lower))
    coefficients = power_coefficients(p)
    times = tuple(_q(value) for value in time_interval)
    if len(times) != 2 or times[1] <= times[0]:
        raise ValueError("time interval must contain two strictly increasing endpoints")
    if nu < 0 or z0 <= 0 or fisher < 0 or floor <= 0:
        raise ValueError("invalid viscosity, mass floor, or nonnegative Fisher action")
    if compression > 0:
        raise ValueError("uniform compression-prefix lower bound must include zero at t=s")
    exponent = 2*(p-1)*(compression-2*nu*fisher/p)
    lower, upper = _positive_log_interval(floor/z0, log_terms)
    margin = exponent-upper
    accepted = margin >= 0
    return dict(coefficients, viscosity=nu, time_interval=times,
                initial_mass_lower=z0,
                compression_prefix_integral_lower=compression,
                normalized_fisher_action_upper=fisher,
                proposed_normalizer_lower=floor,
                logarithm_ratio_lower=lower, logarithm_ratio_upper=upper,
                uniform_log_exponent_lower=exponent,
                certificate_margin_lower=margin,
                conditional_floor_accepted=accepted,
                certified_normalizer_lower=floor if accepted else None,
                scope="uniform_floor_under_common_interval_prefix_hypotheses",
                same_trajectory_prefix_bounds_verified=False,
                spatial_integrals_verified=False,
                navier_stokes_blowup_proved=False)


def normalized_powerfield_h2_budget(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, normalized_fisher_action_upper,
        proposed_normalizer_lower, laplacian_square_mass_upper, log_terms=12):
    """Bound integral ||Delta psi(t)||²/Z_p(t) dt by H/z_* on the same interval.

    H is an upper bound for integral ||Delta psi(t)||² dt, psi=eta**(p/2).
    It is not divided by an integral or average of Z_p. A failed/inconclusive
    floor proposal is rejected rather than forwarded as a normalized budget.
    """
    h2 = _q(laplacian_square_mass_upper)
    if h2 < 0:
        raise ValueError("Laplacian-square time budget must be nonnegative")
    receipt = check_prefix_normalizer_floor(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, normalized_fisher_action_upper,
        proposed_normalizer_lower, log_terms)
    if not receipt["conditional_floor_accepted"]:
        raise ValueError("proposed normalizer floor is not certified by these bounds")
    floor = receipt["certified_normalizer_lower"]
    return dict(receipt, laplacian_square_mass_upper=h2,
                normalized_h2_mass_upper=h2/floor,
                same_trajectory_h2_budget_verified=False)
