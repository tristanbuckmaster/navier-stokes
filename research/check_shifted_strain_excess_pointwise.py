#!/usr/bin/env python3
"""Regression checks for the exact shifted strain-excess optimizer.

The proof is the derivative/sign analysis in SHIFTED_STRAIN_EXCESS_POINTWISE.md;
this script is a floating-point regression test, not a proof assistant.
"""
from math import isclose, sqrt


def phi(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    z = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
    return 2.0 * (q - 1.5 * z * z) * (z - c) ** 2


def h(q: float, c: float, z: float) -> float:
    return 2.0 * max(q - 1.5 * z * z, 0.0) * max(z - c, 0.0) ** 2


def matrix_attainment(q: float, c: float) -> tuple[float, float]:
    """Return (|grad W|_F^2, (lambda_max(S)-c)_+^2 |curl W|^2)."""
    z = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
    s = 1.5 * z * z
    k = q - s
    lam = z
    # S is trace-free with eigenvalues (lam,-lam/2,-lam/2).
    S = ((lam, 0.0, 0.0), (0.0, -lam / 2.0, 0.0),
         (0.0, 0.0, -lam / 2.0))
    # K is skew, with curl vector (sqrt(2k),0,0).
    a = sqrt(k / 2.0)
    K = ((0.0, 0.0, 0.0), (0.0, 0.0, -a), (0.0, a, 0.0))
    grad = tuple(tuple(S[i][j] + K[i][j] for j in range(3))
                 for i in range(3))
    grad_norm_sq = sum(grad[i][j] ** 2 for i in range(3) for j in range(3))
    omega_norm_sq = 2.0 * k
    lhs = max(lam - c, 0.0) ** 2 * omega_norm_sq
    return grad_norm_sq, lhs


def main() -> None:
    # Threshold cutoff and continuity at the exact endpoint.
    for c in (0.125, 0.25, 0.5, 1.0, 2.0):
        q0 = 1.5 * c * c
        assert phi(q0, c) == 0.0
        assert phi(q0 * (1.0 - 1e-8), c) == 0.0
        assert phi(q0 * (1.0 + 1e-8), c) >= 0.0

    # The analytic optimizer dominates a dense grid for many q,c pairs.
    for c in (0.0625, 0.125, 0.25, 0.5, 1.0):
        for q in (1.500001 * c * c, 2.0 * c * c, 4.0 * c * c,
                  10.0 * c * c, 100.0 * c * c, 1.0, 10.0, 100.0):
            if q <= 1.5 * c * c:
                continue
            zmax = sqrt(2.0 * q / 3.0)
            zstar = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
            assert c < zstar < zmax
            assert isclose(phi(q, c), h(q, c, zstar), rel_tol=1e-13, abs_tol=1e-14)
            for i in range(2001):
                z = zmax * i / 2000.0
                assert h(q, c, z) <= phi(q, c) + 2e-12 * max(1.0, q * q)

            # Explicit trace-free S and skew K attain the envelope.
            grad_norm_sq, lhs = matrix_attainment(q, c)
            assert isclose(grad_norm_sq, q, rel_tol=2e-14, abs_tol=1e-14)
            assert isclose(lhs, phi(q, c), rel_tol=2e-13, abs_tol=1e-14)

    # c=0 recovers the exact unshifted constant Q^2/3.
    for q in (1e-6, 0.01, 0.5, 1.0, 7.0, 100.0):
        assert isclose(phi(q, 0.0), q * q / 3.0, rel_tol=2e-15, abs_tol=1e-14)

    # Positive threshold gives a strict improvement whenever q is above cutoff.
    for c in (0.125, 0.25, 0.5, 1.0):
        for q in (2.0 * c * c, 4.0 * c * c, 10.0 * c * c, 100.0 * c * c):
            assert 0.0 <= phi(q, c) < q * q / 3.0

    print("PASS: threshold cutoff, analytic optimizer, dense-grid dominance, "
          "explicit matrix sharpness, zero-threshold identity, and strict "
          "positive-threshold improvement")


if __name__ == "__main__":
    main()
