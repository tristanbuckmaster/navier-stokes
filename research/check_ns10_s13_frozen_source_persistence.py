#!/usr/bin/env python3
"""Exact-rational regression for NS-10-S13 abstract persistence algebra."""
from fractions import Fraction as F
from math import factorial


def phi_series(w: F, t: F, order: int = 8) -> F:
    # Phi_w(t) = sum_{j>=0} w^j t^(j+2)/(j+2)!
    return sum((w ** j) * (t ** (j + 2)) / factorial(j + 2)
               for j in range(order + 1))


def main():
    for t in (F(1, 10), F(1, 2), F(1), F(3, 2)):
        assert phi_series(F(0), t) == t * t / 2
    for w in (F(1, 10), F(1, 2), F(2)):
        for t in (F(1, 10), F(1, 3)):
            p2, p3, p6 = (phi_series(w, t, n) for n in (0, 1, 4))
            assert p2 < p3 < p6 and p6 >= t * t / 2
    for w in (F(-1, 10), F(-1, 2), F(-2)):
        for t in (F(1, 10), F(1, 3)):
            p = phi_series(w, t)
            assert 0 < p < t * t / 2
    # Squared identity for (nu*k*eps^(-13/2))^2.
    eps, nu, k = F(1, 4), F(3, 2), F(7, 5)
    lhs = (nu * k) ** 2 * eps ** (-13)
    eps_sqrt = F(1, 2)  # exact sqrt(1/4)
    rhs = (nu * k * eps ** (-6) / eps_sqrt) ** 2
    assert lhs == rhs
    print("NS-10-S13 exact-rational algebra checks passed")


if __name__ == "__main__":
    main()
