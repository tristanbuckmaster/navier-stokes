"""Independent analytic/invariant controls for an exploratory periodic solver."""
import unittest
import numpy as np
from q5_gaussian_evolution_probe import Config, PeriodicProbe


class ProbeTests(unittest.TestCase):
    def test_taylor_green_exact_viscous_rhs_and_step(self):
        p = PeriodicProbe(Config(n=16, length=2*np.pi))
        u = np.array(np.broadcast_arrays(np.sin(p.x)*np.cos(p.y), -np.cos(p.x)*np.sin(p.y), 0*p.z))
        h = p.fft(u)
        np.testing.assert_allclose(p.physical(p.rhs(h)), -2*u, atol=2e-13)
        np.testing.assert_allclose(p.physical(p.rk4(h, 0.001)), np.exp(-0.002)*u, atol=2e-14)

    def test_projection_and_energy_balance(self):
        p = PeriodicProbe(Config(n=16, length=2*np.pi))
        rng = np.random.default_rng(1227)
        h = p.project(p.fft(rng.normal(size=(3,16,16,16))))
        self.assertLess(float(np.max(np.abs(np.sum(p.k*h,axis=0)))), 5e-13)
        u = p.physical(h)
        rhs = p.physical(p.rhs(h))
        laplacian = p.physical(-p.k2*h)
        # Orthogonality of the inviscid rotational term; viscosity supplies all energy loss.
        self.assertLess(abs(float(np.sum(u*(rhs-laplacian)))), 2e-11)

    def test_nonzero_nonlinear_triad_sign(self):
        p = PeriodicProbe(Config(n=16, length=2*np.pi))
        u = np.array(np.broadcast_arrays(np.sin(p.y), np.sin(p.z), np.sin(p.x)))
        advective = np.array(np.broadcast_arrays(np.sin(p.z)*np.cos(p.y),
                            np.sin(p.x)*np.cos(p.z), np.sin(p.y)*np.cos(p.x)))
        h = p.fft(u)
        projected_advection = p.physical(p.project(p.fft(advective)))
        self.assertGreater(float(np.max(np.abs(projected_advection))), 0.5)
        np.testing.assert_allclose(p.physical(p.rhs(h)), -projected_advection-u, atol=2e-13)

    def test_normalized_moment_directional_derivative(self):
        p = PeriodicProbe(Config(n=24))
        h = p.initial()
        u, ut = p.physical(h), p.physical(p.rhs(h))
        d = p.moment(u,ut)
        epsilon = 1e-8
        zero = np.zeros_like(u)
        numerical = (p.moment(u+epsilon*ut,zero)["m"]-p.moment(u-epsilon*ut,zero)["m"])/(2*epsilon)
        self.assertAlmostEqual(d["m_prime"], numerical, delta=1e-4)

    def test_strict_dealiasing_boundary(self):
        p = PeriodicProbe(Config(n=24, length=2*np.pi))
        self.assertFalse(p.mask[8,0,0])
        self.assertTrue(p.mask[7,0,0])
        self.assertFalse(p.mask[0,0,8])

    def test_resource_limits(self):
        for config in (Config(n=256), Config(cfl=1), Config(wall_seconds=601), Config(end_time=1)):
            with self.assertRaises(ValueError):
                config.validate()


if __name__ == "__main__":
    unittest.main()
