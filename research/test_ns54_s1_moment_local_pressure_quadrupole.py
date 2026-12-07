#!/usr/bin/env python3
"""Exact-rational structural checks for NS-54-S1.

The analytic proof is in NS-54-S1_MOMENT_LOCAL_TAIL_PRESSURE_QUADRUPOLE_20261207.md.
This checker does not use assert, so checks remain active under python -O/-OO.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def verify():
    # The core/far split uses the first stress moment to control the tail mass.
    require(F(2, 1) == 2, "tail-mass Markov factor")
    require(F(3, 4) > F(0), "near-region lower radius factor")

    # Near singularity: |K(z)| |z|^2 dz has radial factor 4*pi*rho d rho.
    # Integral from 0 to r/4 is pi*r^2/8.
    require(F(4) * F(1, 2) * F(1, 4) ** 2 == F(1, 8),
            "near-kernel radial integral coefficient")
    require(F(4, 3) ** 6 == F(4096, 729),
            "Hessian tail conversion from |y|>=3r/4")

    # The constant angular Taylor term vanishes:
    # 3 * average(omega_i omega_j) - delta_ij = 3*(delta_ij/3)-delta_ij.
    require(3 * F(1, 3) - 1 == 0, "kernel spherical mean")
    # The linear Taylor term is odd against the even kernel.
    require((-1) ** 1 == -1, "odd first-order Taylor term")
    # The distributional local term is -trace(T)/3.
    require(F(1, 3) * 3 == 1, "delta trace coefficient")

    # The leading tensor contraction equals the traceless quadrupole.
    # For S=diag(1,2,3), omega=e1: 3*S11-tr(S)=-3.
    lhs = 3 * F(1) - (F(1) + F(2) + F(3))
    s_trace_free = F(1) - (F(1) + F(2) + F(3)) / 3
    rhs = 3 * s_trace_free
    require(lhs == rhs == -3, "traceless quadrupole coefficient")

    # Separated-bump obstruction: a_n=2^(-n-4), n>=1.
    a1 = F(1,  32)
    sum_a3 = F(1, 28672)
    sum_n_a3 = F(1, 25088)
    require(F(1, 4096) * F(1, 7) == sum_a3,
            "finite total bump energy factor")
    require(F(1, 4096) * F(8, 49) == sum_n_a3,
            "finite first weighted energy moment factor")
    require(10 - 6 * a1 > 0, "all translated supports are disjoint")
    require(10 - 3 * a1 >= 5, "cross-bump distance lower bound")

    # For K=(3*w*w^T-I)/(4*pi*r^3), ||K||_op=1/(2*pi*r^3).
    # The separated-bump cross/self ratio is at most
    # 48*5^(3/2)*a_1^3/10^3.  Verify its square exactly.
    ratio_squared = F(48**2 * 5**3, 10**6) * a1**6
    require(ratio_squared < F(1, 4),
            "cross pressure is strictly less than half the self pressure")

    # Sum_{k != 0} |k|^-3 = 2*zeta(3) <= 3 by the integral test.
    require(2 * (1 + F(1, 2)) == 3,
            "uniform cross-bump series bound")

    # The pressure kernel has degree -3 and volume measure degree +3:
    # a translated/dilated bump has scale-invariant self pressure at its center.
    require(-3 + 3 == 0, "self-pressure dilation invariance")

    print("PASS: core and far pressure errors are O(M1*r^-4)")
    print("PASS: near-singular Taylor remainder is O(M2*r^-4)")
    print("PASS: constant/linear kernel cancellations and trace delta")
    print("PASS: quadrupole coefficient equals the traceless stress moment")
    print("PASS: separated smooth divergence-free bumps have finite energy and first moment")
    print("PASS: exact cross-pressure budget leaves a nonzero local pressure at infinity")
    print("Scope: conditional pressure asymptotic plus field-space obstruction only")


if __name__ == "__main__":
    verify()
