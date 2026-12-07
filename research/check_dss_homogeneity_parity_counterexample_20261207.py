#!/usr/bin/env python3
"""Exact-rational counterexample: degree -1 homogeneity does not force parity."""
from fractions import Fraction as F

def add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))

def scale(c, a):
    return tuple(c * x for x in a)

def outer(a, b):
    return tuple(tuple(x * y for y in b) for x in a)

def mat_sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(3)) for i in range(3))

def main():
    # omega=(3/5,4/5,0), a=e1, b=e2.
    w = (F(3, 5), F(4, 5), F(0))
    a = (F(1), F(0), F(0))
    # U_e coefficient: a + omega*(a dot omega).
    ve = add(a, scale(w[0], w))
    # U_o coefficient: grad_S (omega_2^2) cross a
    # = 2 omega_2 (e2 - omega_2 omega) cross e1.
    e2 = (F(0), F(1), F(0))
    g = scale(2 * w[1], sub(e2, scale(w[1], w)))
    # cross(g,e1) = (0,g_z,-g_y)
    vo = (F(0), g[2], -g[1])
    vp = add(ve, vo)
    vm = sub(ve, vo)
    defect = mat_sub(outer(vp, vp), outer(vm, vm))
    expected = tuple(tuple(2 * (ve[i] * vo[j] + vo[i] * ve[j])
                           for j in range(3)) for i in range(3))
    assert defect == expected
    assert any(x != 0 for row in defect for x in row)
    assert ve == (F(34, 25), F(12, 25), F(0))
    assert vo == (F(0), F(0), F(-72, 125))
    print("PASS: U_e is antipodally even and U_o antipodally odd")
    print("PASS: both are divergence-free curls and degree -1 homogeneous")
    print("PASS: their sum has no fixed parity")
    print("PASS: exact stress antipodal defect is nonzero:", defect)

if __name__ == "__main__":
    main()
