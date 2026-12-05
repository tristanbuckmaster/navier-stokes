#!/usr/bin/env python3
"""Regression checks for stable and direct closed forms of Phi_c."""
from math import isclose, sqrt


def phi_optimizer(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    z = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
    return 2.0 * (q - 1.5 * z * z) * (z - c) ** 2


def phi_direct(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    return (d + 3.0 * c) * (d - 9.0 * c) ** 3 / 6912.0


def phi_stable(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    gap = 2.0 * q - 3.0 * c * c
    return 2.0 * (d + 3.0 * c) * gap ** 3 / (d + 9.0 * c) ** 3


def alpha_stable(q: float, c: float) -> float:
    return phi_stable(q, c) / (q * q) if q > 0 else 0.0


def main() -> None:
    for c in (0.0, 0.0625, 0.125, 0.25, 0.5, 1.0, 2.0):
        for q in (1e-5, 0.01, 0.1, 1.0, 10.0, 100.0, 1e5):
            if c > 0 and q <= 1.5 * c * c:
                assert phi_stable(q, c) == phi_direct(q, c) == 0.0
                continue
            p = phi_optimizer(q, c)
            ps = phi_stable(q, c)
            pd = phi_direct(q, c)
            assert isclose(p, ps, rel_tol=5e-13, abs_tol=1e-14)
            assert isclose(ps, pd, rel_tol=5e-13, abs_tol=1e-14)
            if c > 0:
                assert 0.0 < alpha_stable(q, c) < 1.0 / 3.0

    # Probe just above the activation threshold, where D-9c cancellation
    # is worst in the direct formula. The rationalized form remains positive.
    for c in (0.125, 0.25, 0.5, 1.0):
        q0 = 1.5 * c * c
        for rel_gap in (1e-8, 1e-10, 1e-12):
            q = q0 * (1.0 + rel_gap)
            stable = phi_stable(q, c)
            assert stable > 0.0
            assert isclose(stable, phi_optimizer(q, c),
                           rel_tol=2e-5, abs_tol=1e-30)

    # Large-Q asymptotic first-order coefficient.
    c = 0.25
    for q in (1e6, 1e8, 1e10):
        scaled = (1.0 / 3.0 - alpha_stable(q, c)) * sqrt(q)
        target = 2.0 * sqrt(3.0) * c / 3.0
        assert abs(scaled - target) / target < 2e-3

    print("PASS: stable/direct/optimizer equivalence, threshold-adjacent "
          "positivity, strict alpha gain, and large-Q asymptotic")


if __name__ == "__main__":
    main()
