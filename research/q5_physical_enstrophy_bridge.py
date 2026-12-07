"""Conditional Q5 curvature budget from reduced physical enstrophy data.

All spatial inputs use the stated axisymmetric measures, not full R3/R5
integrals: O=1/2 integral r|omega|^2 dr dz, Sigma=integral r omega.S.omega
dr dz, and Z=integral r^3 eta^4 dr dz. Every bound must hold for the same
smooth unforced trajectory and observer. Arithmetic does not certify it.
"""

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def curvature_budget_from_enstrophy(viscosity, quartic_mass_lower,
                                    swirl_amplitude_upper,
                                    initial_enstrophy_upper,
                                    terminal_enstrophy_lower,
                                    stretching_integral_upper):
    """Return exact directed upper bounds with explicitly unvalidated scope.

    On [s,t], supplied data must give nu>0, Z_reduced>=z>0,
    ||eta||_infinity<=M, O(s)<=O_start, O(t)>=O_end>=0, and
    integral Sigma_reduced<=stretch. The stretch bound is signed.

    Then nu*integral D_reduced <= O_start-O_end+stretch, and the
    integral of nu^2 H/28 is at most 28*nu*M^2/z times that quantity.
    D_reduced=integral r|grad omega|^2 dr dz includes Cartesian derivatives.
    """
    nu, mass, amplitude, start, end, stretch = map(rational, (
        viscosity, quartic_mass_lower, swirl_amplitude_upper,
        initial_enstrophy_upper, terminal_enstrophy_lower,
        stretching_integral_upper))
    if nu <= 0 or mass <= 0 or min(amplitude, start, end) < 0:
        raise ValueError("positive viscosity/mass and nonnegative norm bounds required")
    dissipation = start - end + stretch
    if dissipation < 0:
        raise ValueError("enclosures contradict nonnegative viscous enstrophy dissipation")
    return {
        "reduced_viscous_enstrophy_dissipation_upper": dissipation,
        "curvature_debt_integral_upper": 28 * nu * amplitude ** 2 * dissipation / mass,
        "normalization": "axisymmetric reduced integrals; angular constants removed",
        "input_enclosures_validated": False,
        "same_trajectory_validated": False,
        "navier_stokes_solution_constructed": False,
        "blowup_claim": False,
    }
