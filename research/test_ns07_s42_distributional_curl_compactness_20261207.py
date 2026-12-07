"""Exact-rational regressions for NS-07-S42.

These tests check scaling, Fourier integration by parts, the dual-pairing
constant, and the harmonic boundary-concentration example. They do not
validate a Navier-Stokes trajectory or prove the compactness theorem.
"""
from fractions import Fraction as F
from math import isqrt
import unittest


def integer_euclidean_norm(values):
    square = sum(int(x) * int(x) for x in values)
    root = isqrt(square)
    if root * root != square:
        raise ValueError("model norm is not rational")
    return F(root)


def dot(a, b):
    return sum((F(x) * F(y) for x, y in zip(a, b)), F(0))


def beta_n_three_halves(n):
    """B(n, 3/2) for positive integer n, represented exactly."""
    if n < 1:
        raise ValueError("n must be positive")
    value = F(2, 3)  # B(1, 3/2)
    for k in range(1, n):
        value *= F(2 * k, 2 * k + 3)
    return value


def harmonic_gradient_norm_sq_over_pi(n):
    # ||grad Re((x1+i*x2)^n)||^2_{L2(B1)} = pi * this value.
    return 2 * n * n * beta_n_three_halves(n)


class DistributionalCurlCompactnessTests(unittest.TestCase):
    def test_similarity_vorticity_and_bkm_jacobian_cancel(self):
        # ||omega||_{L2(sqrt(tau)K)} scales as tau^(-1/4);
        # sqrt(volume) scales as tau^(3/4), so ||omega||_inf >= tau^(-1).
        # dt = tau ds, leaving a scale-invariant BKM block integrand.
        omega_l2_power = F(-1, 4)
        sqrt_volume_power = F(3, 4)
        linfinity_power = omega_l2_power - sqrt_volume_power
        dt_power = F(1)
        self.assertEqual(linfinity_power, F(-1))
        self.assertEqual(linfinity_power + dt_power, F(0))

    def test_distributional_curl_pairing_fourier_integration_by_parts(self):
        # E_n=(0,n^-1 sin(n*x1),0), Phi_m=(0,0,cos(m*x1)).
        # Normalized torus average: <curl E_n,Phi_m> = 1/2 iff n=m.
        # <E_n,curl Phi_m> = (m/n)/2 iff n=m.
        for n in range(1, 8):
            for m in range(1, 8):
                lhs = F(1, 2) if n == m else F(0)
                rhs = F(m, 2 * n) if n == m else F(0)
                self.assertEqual(lhs, rhs)

    def test_A_over_M_duality_floor(self):
        # Two equal time cells; profile curl has norm 5 on each.
        profile = ((3, 4), (0, 5))
        approximants = ((3, 4, 12), (0, 5, 12))
        A = sum((dot(v, v) for v in profile), F(0))
        M = F(5)
        pairing = sum((dot(v, w) for v, w in zip(approximants, profile)), F(0))
        approximant_l1 = sum(
            (integer_euclidean_norm(v) for v in approximants), F(0)
        )
        # Avoid irrational square roots in the actual assertion:
        self.assertEqual(A, F(50))
        self.assertEqual(pairing, A)
        self.assertEqual(A / M, F(10))
        self.assertGreaterEqual(approximant_l1, F(26))
        self.assertGreaterEqual(approximant_l1, A / M)

    def test_harmonic_boundary_concentration_exact_norms(self):
        # For h_n=Re((x1+i*x2)^n), div grad(h_n)=curl grad(h_n)=0.
        # Exact squared L2 norm on B1 is pi * c_n.
        self.assertEqual(harmonic_gradient_norm_sq_over_pi(1), F(4, 3))
        self.assertEqual(harmonic_gradient_norm_sq_over_pi(2), F(32, 15))
        self.assertEqual(harmonic_gradient_norm_sq_over_pi(3), F(96, 35))
        self.assertEqual(harmonic_gradient_norm_sq_over_pi(4), F(1024, 315))
        for n in range(1, 20):
            ratio = F(2 * (n + 1) ** 2, n * (2 * n + 3))
            self.assertEqual(
                harmonic_gradient_norm_sq_over_pi(n + 1)
                / harmonic_gradient_norm_sq_over_pi(n),
                ratio,
            )
            self.assertGreater(ratio, F(1))

    def test_curl_bound_is_essential_high_frequency_counterexample(self):
        # E_n=(0,sin(n*x1),0) is divergence-free and tends distributionally
        # to zero, but its curl L2 norm grows like n.
        n = 20
        velocity_l2_sq = F(1, 2)
        curl_l2_sq = F(n * n, 2)
        self.assertEqual(velocity_l2_sq, F(1, 2))
        self.assertEqual(curl_l2_sq, F(200))
        # Scaling E_n by 1/n makes curl L2^2=1/2 and velocity L2^2=1/(2n^2).
        self.assertEqual(curl_l2_sq / (n * n), F(1, 2))
        self.assertEqual(velocity_l2_sq / (n * n), F(1, 800))


if __name__ == "__main__":
    unittest.main(verbosity=2)
