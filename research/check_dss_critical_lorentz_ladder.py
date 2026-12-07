#!/usr/bin/env python3
"""Exact-rational checks for the DSS critical-gradient Lorentz ladder."""
from fractions import Fraction as Q


def critical_q(p: Q) -> Q:
    alpha = Q(1) - Q(3, 2) / p
    if alpha <= 0:
        raise ValueError("requires p>3/2")
    return 1 / alpha


def finite_lorentz_power(beta: Q, r: Q) -> bool:
    """A(s)~s^-beta: integral A^r ds converges iff beta*r>1."""
    if r <= 0:
        raise ValueError("requires finite secondary index r>0")
    return beta * r > 1


def finite_lorentz_log_boundary(gamma: Q, r: Q) -> bool:
    """At beta*r=1, integral ds/(s log(s)^(gamma*r)) converges iff gamma*r>1."""
    if r <= 0:
        raise ValueError("requires finite secondary index r>0")
    return gamma * r > 1


def weak_lorentz_bounded_model(beta: Q, gamma: Q) -> bool:
    """Boundedness of (1+s)^-beta log(e+s)^-gamma at infinity."""
    return beta > 0 or (beta == 0 and gamma >= 0)


def main() -> None:
    # First Lorentz index q is fixed by the NS-critical gradient scaling.
    for p, expected in ((Q(2), Q(4)), (Q(3), Q(2)), (Q(6), Q(4, 3))):
        q = critical_q(p)
        assert q == expected
        assert Q(2, 1) / q + Q(3, 1) / p == 2

    # Secondary-index threshold is independent of q: test multiple r.
    for r in (Q(1), Q(2), Q(4), Q(8, 3)):
        beta = 1 / r
        assert not finite_lorentz_power(beta, r)  # harmonic boundary
        assert finite_lorentz_power(beta + Q(1, 100), r)
        assert not finite_lorentz_log_boundary(1 / r, r)  # gamma*r=1
        assert finite_lorentz_log_boundary(1 / r + Q(1, 100), r)

    # Strong L^{q,q} recovers the prior q-critical endpoint threshold.
    for p in (Q(2), Q(3), Q(6)):
        q = critical_q(p)
        assert finite_lorentz_power(1 / q + Q(1, 100), q)
        assert not finite_lorentz_power(1 / q, q)

    assert weak_lorentz_bounded_model(Q(1, 4), Q(-3))
    assert weak_lorentz_bounded_model(Q(0), Q(0))
    assert weak_lorentz_bounded_model(Q(0), Q(2))
    assert not weak_lorentz_bounded_model(Q(0), Q(-1))
    assert not weak_lorentz_bounded_model(Q(-1, 10), Q(10))

    print("PASS: critical scaling, Lorentz secondary-index ladder, log boundary, weak endpoint")


if __name__ == "__main__":
    main()
