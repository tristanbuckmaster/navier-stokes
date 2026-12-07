#!/usr/bin/env python3
"""Exact coefficient checks for log-periodic polar differential identities."""
from fractions import Fraction as Q


def laplace_radial_coefficient(a: Q, lam: Q, ell: int) -> Q:
    # r^a exp(lam log r) Y_ell(omega), Delta_S Y_ell=-ell(ell+1)Y_ell.
    return a * (a + 1) + (2 * a + 1) * lam + lam * lam - ell * (ell + 1)


def main() -> None:
    # Velocity tail has radial degree -1; its Laplacian coefficient is
    # lambda^2-lambda-ell(ell+1).
    for lam in (Q(-3, 2), Q(-1), Q(0), Q(2, 3), Q(1), Q(5, 2)):
        for ell in range(8):
            assert laplace_radial_coefficient(Q(-1), lam, ell) == (
                lam * lam - lam - ell * (ell + 1)
            )

    # Scalar pressure tail has radial degree -2; its radial gradient
    # coefficient is lambda-2. Velocity has coefficient lambda-1.
    for lam in (Q(-3, 2), Q(-1), Q(0), Q(2, 3), Q(1), Q(5, 2)):
        assert Q(-1) + lam == lam - 1
        assert Q(-2) + lam == lam - 2

    print("PASS: exact Laplacian coefficient for degree -1 log modes")
    print("PASS: exact radial gradient coefficients for velocity and pressure")
    print("NOTE: algebraic identity check only; no PDE/profile hypothesis is verified")


if __name__ == "__main__":
    main()
