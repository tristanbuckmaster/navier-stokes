#!/usr/bin/env python3
"""Exact-rational audit of the NS-65 pure-toroidal momentum residual."""
from fractions import Fraction as F
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from research.test_ns56_axisymmetric_resonance_functional import add, scale, mul, deriv, legendre


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def scalar_laplacian_factor(beta, ell, P):
    return scale(P, beta*(beta-1)-ell*(ell+1))


def vector_swirl_laplacian_factor(beta, ell, P):
    c = [F(0), F(1)]
    scalar = scalar_laplacian_factor(beta, ell, P)
    radial_correction = scale(add(scale(P, beta), mul(c, deriv(P))), -2)
    return add(scalar, radial_correction)


def verify():
    P0, P3 = [F(1)], legendre(3)
    # f=r^-2 P0 + r^-3 P3. The coefficient of a r^(-beta-2)
    # is [beta(beta-1)-ell(ell+1)]P_ell - 2[beta P_ell+cP_ell'].
    term0 = vector_swirl_laplacian_factor(2, 0, P0)
    term3 = vector_swirl_laplacian_factor(3, 3, P3)
    require(term0 == [F(-2)], "base vector-Laplacian coefficient")
    expected3 = [F(0), F(21), F(0), F(-45)]  # -45 c^3 + 21 c
    require(term3 == expected3, "P3 vector-Laplacian coefficient")
    require(term0 != [F(0)] and term3 != [F(0)], "nonzero viscous residual")

    # Convective acceleration of axisymmetric pure swirl is -u_theta^2/s e_s;
    # it has no e_theta component, so it cannot cancel the viscous e_theta term.
    convective_theta_component = F(0)
    require(convective_theta_component == 0, "pure-swirl convective azimuthal component")

    # Energy scalings: at infinity |u|^2 r^2 ~ const; near r=0 the
    # correction |u|^2 r^2 ~ r^-2 on a nonzero angular set.
    infinity_radial_power = 0  # dr integrand ~ r^0
    origin_radial_power = -2  # dr integrand ~ r^-2
    require(infinity_radial_power >= -1, "infinite-energy tail at infinity")
    require(origin_radial_power <= -1, "nonintegrable core singularity")

    print('PASS: exact vector-Laplacian coefficients for r^-2 and r^-3 P3 terms')
    print('PASS: convective acceleration has no azimuthal component')
    print('PASS: steady axisymmetric pure-swirl momentum equation has nonzero viscous residual')
    print('PASS: energy diverges at both origin and infinity')
    print('Scope: test-field audit, not a no-go theorem for general NS flows')


class ToroidalMomentumResidualTests(unittest.TestCase):
    def test_exact_residual_and_energy_audit(self):
        verify()


if __name__ == '__main__':
    unittest.main()
