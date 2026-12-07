#!/usr/bin/env python3
"""Exact-rational regression for the odd-vector / even l=1 poloidal parity lemma.

This checks the algebraic parity identities on rational unit vectors and a
rational orthogonal rotation. The proof is the identity in the accompanying
research note; finite samples are not a substitute for that proof.
"""
from fractions import Fraction as F


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x for x in a)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def neg(a):
    return scale(F(-1), a)


def matvec(Q, x):
    return tuple(dot(row, x) for row in Q)


def test_degree_one_poloidal_basis_is_even():
    samples = [
        ((F(3, 5), F(0), F(4, 5)), (F(1), F(2), F(3))),
        ((F(0), F(3, 5), F(4, 5)), (F(2), F(-1), F(4))),
        ((F(1), F(0), F(0)), (F(0), F(1), F(2))),
    ]
    for omega, a in samples:
        y = dot(a, omega)
        radial = scale(y, omega)
        tangent = sub(a, radial)
        omega_minus = neg(omega)
        y_minus = dot(a, omega_minus)
        radial_minus = scale(y_minus, omega_minus)
        tangent_minus = sub(a, radial_minus)
        assert radial_minus == radial
        assert tangent_minus == tangent


def test_inversion_commutes_with_orthogonal_rotation():
    c, s = F(3, 5), F(4, 5)
    Q = ((c, -s, F(0)), (s, c, F(0)), (F(0), F(0), F(1)))
    for basis in ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))):
        rotated = matvec(Q, basis)
        assert dot(rotated, rotated) == dot(basis, basis)
    assert dot(matvec(Q, (F(1), F(0), F(0))), matvec(Q, (F(0), F(1), F(0)))) == 0
    for x in ((F(1), F(2), F(3)), (F(3, 5), F(0), F(4, 5))):
        assert matvec(Q, neg(x)) == neg(matvec(Q, x))


def main():
    test_degree_one_poloidal_basis_is_even()
    test_inversion_commutes_with_orthogonal_rotation()
    print("PASS: exact-rational degree-one poloidal parity identities")
    print("PASS: inversion commutes with the tested orthogonal rotation")
    print("SCOPE: algebraic regression only; no candidate-profile claim")


if __name__ == "__main__":
    main()
