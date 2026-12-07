"""Exact conditional Q5 curvature bounds sensitive to the swirl value range.

The inputs are enclosures for one same-trajectory field, not samples.  The
module checks directed arithmetic only; no PDE or input enclosure is certified.
"""

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def _range_coefficients(range_lower, range_upper):
    lower, upper = map(rational, (range_lower, range_upper))
    if not lower <= 0 <= upper or lower == upper:
        raise ValueError("nontrivial decaying swirl requires a range containing zero")
    amplitude = max(-lower, upper)
    width = upper - lower
    # integral |grad eta|^4 <= 9/4 * width^2 * integral |D^2 eta|^2.
    gradient = rational(9) * width ** 2 / 4
    curvature = 64 * amplitude ** 2 + 80 * gradient
    return amplitude, width, gradient, curvature


def _scope():
    return {
        "input_enclosures_validated": False,
        "same_trajectory_validated": False,
        "navier_stokes_solution_constructed": False,
        "blowup_claim": False,
    }


def oscillation_curvature_debt_upper(viscosity, quartic_mass_lower,
                                     range_lower, range_upper,
                                     hessian_l2_square_upper):
    """Bound nu^2 H/28 using full R5 mass and Hessian-square enclosures.

    Requires eta in the spatial class of the note, Z >= quartic_mass_lower,
    range_lower <= eta <= range_upper, and ||D^2 eta||_2^2 <= the last input.
    The old coefficient 28*M^2 is recovered for the symmetric range [-M,M].
    Viscosity zero is accepted solely as an algebraic limiting case.
    """
    nu, mass, hessian = map(rational, (
        viscosity, quartic_mass_lower, hessian_l2_square_upper))
    if nu < 0 or mass <= 0 or hessian < 0:
        raise ValueError("invalid viscosity, positive mass, or Hessian bound")
    amplitude, width, gradient, curvature = _range_coefficients(
        range_lower, range_upper)
    return {
        "amplitude_upper": amplitude,
        "range_width_upper": width,
        "gradient_fourth_coefficient": gradient,
        "curvature_coefficient": curvature,
        "curvature_debt_upper": nu ** 2 * curvature * hessian / (28 * mass),
        "normalization": "full R5 integrals",
        **_scope(),
    }


def oscillation_enstrophy_budget(viscosity, reduced_quartic_mass_lower,
                                 range_lower, range_upper,
                                 initial_enstrophy_upper,
                                 terminal_enstrophy_lower,
                                 stretching_integral_upper):
    """Bound integral nu^2 H/28 from reduced physical enstrophy enclosures.

    z=integral r^3 eta^4 dr dz; o=1/2 integral r |omega|^2 dr dz;
    sigma=integral r omega.S.omega dr dz. The signed stretch input bounds
    integral sigma dt, and o'=sigma-nu*d uses full Cartesian derivatives.
    Mass/range bounds must hold throughout the same time interval.
    """
    nu, mass, start, end, stretch = map(rational, (
        viscosity, reduced_quartic_mass_lower, initial_enstrophy_upper,
        terminal_enstrophy_lower, stretching_integral_upper))
    if nu <= 0 or mass <= 0 or min(start, end) < 0:
        raise ValueError("positive viscosity/mass and nonnegative enstrophy required")
    amplitude, width, gradient, curvature = _range_coefficients(
        range_lower, range_upper)
    dissipation = start - end + stretch
    if dissipation < 0:
        raise ValueError("enclosures contradict nonnegative viscous enstrophy dissipation")
    return {
        "amplitude_upper": amplitude,
        "range_width_upper": width,
        "gradient_fourth_coefficient": gradient,
        "curvature_coefficient": curvature,
        "reduced_viscous_enstrophy_dissipation_upper": dissipation,
        "curvature_debt_integral_upper": nu * curvature * dissipation / (28 * mass),
        "normalization": "axisymmetric reduced integrals; angular constants removed",
        **_scope(),
    }
