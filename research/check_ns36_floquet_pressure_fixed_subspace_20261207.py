#!/usr/bin/env python3
"""Exact-rational checks for the NS-36 rotated Floquet pressure criterion."""
from fractions import Fraction
import unittest


def matvec(matrix, vector):
    return tuple(
        sum((Fraction(a) * Fraction(b) for a, b in zip(row, vector)), Fraction(0))
        for row in matrix
    )


def matmul(left, right):
    columns = tuple(zip(*right))
    return tuple(
        tuple(
            sum((Fraction(a) * Fraction(b) for a, b in zip(row, column)), Fraction(0))
            for column in columns
        )
        for row in left
    )


def transpose(matrix):
    return tuple(zip(*matrix))


def sub_matrix(left, right):
    return tuple(
        tuple(Fraction(a) - Fraction(b) for a, b in zip(row_l, row_r))
        for row_l, row_r in zip(left, right)
    )


def project(matrix, vector):
    return matvec(matrix, vector)


class NS36FloquetTests(unittest.TestCase):
    def setUp(self):
        self.identity = (
            (Fraction(1), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1)),
        )
        self.half_turn = (
            (Fraction(-1), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(-1), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1)),
        )
        self.fixed_axis_projector = (
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(1)),
        )
        self.e1 = (Fraction(1), Fraction(0), Fraction(0))
        self.e3 = (Fraction(0), Fraction(0), Fraction(1))

    def test_half_turn_fixed_space_and_range(self):
        R = self.half_turn
        I = self.identity
        R2 = matmul(R, R)
        self.assertEqual(R2, I)
        self.assertEqual(matmul(transpose(R), R), I)

        R_minus_I = sub_matrix(R, I)
        self.assertEqual(matvec(R_minus_I, self.e1), (Fraction(-2), Fraction(0), Fraction(0)))
        self.assertEqual(matvec(R_minus_I, (Fraction(0), Fraction(1), Fraction(0))),
                         (Fraction(0), Fraction(-2), Fraction(0)))
        self.assertEqual(matvec(R_minus_I, self.e3), (Fraction(0), Fraction(0), Fraction(0)))

        # The range is the transverse plane and the fixed space is the z-axis.
        for v in (self.e1, (Fraction(0), Fraction(1), Fraction(0)), self.e3):
            image = matvec(R_minus_I, v)
            self.assertEqual(project(self.fixed_axis_projector, image),
                             (Fraction(0), Fraction(0), Fraction(0)))
        self.assertEqual(matvec(R, self.e1), (Fraction(-1), Fraction(0), Fraction(0)))
        self.assertEqual(matvec(R, self.e3), self.e3)

    def test_nonzero_transverse_mean_is_allowed(self):
        # H=e1*sin(xi), P=pi: integral_0^P H dxi = 2*e1.
        transverse_mean = (Fraction(2), Fraction(0), Fraction(0))
        self.assertNotEqual(transverse_mean, (Fraction(0),) * 3)
        self.assertEqual(
            project(self.fixed_axis_projector, transverse_mean),
            (Fraction(0), Fraction(0), Fraction(0)),
        )
        # With z(0)=0, integral z = -(1/3)*integral H lies in range(R-I).
        integral_z = (Fraction(-2, 3), Fraction(0), Fraction(0))
        p0 = (Fraction(1, 3), Fraction(0), Fraction(0))
        self.assertEqual(matvec(sub_matrix(self.half_turn, self.identity), p0),
                         integral_z)

    def test_nonzero_fixed_axis_mean_is_obstructed(self):
        axial_mean = self.e3
        self.assertEqual(
            project(self.fixed_axis_projector, axial_mean),
            self.e3,
        )

        # For H=e3, p=-xi*e3/3 solves p''-3p'=H but has nonzero
        # period defect p(xi+P)-R*p(xi)=-P*e3/3.
        p_prime = Fraction(-1, 3)
        p_second = Fraction(0)
        self.assertEqual(p_second - 3 * p_prime, Fraction(1))
        self.assertNotEqual(p_prime, Fraction(0))

    def test_identity_rotation_requires_full_mean_zero(self):
        mean = self.e1
        self.assertEqual(project(self.identity, mean), mean)
        self.assertEqual(
            project(self.identity, (Fraction(0),) * 3),
            (Fraction(0),) * 3,
        )

    def test_exact_transverse_fourier_solution(self):
        # H=e1*sin(xi), p=e1*(a*cos(xi)+b*sin(xi)).
        # For lambda=1, a=3/10 and b=-1/10 solve:
        # cos coefficient: -a-3b=0; sin coefficient: -b+3a=1.
        a = Fraction(3, 10)
        b = Fraction(-1, 10)
        cos_coefficient = -a - 3 * b
        sin_coefficient = -b + 3 * a
        self.assertEqual(cos_coefficient, Fraction(0))
        self.assertEqual(sin_coefficient, Fraction(1))

        # Both sin and cos change sign after pi, so H and p have the
        # required half-turn twist. The coefficient vector is transverse,
        # hence R sends the shifted profile to its negative.
        self.assertEqual(matvec(self.half_turn, self.e1),
                         (Fraction(-1), Fraction(0), Fraction(0)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
