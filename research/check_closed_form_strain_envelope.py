#!/usr/bin/env python3
"""Regression checks for the radical closed form of Phi_c and alpha(c,Q)."""
from math import isclose, sqrt


def phi_optimizer(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    z = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
    return 2.0 * (q - 1.5 * z * z) * (z - c) ** 2


def phi_closed(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    return (d + 3.0 * c) * (d - 9.0 * c) ** 3 / 6912.0


def alpha_closed(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    return (d - 9.0 * c) ** 3 / (3.0 * (d + 3.0 * c) * (d - 3.0 * c) ** 2)


def main() -> None:
    for c in (0.0, 0.0625, 0.125, 0.25, 0.5, 1.0, 2.0):
        for q in (1e-5, 0.01, 0.1, 1.0, 10.0, 100.0, 1e5):
            if c > 0 and q <= 1.5 * c * c:
                assert phi_closed(q, c) == 0.0
                continue
            p = phi_optimizer(q, c)
            pc = phi_closed(q, c)
            assert isclose(p, pc, rel_tol=3e-13, abs_tol=1e-14)
            if q > 0:
                assert isclose(pc / (q * q), alpha_closed(q, c),
                                rel_tol=3e-13, abs_tol=1e-14)
                if c > 0:
                    assert alpha_closed(q, c) < 1.0 / 3.0

    # Check the normalized asymptotic first-order coefficient.
    c = 0.25
    for q in (1e6, 1e8, 1e10):
        scaled = (1.0 / 3.0 - alpha_closed(q, c)) * sqrt(q)
        target = 2.0 * sqrt(3.0) * c / 3.0
        assert abs(scaled - target) / target < 2e-3

    print("PASS: radical/optimizer equivalence, normalized alpha formula, "
          "strict threshold gain, and large-Q asymptotic coefficient")


if __name__ == "__main__":
    main()
