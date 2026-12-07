"""Exact compact-polynomial integration controls for the Hessian identity."""
from fractions import Fraction as F
import unittest

from q5_curvature_hessian import hessian_variance_upper, sobolev_debt_upper


def mul(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def integral_product(*polynomials):
    product = [F(1)]
    for polynomial in polynomials:
        product = mul(product, polynomial)
    return sum((2 * value / (index + 1)
                for index, value in enumerate(product) if index % 2 == 0), F(0))


def separable_integrals(f, g):
    # eta=f(x)g(y) on [-1,1]^2, with f,g and first derivatives zero at boundaries.
    # Compute each integral directly from partial derivatives, without the identity.
    fx, gx = derivative(f), derivative(g)
    fxx, gxx = derivative(fx), derivative(gx)
    f4, g4 = integral_product(f, f, f, f), integral_product(g, g, g, g)
    fh = integral_product(f, f, fxx, fxx)
    gh = integral_product(g, g, gxx, gxx)
    fi = integral_product(f, f, fx, fx)
    gi = integral_product(g, g, gx, gx)
    fl = integral_product(f, f, f, fxx)
    gl = integral_product(g, g, g, gxx)
    i1 = fh * g4 + 2 * fl * gl + f4 * gh
    i2 = integral_product(f, fxx, fx, fx) * g4 + fl * gi + fi * gl
    i2 += f4 * integral_product(g, gxx, gx, gx)
    i3 = integral_product(fx, fx, fx, fx) * g4 + 2 * fi * gi
    i3 += f4 * integral_product(gx, gx, gx, gx)
    h = fh * g4 + 2 * fi * gi + f4 * gh
    return i1, i2, i3, h


class HessianDebtTests(unittest.TestCase):
    def test_independent_two_dimensional_compact_integrals(self):
        bump = [F(1), F(0), F(-3), F(0), F(3), F(0), F(-1)]
        for f_factor, g_factor in [([1], [1]), ([1, 1], [2, -1]), ([0, 1], [1, 0, 2])]:
            f, g = mul(bump, f_factor), mul(bump, g_factor)
            i1, i2, i3, h = separable_integrals(f, g)
            self.assertEqual(h, i1 + 3 * i2 + i3)
            self.assertEqual(64 * i1 + 192 * i2 + 144 * i3, 64 * h + 80 * i3)
            self.assertGreater(h, 0)
            self.assertGreater(i3, 0)

    def test_gaussian_exact_variance(self):
        self.assertEqual(hessian_variance_upper(1, 1, 1, F(75, 16), F(35, 16), F(5, 4)), 250)

    def test_directed_enclosures_and_monotonicity(self):
        exact = hessian_variance_upper(1, 1, 1, F(75, 16), F(35, 16), F(5, 4))
        loose = hessian_variance_upper(1, F(19, 20), F(21, 20), 5, F(9, 4), 1)
        no_fisher = hessian_variance_upper(1, F(19, 20), F(21, 20), 5, F(9, 4))
        self.assertGreater(loose, exact)
        self.assertGreater(no_fisher, loose)

    def test_sobolev_constant_and_scaling(self):
        self.assertEqual(sobolev_debt_upper(1, 2, 3, 5), 630)
        # Under NS spatial scaling in R5: Z->lambda^3 Z, M->lambda^2 M, H2->lambda^3 H2.
        base = sobolev_debt_upper(F(2, 3), 2, 3, 5)
        scale = F(7, 5)
        transformed = sobolev_debt_upper(F(2, 3), 2 * scale**3, 3 * scale**2, 5 * scale**3)
        self.assertEqual(transformed, scale**4 * base)
        self.assertEqual(sobolev_debt_upper(0, 1, 2, 3), 0)

    def test_invalid_or_inconsistent_enclosures(self):
        for values in [(1, 0, 1, 1, 1, 0), (1, 2, 1, 1, 1, 0),
                       (1, 1, 1, -1, 1, 0), (1, 1, 1, 1, 1, 2)]:
            with self.assertRaises(ValueError):
                hessian_variance_upper(*values)
        for bad in [0.1, True, "1e-4"]:
            with self.assertRaises(ValueError):
                sobolev_debt_upper(bad, 1, 1, 1)


if __name__ == "__main__":
    unittest.main()
