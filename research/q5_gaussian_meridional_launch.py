"""Exact launch-time Q5 intervals for a specified Gaussian strain/swirl datum.

The analytic formulas evaluate the canonical Navier--Stokes time derivative
at t=0. They do not prescribe subsequent Gaussian evolution or a persistence
time. The accompanying note proves only qualitative local persistence.
"""

from fractions import Fraction as F
from math import isqrt
import json

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def _sqrt_bracket(integer, digits):
    scale = 10 ** digits
    lower_integer = isqrt(integer * scale * scale)
    lower = F(lower_integer, scale)
    upper = lower if lower_integer * lower_integer == integer * scale * scale else F(lower_integer + 1, scale)
    return lower, upper


def _multiple(coefficient, interval):
    values = tuple(coefficient * value for value in interval)
    return min(values), max(values)


def _sum(*intervals):
    return (sum((pair[0] for pair in intervals), F(0)),
            sum((pair[1] for pair in intervals), F(0)))


def _pair(interval):
    return {"lower": str(interval[0]), "upper": str(interval[1])}


def gaussian_launch_receipt(viscosity, gaussian_width, swirl_amplitude,
                            meridional_strain, *, digits=12):
    """Enclose m(0), m'(0), and the full signed Riccati excess exactly.

    eta=b exp(-beta*(r^2+z^2)); psi=(c/2)r^2 z exp(-beta*(r^2+z^2));
    ur=-psi_z/r; uz=psi_r/r; utheta=r*eta. Require beta,nu,b>0.
    c may have either sign. b=0 is excluded because the observer mass is zero.
    """
    nu, beta, b, c = map(rational, (
        viscosity, gaussian_width, swirl_amplitude, meridional_strain))
    if min(nu, beta, b) <= 0:
        raise ValueError("positive viscosity, Gaussian width, and swirl amplitude required")
    if type(digits) is not int or not 2 <= digits <= 50:
        raise ValueError("integer square-root precision must be between 2 and 50 digits")
    sqrt5, sqrt6 = _sqrt_bracket(5, digits), _sqrt_bracket(6, digits)
    alpha = _multiple(F(64, 625), sqrt5)
    kappa = _multiple(F(4, 27), sqrt6)
    mean = _multiple(c, alpha)
    mean_square = F(4096, 78125) * c ** 2
    a_square = _multiple(F(3, 16) * c ** 2, kappa)
    variance = _sum(a_square, (-mean_square, -mean_square))
    pressure = _multiple(-F(65, 252) * c ** 2 + F(4, 5) * b ** 2, kappa)
    swirl = _multiple(b ** 2, kappa)
    source = _multiple(-F(65, 252) * c ** 2 - b ** 2 / 5, kappa)
    viscous = _multiple(-14 * nu * beta, mean)
    growth = _sum(
        _multiple(F(1063, 1008) * c ** 2 - b ** 2 / 5, kappa),
        (-6 * mean_square, -6 * mean_square), viscous)
    excess = _sum(growth, (-mean_square, -mean_square))
    log_mass_derivative = _sum(_multiple(F(6), mean), (-30 * nu * beta, -30 * nu * beta))
    return {
        "parameters": {"nu": str(nu), "beta": str(beta), "b": str(b), "c": str(c)},
        "initial_field": {
            "eta": "b*exp(-beta*(r^2+z^2))",
            "streamfunction": "(c/2)*r^2*z*exp(-beta*(r^2+z^2))",
            "velocity_convention": "ur=-psi_z/r, uz=psi_r/r, utheta=r*eta",
        },
        "sqrt5_bracket": _pair(sqrt5),
        "sqrt6_bracket": _pair(sqrt6),
        "mean_compression": _pair(mean),
        "mean_square": str(mean_square),
        "strain_second_moment": _pair(a_square),
        "strain_variance": _pair(variance),
        "canonical_pressure_average": _pair(pressure),
        "swirl_square_average": _pair(swirl),
        "pressure_swirl_source": _pair(source),
        "full_viscous_term": _pair(viscous),
        "mean_compression_derivative": _pair(growth),
        "riccati_excess_derivative_minus_mean_square": _pair(excess),
        "quartic_log_mass_derivative": _pair(log_mass_derivative),
        "fisher_ratio": str(F(5, 2) * beta),
        "kinetic_energy_over_pi_over_2beta_to_3halves": str((F(7, 64) * c ** 2 + b ** 2 / 4) / beta),
        "positive_mean_from_formula": mean[0] > 0,
        "positive_growth_from_formula": growth[0] > 0,
        "positive_riccati_excess_from_formula": excess[0] > 0,
        "evidence_scope": "exact analytic launch formula with directed radical arithmetic",
        "local_persistence": "qualitative from high-Sobolev continuity; no duration supplied",
        "quantitative_persistence_time_verified": False,
        "global_gaussian_ansatz_asserted": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps(gaussian_launch_receipt(1, 1, 128, 512), indent=2))
