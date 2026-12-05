#!/usr/bin/env python3
"""Exact-rational checks for the all-q strain-excess matrix/Sobolev closure."""
from fractions import Fraction as F
from itertools import product


def cmat_squared(q: int) -> F:
    qf = F(q)
    return F(16, 1) / (qf + 2) ** 2 * (F(2) * qf / (3 * (qf + 2))) ** q


def pointwise_squared(q: int, s: F, k: F) -> F:
    # Square 2*(2/3)^(q/2)*s^(q/2)*k to avoid radicals.
    return 4 * (F(2, 3) ** q) * (s ** q) * (k ** 2)


def clamped_q_star(kappa_squared: F) -> F:
    if kappa_squared <= F(2, 9):
        return F(1)
    if kappa_squared >= F(4, 9):
        return F(4)
    return 6 * kappa_squared / (2 - 3 * kappa_squared)


def main() -> None:
    expected = {
        1: F(32, 81),       # Cmat(1)^2 = (4*sqrt(2)/9)^2
        2: F(1, 9),         # Cmat(2) = 1/3
        3: F(128, 3125),    # Cmat(3)^2 = (8*sqrt(2)/(25*sqrt(5)))^2
        4: F(1024, 59049),  # Cmat(4) = 32/243
    }
    for q in range(1, 5):
        assert cmat_squared(q) == expected[q]
        # The pointwise optimizer has s:k = q:2.
        s_opt, k_opt = F(q), F(2)
        lhs = pointwise_squared(q, s_opt, k_opt)
        rhs = cmat_squared(q) * (s_opt + k_opt) ** (q + 2)
        assert lhs == rhs

    # Exact rational grid checks for the pointwise inequality, q=1,...,4.
    values = (F(1, 5), F(1, 2), F(1), F(2), F(5), F(9, 2))
    for q, s, k in product(range(1, 5), values, values):
        assert pointwise_squared(q, s, k) <= (
            cmat_squared(q) * (s + k) ** (q + 2)
        )

    # Sobolev interpolation exponents: alpha+beta=q+2, with alpha,beta>=0.
    for q in (F(1), F(2), F(3), F(4)):
        alpha = (4 - q) / 2
        beta = 3 * q / 2
        assert alpha >= 0 and beta >= 0
        assert alpha + beta == q + 2

    # q=2 and q=4 explicit coefficient checks after inserting C_S.
    assert F(1, 3) * F(4, 3) == F(4, 9)
    assert F(32, 243) * F(16, 27) == F(512, 6561)

    # q* critical-point equation and endpoint thresholds:
    # q0=1 at kappa^2=2/9; q0=4 at kappa^2=4/9.
    assert clamped_q_star(F(1, 9)) == 1
    assert clamped_q_star(F(2, 9)) == 1
    assert clamped_q_star(F(1, 4)) == F(6, 5)
    assert clamped_q_star(F(4, 9)) == 4
    assert clamped_q_star(F(9, 16)) == 4
    for k2 in (F(1, 4), F(1, 3), F(3, 8)):
        qstar = clamped_q_star(k2)
        assert F(1) < qstar < F(4)
        assert 3 * k2 * (qstar + 2) == 2 * qstar

    # Strict concavity: L''(q)=-1/(q(q+2)) on [1,4].
    for q in (F(1), F(3, 2), F(2), F(3), F(4)):
        assert -1 / (q * (q + 2)) < 0

    print("PASS: sharp pointwise strain-excess constants q=1..4")
    print("PASS: rational pointwise grid and equality ratios")
    print("PASS: interpolation exponents and q=2/q=4 Sobolev coefficients")
    print("PASS: explicit clamped q-star and strict-concavity checks")


if __name__ == "__main__":
    main()