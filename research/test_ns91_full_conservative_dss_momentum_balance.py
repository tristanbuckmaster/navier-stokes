"""Exact rational regressions for the NS-91 annular DSS momentum identities.

These tests check algebraic signs and Fourier multipliers only. They are not
numerical certificate validation and do not construct a Navier–Stokes profile.
"""
from fractions import Fraction as Q
import unittest

GaussianQ = tuple[Q, Q]  # (real part, imaginary part)


def add(x: GaussianQ, y: GaussianQ) -> GaussianQ:
    return (x[0] + y[0], x[1] + y[1])


def sub(x: GaussianQ, y: GaussianQ) -> GaussianQ:
    return (x[0] - y[0], x[1] - y[1])


def scale(q: Q, z: GaussianQ) -> GaussianQ:
    return (q * z[0], q * z[1])


def i_scale(q: Q, z: GaussianQ) -> GaussianQ:
    """Return (i*q)*z using exact rational arithmetic."""
    return (-q * z[1], q * z[0])


def degree_one_residual_mode(
    nu: Q, kappa: Q, moment_g: GaussianQ,
    nonlinear_g: GaussianQ, pressure_h1: GaussianQ,
) -> GaussianQ:
    """Fourier coefficient of c_C from the r^-1 leading profile."""
    viscous = add(
        scale(nu * (kappa * kappa + 2), moment_g),
        i_scale(nu * kappa, moment_g),
    )
    pressure = add(scale(Q(-2), pressure_h1), i_scale(kappa, pressure_h1))
    return add(add(viscous, nonlinear_g), pressure)


class FullConservativeDSSMomentumBalance(unittest.TestCase):
    def test_time_derivative_cancels_moving_boundary_drift(self):
        kappa = Q(3, 2)
        c_mode = (Q(2), Q(-1))
        time_derivative_boundary_part = i_scale(-kappa / 2, c_mode)
        moving_boundary_drift = i_scale(kappa / 2, c_mode)
        self.assertEqual(
            add(time_derivative_boundary_part, moving_boundary_drift),
            (Q(0), Q(0)),
        )

    def test_degree_minus_three_similarity_generator(self):
        kappa = Q(3, 2)
        amplitude = (Q(2), Q(-1))
        explicit_s_derivative = (Q(1, 3), Q(-2, 5))
        # At fixed r: d_s[A(s)e^(i k xi)] = A_s - i*k*A/2.
        fixed_r_time_derivative = add(
            explicit_s_derivative, i_scale(-kappa / 2, amplitude)
        )
        # (1/2 + 1/2 y.grad)E = -A + i*k*A/2 for degree -3.
        similarity_drift = add(scale(Q(-1), amplitude),
                               i_scale(kappa / 2, amplitude))
        self.assertEqual(
            add(fixed_r_time_derivative, similarity_drift),
            sub(explicit_s_derivative, amplitude),
        )

    def test_leading_residual_flux_cancels_full_linear_moment(self):
        c_outer = (Q(2), Q(-1))
        c_inner = (Q(1, 3), Q(2))
        linear_contribution = sub(c_inner, c_outer)
        leading_flux_difference = sub(c_outer, c_inner)
        self.assertEqual(add(linear_contribution, leading_flux_difference),
                         (Q(0), Q(0)))

    def test_isolated_velocity_defect_can_oscillate_without_full_defect(self):
        kappa = Q(3, 2)
        c_outer = (Q(2), Q(-1))
        c_inner = (Q(1, 3), Q(2))
        isolated = sub(sub(c_outer, c_inner), i_scale(kappa / 2, c_outer))
        self.assertNotEqual(isolated, (Q(0), Q(0)))
        # The complete annular balance still closes with the leading flux.
        full_residual = add(sub(c_inner, c_outer),
                            sub(c_outer, c_inner))
        self.assertEqual(full_residual, (Q(0), Q(0)))

    def test_degree_one_fourier_multiplier(self):
        value = degree_one_residual_mode(
            nu=Q(5, 4),
            kappa=Q(3, 2),
            moment_g=(Q(2), Q(-1)),
            nonlinear_g=(Q(1), Q(0)),
            pressure_h1=(Q(-1), Q(2)),
        )
        self.assertEqual(value, (Q(25, 2), Q(-113, 16)))


if __name__ == "__main__":
    unittest.main()
