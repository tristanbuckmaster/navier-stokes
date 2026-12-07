"""Exact finite controls for the physical L2 pressure-action estimate.

Polynomial fields check identities only; they are not evolved NS solutions.
The analytic whole-space theorem and hypotheses are in the companion note.
"""

from fractions import Fraction as F
from itertools import product
import unittest


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def power(a, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, a)
    return out


def derivative(a):
    return [k * x for k, x in enumerate(a)][1:] or [F(0)]


def add(*polys):
    out = [F(0)] * max(map(len, polys))
    for poly in polys:
        for k, x in enumerate(poly):
            out[k] += x
    return out


def scale(a, c):
    return [c * x for x in a]


def integral(a, left=F(0), right=F(1)):
    return sum((x * (right ** (k + 1) - left ** (k + 1)) / (k + 1)
                for k, x in enumerate(a)), F(0))


def weighted(a, radial_power):
    return integral([F(0)] * radial_power + a)


class PressureActionChecks(unittest.TestCase):
    def test_compact_signed_swirl_cross_term_and_shape_norm(self):
        # eta=a(r)b(z), with sixfold boundary zeros and |eta|<=1.
        # Norms are divided by the same physical angular factor 2*pi.
        for radial_order in (6, 7):
            a = power([F(1), F(0), F(-1)], radial_order)
            vr = add(a, [F(0)] + derivative(a))
            h = add(scale(vr, 4), scale(a, -2))
            a2 = weighted(mul(a, a), 1)
            vr2 = weighted(mul(vr, vr), 1)
            self.assertEqual(weighted(mul(vr, a), 1), 0)
            self.assertEqual(weighted(mul(h, h), 1), 16 * vr2 + 4 * a2)
            for sign_changing in (False, True):
                b = power([F(1), F(0), F(-1)], 6)
                if sign_changing:
                    b = [F(0)] + b
                b2 = integral(mul(b, b), F(-1), F(1))
                bz2 = integral(mul(derivative(b), derivative(b)), F(-1), F(1))
                full_gradient = (vr2 + a2) * b2 + weighted(mul(a, a), 3) * bz2
                test_shape = mul(power(a, 3), h)
                shape_l2 = weighted(mul(test_shape, test_shape), 1) * integral(power(b, 8), F(-1), F(1))
                self.assertGreater(shape_l2, 0)
                self.assertLess(shape_l2, 16 * full_gradient)

    def test_pressure_pairing_and_angular_conversion(self):
        # rho=r^2: after dividing the lifted pairing by 2*pi^2,
        # it is integral rho*p_rho*eta^4. The physical pF pairing
        # divided by 2*pi is integral p*d_rho(rho*eta^4).
        eta4 = power([F(1), F(-1)], 24)
        rho_eta4 = [F(0)] + eta4
        axial = power([F(1), F(0), F(-1)], 24)
        for p_rho, p_z in product(
                ([F(1)], [F(1), F(2)], [F(2), F(-1), F(3)]),
                ([F(1)], [F(1), F(1)], [F(1), F(0), F(2)])):
            dz = integral(mul(axial, p_z), F(-1), F(1))
            lifted = integral(mul(rho_eta4, derivative(p_rho))) * dz
            physical = integral(mul(p_rho, derivative(rho_eta4))) * dz
            self.assertEqual(lifted, -physical)
        self.assertEqual(integral(derivative(rho_eta4)), 0)

    def test_rank_one_fourier_contraction_constant_one(self):
        for xi in ((1, 0, 0), (1, 2, -3), (2, -1, 2), (3, 4, 5)):
            xi2 = sum(x * x for x in xi)
            rank_one = [[F(x * y) for y in xi] for x in xi]
            tensors = (rank_one, [[F(2 + i - 3 * j) for j in range(3)] for i in range(3)],
                       [[F(1 if i == j else -2) for j in range(3)] for i in range(3)])
            for tensor in tensors:
                contraction = sum(xi[i] * xi[j] * tensor[i][j] for i in range(3) for j in range(3))
                frobenius2 = sum(x * x for row in tensor for x in row)
                self.assertLessEqual(contraction ** 2, xi2 ** 2 * frobenius2)
            self.assertEqual(sum(xi[i] * xi[j] * rank_one[i][j] for i in range(3) for j in range(3)) ** 2,
                             xi2 ** 2 * sum(x * x for row in rank_one for x in row))

    def test_independent_temporal_action_and_energy_accounting(self):
        # a(t) represents ||u||4^2 and b(t) represents ||grad w||2.
        # Histories are scalar controls, not assertions of PDE realizability.
        for a, b, nu in product(
                ([F(1), F(1)], [F(2), F(-1)]),
                ([F(1), F(0), F(1)], [F(1), F(-1), F(1)]),
                (F(1, 3), F(2))):
            action = integral(mul(a, b))
            a4 = integral(mul(a, a))
            dissipation = integral(mul(b, b))
            terminal_energy = F(3)
            initial_energy = terminal_energy + 2 * nu * dissipation
            self.assertEqual((initial_energy - terminal_energy) / (2 * nu), dissipation)
            self.assertLessEqual(action ** 2, a4 * dissipation)
            self.assertLessEqual(action ** 2, a4 * initial_energy / (2 * nu))

    def test_physical_navier_stokes_action_scaling(self):
        # Compare squared pressure caps with the fixed (4*pi)^2 suppressed.
        amplitude, mass, a4, energy, nu, h = map(F, (2, 3, 5, 7, 1, 2))
        cap2 = amplitude ** 6 * a4 * energy / (2 * nu * mass ** 2)
        swirl = h * amplitude ** 2
        for lam in (F(1, 2), F(3, 2), F(4)):
            transformed = ((amplitude * lam ** 2) ** 6 * (a4 / lam)
                           * (energy / lam) / (2 * nu * (mass * lam ** 3) ** 2))
            self.assertEqual(transformed, cap2 * lam ** 4)
            self.assertEqual((h / lam ** 2) * (amplitude * lam ** 2) ** 2, swirl * lam ** 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
