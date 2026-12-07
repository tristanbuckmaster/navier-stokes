"""Exact arithmetic for an explicit finite-length positive pure-swirl launch.

The analytic multiplier/Hardy proof is in the accompanying note. This small
checker does not sample a huge cylinder or solve Navier--Stokes numerically.
"""
from fractions import Fraction as F
from math import factorial, isqrt
import json


def polynomial_product(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def radial_gaussian_moment(polynomial, power, rate):
    """Integral_0^infinity s^power P(s) exp(-rate*s) ds, exactly."""
    if type(power) is not int or power < 0 or type(rate) is not int or rate <= 0:
        raise ValueError("nonnegative integer power and positive integer rate required")
    return sum((F(c * factorial(i + power), rate ** (i + power + 1))
                for i, c in enumerate(polynomial)), F(0))


def integer_sqrt_upper(value):
    if not isinstance(value, F) or value <= 0:
        raise ValueError("positive rational required")
    return isqrt(value.numerator // value.denominator) + 1


def explicit_launch_receipt(length=10**13):
    if type(length) is not int or length <= 0:
        raise ValueError("positive exact integer cylinder length required")
    a, b = [10, 4, 0, 0, 0, 81], [9, -4]
    a2, b2 = polynomial_product(a, a), polynomial_product(b, b)
    values = {
        "a_squared_radial": radial_gaussian_moment(a2, 1, 2),
        "a_fourth_radial": radial_gaussian_moment(polynomial_product(a2, a2), 1, 4),
        "radius_a_squared_radial": radial_gaussian_moment(a2, 2, 2),
        "radius_b_squared_radial": radial_gaussian_moment(b2, 2, 2),
        "signed_abh_radial": radial_gaussian_moment(polynomial_product(a, b), 1, 3),
        "positive_oscillatory_radial": radial_gaussian_moment(a2, 1, 3) + radial_gaussian_moment(b2, 1, 3),
    }
    roots = [integer_sqrt_upper(values[key]) for key in (
        "a_fourth_radial", "radius_a_squared_radial", "radius_b_squared_radial")]
    error_constant = 8 * roots[0] * (F(roots[1], 2) + roots[2])
    normalized_upper = (values["signed_abh_radial"]
                        + 12 * values["positive_oscillatory_radial"] / length**2
                        + error_constant / length)
    amplitude_square = 20 * values["a_squared_radial"]
    return {
        "schema": "q5.explicit_pure_swirl_launch.v1",
        "length": str(length),
        "swirl_amplitude_square": str(amplitude_square),
        "radial_coefficients_without_pi_squared": {key: str(value) for key, value in values.items()},
        "strict_integer_sqrt_upper_bounds": roots,
        "normalized_multiplier_error_constant_upper": str(error_constant),
        "normalized_numerator_upper": str(normalized_upper),
        "normalized_negative_quarter_margin": str(-F(1, 4) - normalized_upper),
        "finite_length_negative_quarter_bound_verified": normalized_upper < -F(1, 4),
        "scaled_launch_derivative_lower_bound_squared": "25/24" if normalized_upper < -F(1, 4) else None,
        "scaled_launch_derivative_greater_than_one_verified": normalized_upper < -F(1, 4),
        "initial_quartic_compression": "0",
        "evidence_scope": "exact coefficients for the stated analytic multiplier/Hardy proof",
        "trajectory_persistence_duration_verified": False,
        "pde_simulation_performed": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps(explicit_launch_receipt(), indent=2))
