#!/usr/bin/env python3
"""Exact-rational checks for the axisymmetric resonance recurrence obstruction."""
from fractions import Fraction as F
import unittest


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def verify():
    # Verify the closed forms solve f_l=(2l+1)/(2l-3) f_(l-2).
    for k in range(1, 1000):
        even_prev = F(4*k - 3)
        even_now = F(4*k + 1)
        require(even_now == F(4*k+1, 4*k-3) * even_prev, "even recurrence closed form")

        odd_prev = F(4*k - 1, 3)
        odd_now = F(4*k + 3, 3)
        ell = 2*k + 1
        require(odd_now == F(2*ell + 1, 2*ell - 3) * odd_prev, "odd recurrence closed form")

    # Parseval contributions 2 f_l^2/(2l+1) for f0=f1=1.
    # Each subsequence grows linearly in k, so partial sums grow quadratically.
    even_partial = F(0)
    odd_partial = F(0)
    previous_even = F(0)
    previous_odd = F(0)
    for K in (10, 50, 100, 250, 500):
        even_partial = sum((2 * F(4*k + 1) for k in range(K + 1)), F(0))
        odd_partial = sum((2 * F(4*k + 3, 9) for k in range(K + 1)), F(0))
        require(even_partial > previous_even, "even Parseval partial sum divergence")
        require(odd_partial > previous_odd, "odd Parseval partial sum divergence")
        previous_even, previous_odd = even_partial, odd_partial
        require(even_partial == F(2) * sum((4*k + 1 for k in range(K + 1)), 0), "even Parseval exact partial sum")
        require(odd_partial == F(2, 9) * sum((4*k + 3 for k in range(K + 1)), 0), "odd Parseval exact partial sum")

    # If f0=f1=0, recurrence forces all coefficients to zero.
    coeffs = [F(0), F(0)]
    for ell in range(2, 1000):
        coeffs.append(F(2*ell + 1, 2*ell - 3) * coeffs[ell - 2])
    require(all(c == 0 for c in coeffs), "zero initial coefficients force zero recurrence")

    print('PASS: exact even/odd closed-form recurrence solutions')
    print('PASS: Legendre Parseval partial sums diverge for either nonzero seed')
    print('PASS: zero seeds force the entire recurrence to vanish')
    print('Scope: isolated toroidal cross-stress channel; other source channels may cancel')


class AxisymmetricRationalResonanceTests(unittest.TestCase):
    def test_recurrence_and_parseval_obstruction(self):
        verify()


if __name__ == '__main__':
    unittest.main()
