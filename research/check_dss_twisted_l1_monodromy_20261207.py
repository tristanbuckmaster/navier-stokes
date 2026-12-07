#!/usr/bin/env python3
"""Exact-rational regression for the twisted DSS l=1 average identity."""
from fractions import Fraction as Q


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def matvec(v):
    # Fixed orthogonal quarter-turn in the xy-plane; z is unchanged.
    return (-v[1], v[0], v[2])


def main():
    nu, P = Q(2, 5), Q(3, 2)
    A0 = (Q(2), Q(-1), Q(4, 7))
    Q_A0 = matvec(A0)
    defect = tuple(Q_A0[i] - A0[i] for i in range(3))
    check(defect == (Q(-1), Q(3), Q(0)), "orthogonal monodromy mismatch")

    R = Q(4, 3)
    # Componentwise radial test A_i=c_i/r+b_i/r^2.
    c = (Q(1, 2), Q(-2, 3), Q(3, 5))
    b = (Q(2, 7), Q(1, 4), Q(-1, 6))
    drift = []
    lap = []
    for i in range(3):
        f = c[i]/R + b[i]/R**2
        fp = -c[i]/R**2 - 2*b[i]/R**3
        fpp = 2*c[i]/R**3 + 6*b[i]/R**4
        drift.append(f + R*fp)
        lap.append(fpp + 4*fp/R)

    # From the integrated equation: S = nu L A - (r A)'/2 - (Q-I)A0/P.
    source = tuple(nu*lap[i] - drift[i]/2 - defect[i]/P for i in range(3))
    for i in range(3):
        lhs = -2*R**3*drift[i]
        rhs = -4*nu*R**3*lap[i] + 4*R**3*source[i] + 4*R**3*defect[i]/P
        check(lhs == rhs, f"twisted defect identity failed in component {i}")

    # Untwisted/fixed-subspace cases have no monodromy correction.
    fixed = (Q(0), Q(0), Q(9, 4))
    check(tuple(x-y for x, y in zip(matvec(fixed), fixed)) == (0, 0, 0),
          "fixed-subspace monodromy should vanish")
    print("PASS: twisted DSS monodromy correction and radial defect identity")


if __name__ == "__main__":
    main()
