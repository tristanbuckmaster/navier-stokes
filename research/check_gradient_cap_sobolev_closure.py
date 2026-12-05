#!/usr/bin/env python3
"""Regression checks for gradient-cap refinement of Sobolev closure."""
from math import sqrt


def phi(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    z = (3.0 * c + sqrt(9.0 * c * c + 48.0 * q)) / 12.0
    return 2.0 * (q - 1.5 * z * z) * (z - c) ** 2


def ratio(q: float, c: float) -> float:
    return phi(q, c) / (q * q) if q > 0.0 else 0.0


def main() -> None:
    for c in (0.0625, 0.125, 0.25, 0.5, 1.0):
        q0 = 1.5 * c * c
        assert ratio(q0, c) == 0.0
        assert ratio(q0 / 2.0, c) == 0.0
        previous = 0.0
        # Monotonicity of R_c(Q) on a logarithmic Q grid.
        for i in range(1, 5001):
            q = q0 * (1.0 + i / 100.0)
            current = ratio(q, c)
            assert current + 2e-14 >= previous
            assert current < 1.0 / 3.0
            previous = current

        # Every q <= Q_* obeys Phi_c(q) <= R_c(Q_*) q^2.
        for qstar in (2.0 * q0, 4.0 * q0, 10.0 * q0, 100.0 * q0):
            alpha = ratio(qstar, c)
            for j in range(1, 1001):
                q = qstar * j / 1000.0
                assert phi(q, c) <= alpha * q * q + 2e-12 * max(1.0, q * q)

    # c=1/4 gives the exact gradient-cap cutoff Q*=3/32.
    c = 0.25
    qcut = 1.5 * c * c
    assert abs(qcut - 3.0 / 32.0) < 1e-16
    assert phi(qcut, c) == 0.0
    assert 0.0 < ratio(2.0 * qcut, c) < 1.0 / 3.0
    print("PASS: R_c monotonicity, strict coefficient gain, pointwise cap "
          "implication, and c=1/4 cutoff Q*=3/32")


if __name__ == "__main__":
    main()
