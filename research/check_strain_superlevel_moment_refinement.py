#!/usr/bin/env python3
"""Regression checks for the refined first/second-moment tail bound."""
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 60


def refined_bound(kappa: F, c: F, q: F) -> Decimal:
    if not (F(0) <= c < kappa and q >= kappa * kappa):
        raise ValueError("require 0 <= c < kappa and Q >= kappa^2")
    delta = kappa - c
    if c == 0:
        return Decimal(delta.numerator) ** 2 / (
            Decimal(delta.denominator) ** 2
            * Decimal(q.numerator) / Decimal(q.denominator)
        )
    kd = Decimal(kappa.numerator) / Decimal(kappa.denominator)
    cd = Decimal(c.numerator) / Decimal(c.denominator)
    qd = Decimal(q.numerator) / Decimal(q.denominator)
    dd = kd - cd
    disc = qd * qd - Decimal(4) * qd * cd * dd
    assert disc >= 0
    return (Decimal(2) * dd * dd) / (
        qd - Decimal(2) * cd * dd + disc.sqrt()
    )


def old_bound(kappa: F, c: F, q: F) -> F:
    return (kappa - c) ** 2 / q


def main() -> None:
    k, c, q = F(3, 4), F(1, 4), F(1)
    p = refined_bound(k, c, q)
    assert p > Decimal(old_bound(k, c, q).numerator) / Decimal(
        old_bound(k, c, q).denominator
    )
    # The radical is the smaller root of:
    # c^2 p^2 + (2 c delta - Q) p + delta^2 = 0.
    cd = Decimal(c.numerator) / Decimal(c.denominator)
    dd = Decimal((k-c).numerator) / Decimal((k-c).denominator)
    qd = Decimal(q.numerator) / Decimal(q.denominator)
    residual = cd*cd*p*p + (2*cd*dd-qd)*p + dd*dd
    assert abs(residual) < Decimal("1e-55")

    # c=0 recovers the original Cauchy-Schwarz bound exactly.
    assert refined_bound(F(3, 4), F(0), F(2)) == Decimal(9) / Decimal(32)

    # Jensen-compatible endpoint Q=kappa^2 is admissible.
    endpoint = refined_bound(F(1), F(1, 2), F(1))
    assert endpoint == Decimal(1)

    # Invalid moment and threshold hypotheses must be rejected.
    for args in ((F(1), F(0), F(3, 4)),
                 (F(1), F(1), F(1))):
        try:
            refined_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid hypotheses accepted")

    print("PASS: refined first/second-moment tail bound")
    print(f"refined bound: {p}")
    print(f"old Cauchy-Schwarz bound: {F(1, 4)}")
    print("PASS: quadratic identity, c=0 limit, Jensen endpoint, validation")


if __name__ == "__main__":
    main()
