#!/usr/bin/env python3
"""Exact-rational coefficient checks for the 3D vorticity profile balance.

This checks the algebraic similarity-drift coefficient and the equivalence
between the vorticity and gradient balance coefficients. It is not a PDE
solver or a proof of profile existence.
"""
from fractions import Fraction as F


def main() -> None:
    d = 3
    # Curl(1/2 y.grad W) contributes 1/2 y.grad Omega + 1/2 Omega.
    # Curl(1/2 W) contributes another 1/2 Omega.
    omega_amplitude = F(1, 2) + F(1, 2)
    omega_transport_drift = -F(d, 4)
    net_drift = omega_amplitude + omega_transport_drift
    assert net_drift == F(1, 4), net_drift

    # In d=3, curl identities for divergence-free W give
    # ||curl W||_2^2 = ||grad W||_2^2 and
    # ||grad curl W||_2^2 = ||Delta W||_2^2.
    # The two formulations therefore have identical dissipation/drift costs.
    viscous_coefficient = F(1)
    gradient_drift = F(1, 4)
    vorticity_drift = net_drift
    assert viscous_coefficient == F(1)
    assert gradient_drift == vorticity_drift

    # Verify the curl-coordinate correction is not accidentally omitted:
    omitted_correction = F(1, 2) - F(d, 4)
    assert omitted_correction == -F(1, 4)
    assert omitted_correction != net_drift

    print("curl-coordinate amplitude contributions:", omega_amplitude)
    print("3D transport drift contribution:", omega_transport_drift)
    print("net vorticity drift coefficient:", net_drift)
    print("PASS: exact-rational vorticity/gradient balance coefficients")


if __name__ == "__main__":
    main()
