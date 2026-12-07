#!/usr/bin/env python3
"""Exact-rational parity checks for the DSS pressure source tensor."""
from fractions import Fraction as F
import unittest


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def surface_derivative_of_cross(axis, omega):
    # A(omega)=axis x omega; partial_k A_j = epsilon_{j l k} axis_l.
    # Tangentially project the derivative index k.
    out = [[F(0) for _ in range(3)] for _ in range(3)]
    eye = [[F(int(i == k)) for k in range(3)] for i in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                # epsilon_{j l k} axis_l
                eps = F(0)
                for l in range(3):
                    if (j, l, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                        eps += axis[l]
                    elif (j, l, k) in ((0, 2, 1), (2, 1, 0), (1, 0, 2)):
                        eps -= axis[l]
                out[i][j] += (eye[i][k] - omega[i] * omega[k]) * eps
    return out


def D_even_constant(value, omega):
    # A_e is constant and phase-independent, so its spherical derivative is 0.
    return [[-omega[i] * value[j] for j in range(3)] for i in range(3)]


def D_odd_cross(axis, omega):
    # A_o=axis x omega, phase-independent.
    surf = surface_derivative_of_cross(axis, omega)
    A = cross(axis, omega)
    return [[surf[i][j] - omega[i] * A[j] for j in range(3)] for i in range(3)]


def mat_trace_product(a, b):
    return sum((a[i][j] * b[j][i] for i in range(3) for j in range(3)), F(0))


def negate(v):
    return tuple(-x for x in v)


class DSSParityPressureTests(unittest.TestCase):
    def setUp(self):
        self.omega = (F(3, 5), F(4, 5), F(0))
        self.axis = (F(1), F(-2), F(3))
        self.constant = (F(2), F(1), F(-1))

    def test_even_sector_D_is_odd(self):
        Dp = D_even_constant(self.constant, self.omega)
        Dm = D_even_constant(self.constant, negate(self.omega))
        self.assertEqual(Dm, [[-x for x in row] for row in Dp])

    def test_odd_sector_D_is_even(self):
        Dp = D_odd_cross(self.axis, self.omega)
        Dm = D_odd_cross(self.axis, negate(self.omega))
        self.assertEqual(Dm, Dp)

    def test_pure_parity_pressure_source_is_even(self):
        for Dfun in (D_even_constant,):
            Dp = Dfun(self.constant, self.omega)
            Dm = Dfun(self.constant, negate(self.omega))
            self.assertEqual(mat_trace_product(Dp, Dp), mat_trace_product(Dm, Dm))
        Do_p = D_odd_cross(self.axis, self.omega)
        Do_m = D_odd_cross(self.axis, negate(self.omega))
        self.assertEqual(mat_trace_product(Do_p, Do_p), mat_trace_product(Do_m, Do_m))

    def test_mixed_cross_source_is_odd(self):
        De_p = D_even_constant(self.constant, self.omega)
        De_m = D_even_constant(self.constant, negate(self.omega))
        Do_p = D_odd_cross(self.axis, self.omega)
        Do_m = D_odd_cross(self.axis, negate(self.omega))
        cp = mat_trace_product(De_p, Do_p) + mat_trace_product(Do_p, De_p)
        cm = mat_trace_product(De_m, Do_m) + mat_trace_product(Do_m, De_m)
        self.assertEqual(cm, -cp)

    def test_degree_one_projection_of_even_source_vanishes_pairwise(self):
        # At antipodal points, omega*F(omega) cancels for even F.
        Dp = D_odd_cross(self.axis, self.omega)
        Dm = D_odd_cross(self.axis, negate(self.omega))
        fp = mat_trace_product(Dp, Dp)
        fm = mat_trace_product(Dm, Dm)
        integrand_pair = tuple(self.omega[i] * fp + (-self.omega[i]) * fm for i in range(3))
        self.assertEqual(integrand_pair, (F(0), F(0), F(0)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
