#!/usr/bin/env python3
"""Exact rational matrix checks for O(3) Floquet defect decomposition."""
from fractions import Fraction as Q

def matvec(A, x):
    return tuple(sum(A[i][j] * x[j] for j in range(3)) for i in range(3))

def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def norm2(x):
    return dot(x, x)

def transpose(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))

def mm(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))

def orthogonal(A):
    I = tuple(tuple(Q(int(i == j)) for j in range(3)) for i in range(3))
    return mm(transpose(A), A) == I

def defect(A, f):
    return sub(matvec(A, f), f)

def main():
    I = Q(1); Z = Q(0); N = Q(-1)
    reflection = ((I,Z,Z),(Z,I,Z),(Z,Z,N))
    inversion = ((N,Z,Z),(Z,N,Z),(Z,Z,N))
    # Rational planar rotation with cos=3/5, sin=4/5, fixing e_3.
    rotation = ((Q(3,5),Q(-4,5),Z),(Q(4,5),Q(3,5),Z),(Z,Z,I))
    for A in (reflection, inversion, rotation):
        assert orthogonal(A)

    f = (Q(2), Q(-3), Q(5))
    # Reflection fixes the xy plane; only the z component moves, by factor 2.
    d = defect(reflection, f)
    assert d == (Z, Z, Q(-10))
    assert norm2(d) == 4 * Q(25)

    # Inversion moves every component, with |(R-I)f|^2 = 4|f|^2.
    d = defect(inversion, f)
    assert norm2(d) == 4 * norm2(f)

    # For a planar rotation, |(R-I)f_perp|^2 = 2(1-cos(theta))|f_perp|^2.
    d = defect(rotation, f)
    assert norm2(d) == Q(4,5) * (f[0]**2 + f[1]**2)

    # General fixed/moving splitting: fixed component contributes zero.
    f_fixed = (Q(7), Q(11), Z)
    assert defect(reflection, f_fixed) == (Z, Z, Z)
    print("PASS: O(3) orthogonality, fixed/moving splitting, reflection and rotation gaps")

if __name__ == "__main__":
    main()
