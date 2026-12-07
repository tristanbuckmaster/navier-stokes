from fractions import Fraction as F
import unittest


def trace(a):
    return sum(a[i][i] for i in range(3))


def trace_free(a):
    t = trace(a)
    return tuple(tuple(a[i][j] - (t if i == j else 0) / 3
                       for j in range(3)) for i in range(3))


def p2_coefficient(a, omega):
    A = trace_free(a)
    q = sum(omega[i] * A[i][j] * omega[j]
            for i in range(3) for j in range(3))
    return F(3, 4) * q


def grad_numerator(a, omega):
    A = trace_free(a)
    q = sum(omega[i] * A[i][j] * omega[j]
            for i in range(3) for j in range(3))
    return tuple(
        2 * sum(A[i][j] * omega[j] for j in range(3)) - 5 * q * omega[i]
        for i in range(3)
    )


class SolenoidalQuadrupoleSharpnessTests(unittest.TestCase):
    def test_normalized_stress_sequence_converges_to_rank_one(self):
        # Exact rational model S_N = diag(1 + N^-2, N^-2, 0),
        # rescaled to fixed trace 2E_*.
        energy = F(7, 3)
        for n in (2, 5, 20, 100):
            raw = ((1 + F(1, n*n), F(0), F(0)),
                   (F(0), F(1, n*n), F(0)),
                   (F(0), F(0), F(0)))
            factor = 2 * energy / trace(raw)
            normalized = tuple(tuple(factor * raw[i][j] for j in range(3))
                               for i in range(3))
            self.assertEqual(trace(normalized), 2 * energy)
            self.assertLess(abs(normalized[0][0] - 2*energy), 2*energy / (n*n))
            self.assertLess(abs(normalized[1][1]), 2*energy / (n*n))

    def test_pressure_constant_is_sharp_in_rank_one_limit(self):
        energy = F(5, 2)
        s = ((2*energy, F(0), F(0)),
             (F(0), F(0), F(0)),
             (F(0), F(0), F(0)))
        self.assertEqual(p2_coefficient(s, (F(1), F(0), F(0))), energy)

    def test_gradient_constant_is_sharp_in_rank_one_limit(self):
        energy = F(5, 2)
        s = ((2*energy, F(0), F(0)),
             (F(0), F(0), F(0)),
             (F(0), F(0), F(0)))
        g = grad_numerator(s, (F(1), F(0), F(0)))
        self.assertEqual(g, (-4*energy, F(0), F(0)))
        self.assertEqual(F(3, 4) * abs(g[0]), 3*energy)

    def test_isotropic_stress_has_zero_quadrupole(self):
        c = F(11, 7)
        s = ((c, F(0), F(0)),
             (F(0), c, F(0)),
             (F(0), F(0), c))
        self.assertEqual(trace_free(s), ((F(0), F(0), F(0)),
                                         (F(0), F(0), F(0)),
                                         (F(0), F(0), F(0))))
        self.assertEqual(p2_coefficient(s, (F(1), F(0), F(0))), 0)

    def test_solenoidal_approximants_approach_both_sharp_coefficients(self):
        energy = F(7, 3)
        for n in (2, 5, 20, 100):
            eps = F(1, n*n)
            raw = ((1 + eps, F(0), F(0)),
                   (F(0), eps, F(0)),
                   (F(0), F(0), F(0)))
            factor = 2 * energy / trace(raw)
            normalized = tuple(tuple(factor * raw[i][j] for j in range(3))
                               for i in range(3))
            p = p2_coefficient(normalized, (F(1), F(0), F(0)))
            g = grad_numerator(normalized, (F(1), F(0), F(0)))
            grad = F(3, 4) * abs(g[0])
            self.assertLessEqual(energy - p, 3*energy*eps/2)
            self.assertLessEqual(3*energy - grad, 9*energy*eps/2)


if __name__ == "__main__":
    unittest.main()
