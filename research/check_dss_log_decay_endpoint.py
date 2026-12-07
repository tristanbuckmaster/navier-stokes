#!/usr/bin/env python3
"""Exact-rational checks for the DSS critical logarithmic endpoint threshold."""
from fractions import Fraction as Q


def alpha(p: Q, dimension: int = 3) -> Q:
    return Q(1) - Q(dimension, 2) / p


def q_critical(p: Q, dimension: int = 3) -> Q:
    a = alpha(p, dimension)
    if a <= 0:
        raise ValueError("requires p>d/2")
    return 1 / a


def power_tail_integrable(beta: Q, q: Q) -> bool:
    """For A(s) comparable to (1+s)^(-beta), integrability of A^q."""
    return beta * q > 1


def logarithmic_boundary_integrable(gamma: Q, q: Q) -> bool:
    """At beta*q=1, test integral ds/(s log(s)^(gamma*q))."""
    return gamma * q > 1


def main() -> None:
    # Critical exponents on the 3D gradient mixed-norm line.
    assert q_critical(Q(2)) == Q(4)
    assert q_critical(Q(3)) == Q(2)
    assert q_critical(Q(6)) == Q(4, 3)

    q = Q(4)  # p=2: alpha=1/4.
    # A(s)->0 is insufficient: beta=1/q is exactly the divergent boundary.
    assert Q(1, 4) * q == 1
    assert not power_tail_integrable(Q(1, 4), q)
    # Any strictly faster power is integrable.
    assert power_tail_integrable(Q(1, 4) + Q(1, 100), q)
    # At beta*q=1, log power gamma*q decides the endpoint.
    assert not logarithmic_boundary_integrable(Q(1, 4), q)  # gamma*q=1
    assert logarithmic_boundary_integrable(Q(1, 4) + Q(1, 100), q)
    # Away from the boundary, logarithmic corrections cannot change the test.
    assert power_tail_integrable(Q(1, 4) + Q(1, 100), q)
    assert not power_tail_integrable(Q(1, 4) - Q(1, 100), q)

    # Recurrent-cell lower bound: if ||a_n-a_*|| -> 0 and ||a_*||=m>0,
    # reverse triangle gives ||a_n|| >= m/2 eventually. The infinite sum
    # of cell contributions is therefore bounded below by a positive constant.
    m = Q(3, 7)
    err = Q(1, 7)
    assert m - err == Q(2, 7) >= m / 2
    print("PASS: exact critical exponents, power/log endpoint threshold, and recurrent-cell bound")


if __name__ == "__main__":
    main()
