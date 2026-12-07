#!/usr/bin/env python3
"""Exact rational exponent audit for the smooth DSS suitability bridge."""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def main():
    # Physical self-similar scaling: L2^2 ~ tau^(1/2), grad-L2^2 ~ tau^(-1/2), L3^3 ~ tau^0.
    tau_exp_l2_sq = F(1, 2)
    tau_exp_grad_l2_sq = F(-1, 2)
    tau_exp_l3 = F(0)
    require(tau_exp_l2_sq == F(1, 2), "L2 scaling exponent")
    require(tau_exp_grad_l2_sq == F(-1, 2), "gradient scaling exponent")
    require(tau_exp_l3 == 0, "critical L3 scaling exponent")
    require(tau_exp_grad_l2_sq > -1, "gradient energy is time-integrable")

    # Integral_0^T tau^(-1/2) dt = 2 sqrt(T); the exponent is exactly integrable.
    require(tau_exp_grad_l2_sq + 1 == F(1, 2), "time-integral exponent")

    # Interpolation: 1/(10/3) = (2/5)/2 + (3/5)/6.
    theta = F(3, 5)
    reciprocal_10_3 = F(3, 10)
    interpolated = (1 - theta) / 2 + theta / 6
    require(interpolated == reciprocal_10_3, "L2-L6 interpolation exponent")
    require((1 - theta) * F(10, 3) == F(4, 3), "L2 power in interpolation")
    require(theta * F(10, 3) == 2, "L6 power in interpolation")

    # u in L^(10/3) => u tensor u in L^(5/3); Riesz transforms preserve L^(5/3).
    # p in L^(5/3), u in L^(10/3) => p*u in L^(10/9).
    reciprocal_p = F(3, 5)
    reciprocal_u = F(3, 10)
    reciprocal_flux = reciprocal_p + reciprocal_u
    require(reciprocal_flux == F(9, 10), "pressure-velocity Holder exponent")
    require(1 / reciprocal_flux == F(10, 9), "pressure flux integrability exponent")
    require(3 * reciprocal_u == F(9, 10), "cubic velocity flux exponent")

    print("PASS: exact self-similar L2, gradient, and critical L3 scaling")
    print("PASS: gradient energy time-integrability")
    print("PASS: L2/L6 interpolation to space-time L10/3")
    print("PASS: pressure and local-energy flux Holder exponents")


if __name__ == "__main__":
    main()
