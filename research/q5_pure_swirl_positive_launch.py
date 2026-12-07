"""Exact radial receipts for an actual pure-swirl positive-launch family.

The proof is a whole-space long-cylinder limit, not a periodic DNS result.
This checker verifies its finite radial algebra and the sign of the limit;
it does not select a finite cylinder length or certify a persistence time.
"""
from fractions import Fraction as F
from math import factorial, isqrt
import json

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def multiply(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] = result.get(i + j, F(0)) + a * b
    return {j: value for j, value in result.items() if value}


def radial_integral_over_pi_squared(polynomial, rate):
    """Integral_R4 P(r^2) exp(-rate*r^2), divided by pi^2."""
    rate = rational(rate)
    if rate <= 0:
        raise ValueError("positive radial Gaussian rate required")
    return sum((rational(value) * F(factorial(degree + 1), 1) / rate ** (degree + 2)
                for degree, value in polynomial.items()), F(0))


def radial_receipt(annular_coefficient=81, *, digits=30):
    """Exact long-cylinder launch sign for eta^2=exp(-z^2/L^2)(a+b cos z).

    a=(10+4r^2+lambda*r^10)exp(-r^2), b=(9-4r^2)exp(-r^2).
    The positive launch theorem applies when lambda>621/8. Other nonnegative
    values are retained as independent zero/negative-limit controls.
    """
    coefficient = rational(annular_coefficient)
    if coefficient < 0:
        raise ValueError("nonnegative annular coefficient required")
    if type(digits) is not int or not 2 <= digits <= 60:
        raise ValueError("integer square-root precision must be between 2 and 60")
    a = {0: F(10), 1: F(4), 5: coefficient}
    b = {0: F(9), 1: F(-4)}
    a_square = multiply(a, a)
    b_square = multiply(b, b)
    denominator_poly = dict(a_square)
    for degree, value in b_square.items():
        denominator_poly[degree] = denominator_poly.get(degree, F(0)) + value / 2
    cubic = radial_integral_over_pi_squared(multiply(a, b), 3)
    denominator = radial_integral_over_pi_squared(denominator_poly, 2)
    # The z-cutoff contributes integral(phi^3)/integral(phi^2)=sqrt(2/3).
    scale = 10 ** digits
    root_integer = isqrt(2 * scale * scale // 3)
    root_bounds = (F(root_integer, scale), F(root_integer + 1, scale))
    values = tuple(-cubic * root / denominator for root in root_bounds)
    limit_bounds = min(values), max(values)
    return {
        "schema": "q5.pure_swirl_positive_launch.v1",
        "annular_coefficient": str(coefficient),
        "positive_limit_condition": "annular_coefficient > 621/8",
        "radial_cubic_integral_over_pi_squared": str(cubic),
        "radial_quartic_denominator_over_pi_squared": str(denominator),
        "negative_cubic_over_denominator": str(-cubic / denominator),
        "limiting_initial_mean_derivative": {
            "lower": str(limit_bounds[0]), "upper": str(limit_bounds[1])},
        "positive_limiting_launch_certified": limit_bounds[0] > 0,
        "initial_mean_compression": "0",
        "initial_profile_class": "smooth axisymmetric Schwartz pure-swirl velocity on R3",
        "proof_scope": "positive initial derivative for all sufficiently large finite L when the limit is positive",
        "finite_length_threshold_supplied": False,
        "positive_time_duration_verified": False,
        "whole_space_persistence_certified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps(radial_receipt(), indent=2))
