"""Optional exact SymPy checks for the low-order curvature obstruction.

No PDE solution, quadrature enclosure, or floating-point asymptotic fit is
used here. Fourier coefficients are integrated exactly against a Gaussian;
each remaining nonzero frequency is a Laurent polynomial times exp(-c*k^2).
"""

import unittest

import sympy as sp


k = sp.symbols("k", positive=True)
z, transverse = sp.symbols("z transverse", real=True)
q = sp.symbols("q", nonzero=True)
cosine = (q + 1 / q) / 2
sine = (q - 1 / q) / (2 * sp.I)
amplitude = 1 + cosine / k


def gaussian_z_polynomial(power, frequency, variance):
    """E[z^power exp(i*t*z)] / exp(-variance*t^2/2)."""
    t = sp.symbols("t", real=True)
    polynomial = sp.S.One
    for _ in range(power):
        polynomial = sp.expand(-sp.I * sp.diff(polynomial, t)
                               + sp.I * variance * t * polynomial)
    return polynomial.subs(t, frequency)


def gaussian_fourier_modes(expression, variance=sp.Rational(1, 4),
                           transverse_dimension=4):
    """Map |n| to the exact coefficient of exp(-variance*n^2*k^2/2).

    q denotes exp(i*k*z); transverse denotes sum of squares of independent
    transverse Gaussian coordinates, each of variance `variance`.
    """
    result = {}
    for term in sp.Add.make_args(sp.expand(expression)):
        powers = term.as_powers_dict()
        n = int(powers.get(q, 0))
        z_power = int(powers.get(z, 0))
        transverse_power = int(powers.get(transverse, 0))
        coefficient = term / (q ** n * z ** z_power
                              * transverse ** transverse_power)
        radial_moment = ((2 * variance) ** transverse_power
                         * sp.rf(sp.Rational(transverse_dimension, 2),
                                 transverse_power))
        value = (coefficient * radial_moment
                 * gaussian_z_polynomial(z_power, n * k, variance))
        result[abs(n)] = result.get(abs(n), 0) + value
    return {n: sp.cancel(value) for n, value in sorted(result.items())}


def reconstruct(modes, variance):
    return sum(value * sp.exp(-variance * n * n * k * k / 2)
               for n, value in modes.items())


class CurvatureLowOrderChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        radius_square = transverse + z * z
        gradient_square = (radius_square * amplitude ** 2
                           + 2 * z * amplitude * sine + sine ** 2)
        laplacian = ((radius_square - 5) * amplitude
                     + 2 * z * sine - k * cosine)
        uncentered_curvature = (12 * gradient_square
                                + 8 * amplitude * laplacian)
        hessian_square = (amplitude ** 2 * (radius_square ** 2 - 2 * radius_square + 5)
                          + sine ** 2 * (2 * radius_square + 2 * z * z)
                          + k * k * cosine ** 2
                          + 4 * amplitude * sine * z * (radius_square - 1)
                          - 2 * k * amplitude * cosine * (z * z - 1)
                          - 4 * k * cosine * sine * z)
        cls.mass = gaussian_fourier_modes(amplitude ** 4)
        cls.fisher = gaussian_fourier_modes(amplitude ** 2 * gradient_square)
        cls.curvature_square = gaussian_fourier_modes(uncentered_curvature ** 2)
        cls.weighted_hessian = gaussian_fourier_modes(amplitude ** 2 * hessian_square)
        cls.gradient_fourth = gaussian_fourier_modes(gradient_square ** 2)

    def test_gaussian_moment_engine(self):
        self.assertEqual(gaussian_fourier_modes(z ** 4), {0: sp.Rational(3, 16)})
        self.assertEqual(gaussian_fourier_modes(transverse ** 2),
                         {0: sp.Rational(3, 2)})
        self.assertEqual(gaussian_fourier_modes((transverse + z * z) ** 2),
                         {0: sp.Rational(35, 16)})
        self.assertEqual(gaussian_fourier_modes(z * q), {1: sp.I * k / 4})
        self.assertEqual(gaussian_fourier_modes(z * sine), {1: k / 4})
        self.assertEqual(gaussian_fourier_modes(cosine ** 2),
                         {0: sp.Rational(1, 2), 2: sp.Rational(1, 2)})

    def test_cartesian_differentiation(self):
        coordinates = sp.symbols("x1 x2 x3 x4 z", real=True)
        zz = coordinates[-1]
        r2 = sum(x * x for x in coordinates)
        psi = sp.exp(-r2 / 2)
        b = 1 + sp.cos(k * zz) / k
        eta = psi * b
        for index, coordinate in enumerate(coordinates):
            expected = -psi * (b * coordinate
                               + (sp.sin(k * zz) if index == 4 else 0))
            self.assertEqual(sp.simplify(sp.diff(eta, coordinate) - expected), 0)
        expected_laplacian = psi * ((r2 - 5) * b
                                    + 2 * zz * sp.sin(k * zz)
                                    - k * sp.cos(k * zz))
        self.assertEqual(sp.simplify(sum(sp.diff(eta, x, 2) for x in coordinates)
                                     - expected_laplacian), 0)
        for i, xi in enumerate(coordinates):
            for j in range(i, len(coordinates)):
                xj = coordinates[j]
                expected = psi * ((xi * xj - int(i == j)) * b
                                  + sp.sin(k * zz) * (xi * int(j == 4)
                                                       + xj * int(i == 4))
                                  - k * sp.cos(k * zz) * int(i == j == 4))
                self.assertEqual(sp.simplify(sp.diff(eta, xi, xj) - expected), 0)

    def test_exact_zero_frequency_and_limits(self):
        mass_zero = 1 + 3 / k ** 2 + sp.Rational(3, 8) / k ** 4
        fisher_zero = (sp.Rational(5, 4) * mass_zero
                       + sp.Rational(1, 2) + sp.Rational(1, 8) / k ** 2)
        square_zero = 475 * mass_zero + 32 * k ** 2 + 434 + 95 / k ** 2
        self.assertEqual(sp.cancel(self.mass[0] - mass_zero), 0)
        self.assertEqual(sp.cancel(self.fisher[0] - fisher_zero), 0)
        self.assertEqual(sp.cancel(self.curvature_square[0] - square_zero), 0)
        for modes in (self.mass, self.fisher, self.curvature_square):
            self.assertLessEqual(max(modes), 4)
            for frequency, coefficient in modes.items():
                self.assertEqual(sp.im(sp.expand(coefficient)), 0)
                # A Laurent polynomial times exp(-c*k^2) tends to zero.
                denominator = sp.fraction(sp.cancel(coefficient))[1]
                self.assertEqual(len(sp.Poly(denominator, k).terms()), 1)
                if frequency:
                    self.assertEqual(sp.limit(coefficient * sp.exp(-frequency ** 2
                                          * k ** 2 / 8), k, sp.oo), 0)
        fisher_limit = sp.limit(fisher_zero / mass_zero, k, sp.oo)
        curvature = square_zero / mass_zero - 144 * (fisher_zero / mass_zero) ** 2
        self.assertEqual(fisher_limit, sp.Rational(7, 4))
        self.assertEqual(sp.limit(curvature / k ** 2, k, sp.oo), 32)

    def test_full_five_dimensional_hessian_identity(self):
        frequencies = set(self.curvature_square) | set(self.weighted_hessian)
        frequencies |= set(self.gradient_fourth)
        for frequency in frequencies:
            self.assertEqual(sp.cancel(self.curvature_square.get(frequency, 0)
                                       - 64 * self.weighted_hessian.get(frequency, 0)
                                       - 80 * self.gradient_fourth.get(frequency, 0)), 0)
        self.assertEqual(sp.limit(self.weighted_hessian[0]
                                   / (self.mass[0] * k * k), k, sp.oo),
                         sp.Rational(1, 2))

    def test_exact_lifted_mass(self):
        expected = {
            0: 1 + 3 / k ** 2 + sp.Rational(3, 8) / k ** 4,
            1: 4 / k + 3 / k ** 3,
            2: 3 / k ** 2 + sp.Rational(1, 2) / k ** 4,
            3: 1 / k ** 3,
            4: sp.Rational(1, 8) / k ** 4,
        }
        self.assertEqual(set(self.mass), set(expected))
        for frequency in expected:
            self.assertEqual(sp.cancel(self.mass[frequency] - expected[frequency]), 0)

    def test_physical_energy_and_enstrophy(self):
        half = sp.Rational(1, 2)
        energy_integrand = transverse * amplitude ** 2
        gradient_integrand = ((2 - 2 * transverse + transverse ** 2
                               + transverse * z * z) * amplitude ** 2
                              + 2 * transverse * z * amplitude * sine
                              + transverse * sine ** 2)
        energy = reconstruct(gaussian_fourier_modes(energy_integrand, half, 2), half)
        gradient = reconstruct(gaussian_fourier_modes(gradient_integrand, half, 2), half)
        expected_energy = 1 + 2 / k * sp.exp(-k ** 2 / 4)
        expected_energy += (1 + sp.exp(-k ** 2)) / (2 * k ** 2)
        expected_gradient = 3 + sp.Rational(5, 4) / k ** 2
        expected_gradient += (5 / k + k / 2) * sp.exp(-k ** 2 / 4)
        expected_gradient += sp.Rational(5, 4) / k ** 2 * sp.exp(-k ** 2)
        self.assertEqual(sp.simplify(energy - expected_energy), 0)
        self.assertEqual(sp.simplify(gradient - expected_gradient), 0)
        self.assertEqual(sp.limit(gradient / energy, k, sp.oo), 3)

    def test_physical_gradient_integrand_independently(self):
        x, y, zz = sp.symbols("x y zz", real=True)
        psi = sp.exp(-(x * x + y * y + zz * zz) / 2)
        b = 1 + sp.cos(k * zz) / k
        eta = psi * b
        velocity = (-y * eta, x * eta, sp.S.Zero)
        coordinates = (x, y, zz)
        divergence = sum(sp.diff(component, coordinate)
                         for component, coordinate in zip(velocity, coordinates))
        self.assertEqual(sp.simplify(divergence), 0)
        direct = sum(sp.diff(component, coordinate) ** 2
                     for component in velocity for coordinate in coordinates)
        rr = x * x + y * y
        expected = psi ** 2 * ((2 - 2 * rr + rr * rr + rr * zz * zz) * b * b
                              + 2 * rr * zz * b * sp.sin(k * zz)
                              + rr * sp.sin(k * zz) ** 2)
        self.assertEqual(sp.simplify(sp.expand(direct - expected)), 0)

    def test_tensor_contraction(self):
        for dimension in (1, 2, 5):
            g = sp.Matrix(sp.symbols(f"g0:{dimension}", real=True))
            square = (g.T * g)[0]
            tensor = square * sp.eye(dimension) + 2 * g * g.T
            self.assertEqual(sp.expand(sum(value * value for value in tensor)
                                       - (dimension + 8) * square ** 2), 0)

    def test_exact_compact_examples_with_zeros(self):
        x = sp.symbols("x", real=True)
        for eta in ((1 - x * x) ** 2, x * (1 - x * x) ** 2):
            first, second = sp.diff(eta, x), sp.diff(eta, x, 2)
            integrate = lambda expression: sp.integrate(sp.expand(expression), (x, -1, 1))
            mass = integrate(eta ** 4)
            fisher = integrate(eta ** 2 * first ** 2) / mass
            weighted_hessian = integrate(eta ** 2 * second ** 2)
            gradient_fourth = integrate(first ** 4)
            W = 12 * first ** 2 + 8 * eta * second + 12 * fisher * eta ** 2
            curvature = integrate(W ** 2) / mass
            self.assertEqual(curvature,
                             (64 * weighted_hessian + 80 * gradient_fourth) / mass
                             - 144 * fisher ** 2)
            self.assertLessEqual(gradient_fourth, 9 * weighted_hessian)
            self.assertGreater(curvature, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
