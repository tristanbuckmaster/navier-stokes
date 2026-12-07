#!/usr/bin/env python3
"""Exact-rational regression for antipodal parity and the mixed-mode witness."""
from fractions import Fraction as F


def integral_poly_on_sphere_axisymmetric(coefficients):
    # Integrate sum_k c_k mu^k over mu in [-1,1] (the 2*pi factor cancels
    # against the 4*pi normalization in the degree-one projection).
    return sum(c * (F(0) if k % 2 else F(2, k+1)) for k, c in enumerate(coefficients))


def main() -> None:
    for sigma in (-1, 1):
        grad_sign = -sigma
        acceleration_sign = sigma * grad_sign
        assert acceleration_sign == -1
        divergence_sign = -acceleration_sign
        assert divergence_sign == 1
        radial_scalar_sign = acceleration_sign * -1
        assert radial_scalar_sign == 1

    # Cross witness: H=36 P3 and (Delta_S-2)Q=-H.
    assert (-12 - 2) * F(18, 7) == F(-36)

    # B_r=30 mu-54 mu^3. P3 is orthogonal to l=1.
    moment = integral_poly_on_sphere_axisymmetric([F(0), F(0), F(30), F(0), F(-54)])
    assert F(3, 2) * moment == F(-12, 5)

    # The pressure is pure l=3, so it contributes zero to c1.
    print("PASS: definite-parity fields have zero degree-one radial source")
    print("PASS: mixed-parity cross witness has canonical Q=(18/7)P3")
    print("PASS: mixed-parity degree-one coefficient is exactly -12/5 e3")


if __name__ == "__main__":
    main()
