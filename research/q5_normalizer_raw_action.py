"""Conditional normalizer floors from unnormalized powered-gradient action.

This uses Z'=2(p-1)m Z-[4nu(p-1)/p]||grad eta**(p/2)||². It does not
assume an upper action already divided by the unknown normalizer.
"""

from q5_good_start import MAX_INPUT_BITS, log_interval
from q5_power_curvature import power_coefficients
from signed_picone import rational


def _q(value):
    value = rational(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > MAX_INPUT_BITS:
        raise ValueError("rational input exceeds supported bit length")
    return value


def check_raw_action_normalizer_floor(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, raw_gradient_action_upper,
        compression_only_mass_proposal, log_terms=12):
    """Certify a positive uniform mass floor on one common interval.

    C<=integral_s^t m for every prefix, G>=integral_s^T ||grad psi||²,
    psi=eta**(p/2), and tau<=z0*exp(2(p-1)C) imply
    Z(t)>=tau-4nu(p-1)G/p when this final lower bound is strictly positive.
    G is an UNNORMALIZED action, unlike integral ||grad psi||²/Z.
    """
    p, nu, z0, compression, gradient, tau = map(
        _q, (power, viscosity, initial_mass_lower, compression_prefix_integral_lower,
             raw_gradient_action_upper, compression_only_mass_proposal))
    coefficients = power_coefficients(p)
    times = tuple(_q(value) for value in time_interval)
    if len(times) != 2 or times[1] <= times[0]:
        raise ValueError("time interval must contain two strictly increasing endpoints")
    if nu < 0 or z0 <= 0 or gradient < 0:
        raise ValueError("invalid viscosity, initial mass, or raw gradient action")
    if compression > 0:
        raise ValueError("compression-prefix lower bound must include zero at t=s")
    if not 0 < tau <= z0:
        raise ValueError("compression-only mass proposal must lie in (0,initial_mass_lower]")
    lower, upper = log_interval(z0/tau, log_terms)
    compression_margin = lower+2*(p-1)*compression
    loss_coefficient = 4*nu*(p-1)/p
    mass_loss = loss_coefficient*gradient
    floor = tau-mass_loss
    accepted = compression_margin >= 0 and floor > 0
    return dict(coefficients, viscosity=nu, time_interval=times,
                initial_mass_lower=z0,
                compression_prefix_integral_lower=compression,
                raw_gradient_action_upper=gradient,
                compression_only_mass_proposal=tau,
                logarithm_initial_over_proposal_lower=lower,
                logarithm_initial_over_proposal_upper=upper,
                compression_certificate_margin_lower=compression_margin,
                compression_factor_bound_accepted=compression_margin >= 0,
                raw_gradient_loss_coefficient=loss_coefficient,
                raw_gradient_mass_loss_upper=mass_loss,
                proposed_normalizer_lower=floor,
                conditional_floor_accepted=accepted,
                certified_normalizer_lower=floor if accepted else None,
                normalized_fisher_action_upper=gradient/floor if accepted else None,
                scope="uniform_floor_from_prefix_compression_and_raw_gradient_action",
                same_trajectory_prefix_bounds_verified=False,
                same_trajectory_raw_gradient_budget_verified=False,
                same_trajectory_fisher_budget_verified=False,
                spatial_integrals_verified=False,
                navier_stokes_blowup_proved=False)


def raw_action_powerfield_h2_budget(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, raw_gradient_action_upper,
        compression_only_mass_proposal, laplacian_square_mass_upper, log_terms=12):
    """Transfer raw H² time action H to normalized action H/z_* after acceptance."""
    h2 = _q(laplacian_square_mass_upper)
    if h2 < 0:
        raise ValueError("Laplacian-square time budget must be nonnegative")
    receipt = check_raw_action_normalizer_floor(
        power, viscosity, time_interval, initial_mass_lower,
        compression_prefix_integral_lower, raw_gradient_action_upper,
        compression_only_mass_proposal, log_terms)
    if not receipt["conditional_floor_accepted"]:
        raise ValueError("a certified strictly positive normalizer floor is required")
    return dict(receipt, laplacian_square_mass_upper=h2,
                normalized_h2_mass_upper=h2/receipt["certified_normalizer_lower"],
                same_trajectory_h2_budget_verified=False)
