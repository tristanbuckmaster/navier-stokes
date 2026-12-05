#!/usr/bin/env python3
"""Exact-rational checks for the DSS tracking-to-blow-up scaling corollary.

The profile constants and trace-free cubic sharpness are checked by
check_uniform_enstrophy_barrier_constant.py in the parent research branch.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_gradient_scaling() -> None:
    # u(t,x)=tau^(-1/2) U(s,x/sqrt(tau)).
    # One spatial derivative contributes tau^(-1); dx contributes tau^(3/2).
    squared_l2_exponent = F(-2, 1) + F(3, 2)
    l2_exponent = squared_l2_exponent / 2
    require(squared_l2_exponent == F(-1, 2), "wrong squared-gradient exponent")
    require(l2_exponent == F(-1, 4), "wrong gradient L2 exponent")


def check_explicit_lower_coefficient() -> None:
    # X_c = 3 sqrt(6) pi nu^(3/4); the tracking argument uses X_c/2.
    # (X_c/2)^4 / (pi^4 nu^3) = (3^4 * 6^2) / 2^4 = 729/4.
    half_threshold_fourth = F(3**4 * 6**2, 2**4)
    require(half_threshold_fourth == F(729, 4), "wrong explicit lower coefficient")


def check_error_absorption_condition() -> None:
    # If ||grad E||_2 <= C tau^kappa, then C tau^kappa <= X_c/2
    # implies ||grad U||_2 >= X_c/2 by the reverse triangle inequality.
    # The admissible threshold is tau <= (X_c/(2C))^(1/kappa).
    for c in (F(1, 8), F(1, 2), F(2), F(8)):
        for x in (F(2), F(4), F(16)):
            tau_kappa = x / (2 * c)
            require(c * tau_kappa == x / 2, "error absorption algebra failed")


def main() -> None:
    check_gradient_scaling()
    check_explicit_lower_coefficient()
    check_error_absorption_condition()
    print("DSS tracking scaling: all exact-rational checks passed")


if __name__ == "__main__":
    main()
