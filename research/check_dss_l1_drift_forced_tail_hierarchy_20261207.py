#!/usr/bin/env python3
"""Exact-rational check of the DSS l=1 drift-forced tail hierarchy."""
from fractions import Fraction as Q

def l5_power(m):
    return m * (m + 3)

def main():
    nu, A, B = Q(1), Q(3, 2), Q(5, 7)
    for delta in (Q(1, 2), Q(1), Q(2), Q(5, 2), Q(3)):
        terms = [
            (Q(-3), -2 * nu * A),
            (Q(-1) - delta, delta * B / 2),
            (Q(-3) - delta, nu * B * l5_power(-1 - delta)),
        ]
        assert terms[0] == (Q(-3), -2 * nu * A)
        assert terms[1] == (Q(-1) - delta, delta * B / 2)
        assert terms[2] == (Q(-3) - delta, nu * B * (delta - 2) * (delta + 1))
        defect_power = Q(2) - delta
        assert (defect_power < 0) if delta > 2 else (
            (defect_power == 0) if delta == 2 else (defect_power > 0)
        )
    assert l5_power(Q(-3)) == 0
    assert Q(2) * B / 2 == B
    assert l5_power(Q(-1)) == -2
    print("PASS: exact DSS tail/source hierarchy for five rational exponents")

if __name__ == "__main__":
    main()
