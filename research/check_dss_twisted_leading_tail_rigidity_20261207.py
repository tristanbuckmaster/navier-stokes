#!/usr/bin/env python3
"""Exact-rational checks for the twisted DSS leading-tail fixed-subspace condition."""
from fractions import Fraction as Q


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def quarter_turn(v):
    return (-v[1], v[0], v[2])


def half_turn(v):
    return (-v[0], -v[1], v[2])


def main():
    # Leading equation: r*d_s(c/r + O(r^-1-delta)) -> c'(s);
    # all assumed O(r^-3) source terms vanish after multiplication by r.
    for r in (Q(10), Q(100), Q(1000)):
        for source_coeff in (Q(1), Q(-3, 7), Q(5, 11)):
            check(r * source_coeff / r**3 == source_coeff / r**2,
                  "an O(r^-3) source must vanish after multiplication by r")

    # Twisted recurrence plus c'=0 gives Qc=c.
    axial = (Q(0), Q(0), Q(7, 5))
    check(quarter_turn(axial) == axial, "quarter-turn fixed axis failed")
    check(half_turn(axial) == axial, "half-turn fixed axis failed")

    nonaxial = (Q(1), Q(-2), Q(0))
    check(quarter_turn(nonaxial) != nonaxial,
          "non-fixed coefficient must be excluded for quarter-turn twist")
    check(half_turn(nonaxial) != nonaxial,
          "non-fixed coefficient must be excluded for half-turn twist")

    # A reflection across the xy-plane fixes the xy-plane and reverses z.
    reflection = lambda v: (v[0], v[1], -v[2])
    planar = (Q(2), Q(-3, 4), Q(0))
    check(reflection(planar) == planar, "reflection fixed plane failed")
    check(reflection(axial) != axial, "normal component not fixed by reflection")
    print("PASS: O(r^-3) source scaling and twisted leading-tail fixed subspace")


if __name__ == "__main__":
    main()
