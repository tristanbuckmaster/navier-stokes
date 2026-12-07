#!/usr/bin/env python3
"""Exact-rational check of Landau and first-subleading source cancellation."""
from fractions import Fraction as Q


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def main():
    nu, c = Q(5, 7), Q(-3, 4)
    for R in (Q(1, 3), Q(2, 5), Q(7, 3)):
        f = c/R
        fp = -c/R**2
        fpp = 2*c/R**3
        lap = fpp + 4*fp/R
        drift = f + R*fp
        source = nu*lap - drift/2
        viscous = -4*nu*R**3*lap
        source_term = 4*R**3*source
        check(drift == 0, "Landau tail drift must vanish")
        check(viscous + source_term == 0, "Landau r^-3 source must cancel viscosity")

    R = Q(4)
    a = Q(3, 5)
    for delta in (Q(1), Q(2), Q(3)):
        f = c/R + a/R**(1+delta)
        fp = -c/R**2 - (1+delta)*a/R**(2+delta)
        drift = f + R*fp
        defect_scaled = -R**3*drift
        expected = delta*a*R**(2-delta)
        check(defect_scaled == expected, f"subleading defect mismatch at delta={delta}")
        lap_sub = (1+delta)*(delta-2)*a/R**(3+delta)
        source_sub = nu*lap_sub + (delta/2)*a/R**(1+delta)
        # Equation (1) is checked componentwise: S = nu Lf - (rf)'/2.
        reconstructed = nu*(-2*c/R**3 + lap_sub) - drift/2
        expected_source = -2*nu*c/R**3 + source_sub
        check(reconstructed == expected_source, f"source coefficient mismatch at delta={delta}")

    print("PASS: Landau r^-3 source cancellation and subleading defect threshold")


if __name__ == "__main__":
    main()
