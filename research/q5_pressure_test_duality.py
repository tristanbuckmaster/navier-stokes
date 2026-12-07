"""Conditional Q5 pressure bounds from energy and the actual swirl test shape.

No supplied enclosure is validated here.  Pressure is the canonical Riesz
pressure (up to a spatial constant), and the test shape belongs to the same
axisymmetric trajectory as the energy, mass, and swirl amplitude.
"""

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def pressure_test_tensor_upper(field_amplitude_upper, field_lipschitz_upper,
                               reduced_field_l1_upper, split_radius):
    """Bound ||(R_i R_j F)_ij||_{Linf(op)} using a full-space kernel split.

    F=(2+r*d_r)(eta^4), and reduced_field_l1_upper bounds
    integral_0^infinity integral_R r*abs(F) dz dr = ||F||_L1(R3)/(2*pi).
    The exact local distributional term contributes ||F||_infinity/3.
    Lipschitz is for the Cartesian physical R3 field, not its lifted R5 norm.
    """
    amplitude, lipschitz, mass, radius = map(rational, (
        field_amplitude_upper, field_lipschitz_upper,
        reduced_field_l1_upper, split_radius))
    if min(amplitude, lipschitz, mass) < 0 or radius <= 0:
        raise ValueError("nonnegative shape norms and a positive split radius required")
    return amplitude / 3 + 2 * lipschitz * radius + mass / radius ** 3


def source_lower_from_pressure_test(reduced_energy_upper,
                                    reduced_quartic_mass_lower,
                                    swirl_amplitude_upper,
                                    field_amplitude_upper,
                                    field_lipschitz_upper,
                                    reduced_field_l1_upper, split_radius):
    """Bound <Pi-eta^2>_4 without an independently postulated pressure norm.

    e=E/(2*pi)=1/2 integral r |u|^2 dr dz, z=Z/(2*pi^2)=integral r^3 eta^4 dr dz.
    The supplied energy upper may be initial e(0), by the unforced energy law.
    Shape norms and the mass lower/amplitude upper must hold at the target time.
    Positive z is essential. This computes a negative sufficient source floor,
    not a positive-pressure certificate or a closed dynamical estimate.
    """
    energy, mass, amplitude = map(rational, (
        reduced_energy_upper, reduced_quartic_mass_lower, swirl_amplitude_upper))
    if energy < 0 or mass <= 0 or amplitude < 0:
        raise ValueError("nonnegative energy/amplitude and positive quartic mass required")
    tensor = pressure_test_tensor_upper(
        field_amplitude_upper, field_lipschitz_upper,
        reduced_field_l1_upper, split_radius)
    pressure = 2 * energy * tensor / mass
    swirl = amplitude ** 2
    return {
        "pressure_test_tensor_operator_norm_upper": tensor,
        "pressure_average_absolute_upper": pressure,
        "swirl_square_average_upper": swirl,
        "pressure_swirl_source_lower": -pressure - swirl,
        "normalization": "e=E/(2*pi), z=Z/(2*pi^2), F_L1_reduced=||F||_1/(2*pi)",
        "input_enclosures_validated": False,
        "same_trajectory_validated": False,
        "pressure_gauge_validated": False,
        "navier_stokes_solution_constructed": False,
        "blowup_claim": False,
    }
