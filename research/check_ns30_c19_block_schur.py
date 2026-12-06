#!/usr/bin/env python3
"""Exact-rational checks for the NS-30 C19 block-Schur criterion.

This verifies scalar majorant algebra and a finite-dimensional Schur identity.
It does not validate any actual DSS-profile operator bounds or certificate.
"""
from fractions import Fraction as F
import unittest


def contraction_weights(a: F, b: F, c: F, d: F):
    """Return (r, q) for a positive weighted-max contraction, or None."""
    if min(a, b, c, d) < 0:
        return None
    if a >= 1 or d >= 1 or b * c >= (1 - a) * (1 - d):
        return None

    if b == 0 and c == 0:
        r = F(1)
    elif b == 0:
        r = c / (1 - d) + 1
    elif c == 0:
        r = (1 - a) / (2 * b)
    else:
        lower = c / (1 - d)
        upper = (1 - a) / b
        assert lower < upper
        r = (lower + upper) / 2

    q = max(a + b * r, d + c / r)
    assert r > 0 and q < 1
    return r, q


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def scalar_schur(a, row, col, block):
    """Compute a - row * block^{-1} * col for an invertible 2x2 block."""
    determinant = det2(block)
    assert determinant != 0
    inverse = [
        [block[1][1] / determinant, -block[0][1] / determinant],
        [-block[1][0] / determinant, block[0][0] / determinant],
    ]
    product = [
        inverse[0][0] * col[0] + inverse[0][1] * col[1],
        inverse[1][0] * col[0] + inverse[1][1] * col[1],
    ]
    return a - row[0] * product[0] - row[1] * product[1]


class TestNS30BlockSchur(unittest.TestCase):
    def test_two_channel_weights(self):
        cases = [
            (F(1, 4), F(1, 8), F(1, 6), F(1, 3)),
            (F(1, 2), F(0), F(1, 4), F(1, 4)),
            (F(1, 4), F(1, 4), F(0), F(1, 2)),
            (F(1, 4), F(0), F(0), F(3, 4)),
        ]
        for a, b, c, d in cases:
            result = contraction_weights(a, b, c, d)
            self.assertIsNotNone(result)
            r, q = result
            self.assertGreater(r, 0)
            self.assertLess(q, 1)
            self.assertLessEqual(a + b * r, q)
            self.assertLessEqual(d + c / r, q)

    def test_failure_boundaries_are_inconclusive(self):
        cases = [
            (F(1), F(0), F(0), F(0)),
            (F(0), F(0), F(0), F(1)),
            (F(1, 2), F(1, 2), F(1, 2), F(1, 2)),
            (F(1, 2), F(1), F(1), F(1, 2)),
            (F(-1, 10), F(0), F(0), F(0)),
        ]
        for case in cases:
            self.assertIsNone(contraction_weights(*case))

    def test_exact_two_by_two_spectral_radius_condition(self):
        # For a nonnegative 2x2 matrix [[a,b],[c,d]], rho(M)<1 iff
        # a<1, d<1 and (1-a)(1-d)>bc.
        for a in (F(0), F(1, 4), F(1, 2), F(3, 4)):
            for d in (F(0), F(1, 3), F(2, 3)):
                for b in (F(0), F(1, 5), F(2, 5)):
                    for c in (F(0), F(1, 7), F(3, 7)):
                        criterion = (
                            a < 1 and d < 1
                            and b * c < (1 - a) * (1 - d)
                        )
                        self.assertEqual(
                            contraction_weights(a, b, c, d) is not None,
                            criterion,
                        )

    def test_parity_gap_ratio_is_two(self):
        # alpha_odd=S/(2*pi), alpha_even=S/(4*pi).
        self.assertEqual(F(1, 2) / F(1, 4), 2)

    def test_finite_dimensional_schur_determinant_identity(self):
        # A = [[a, row], [col, block]], det(A)=det(block)*Schur(A).
        matrix = [
            [F(4), F(1), F(2)],
            [F(3), F(5), F(1)],
            [F(1), F(2), F(4)],
        ]
        block = [[F(5), F(1)], [F(2), F(4)]]
        row = [F(1), F(2)]
        col = [F(3), F(1)]
        schur = scalar_schur(F(4), row, col, block)
        self.assertEqual(schur, F(7, 2))
        self.assertEqual(det3(matrix), det2(block) * schur)
        self.assertEqual(det3(matrix), F(63))


if __name__ == "__main__":
    unittest.main(verbosity=2)
