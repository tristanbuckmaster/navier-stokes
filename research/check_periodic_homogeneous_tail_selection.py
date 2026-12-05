#!/usr/bin/env python3
"""Exact-rational regression checks for periodic DSS homogeneous-tail selection."""
from fractions import Fraction as F


def drift_coefficient(alpha: F) -> F:
    return (F(1) - alpha) / 2


def potential_degree(alpha: F) -> F:
    return F(1) - alpha


def spherical_harmonic_eigenvalue(degree: F) -> F:
    return degree * (degree + 1)


def weak_remainder_powers(alpha: F) -> tuple[F, F]:
    """Return diffusion and convection powers after leading normalization."""
    leading_power = F(3) - alpha
    diffusion_power = F(3) - alpha - 2
    convection_power = F(3) - 2 * alpha - 1
    return diffusion_power - leading_power, convection_power - leading_power


def normalized_residual_power(
    alpha: F, reciprocal_p: F, annular_norm_power: F
) -> F:
    """Power of R in R^(alpha-3/p) ||residual||_Lp(R K)."""
    return alpha - 3 * reciprocal_p + annular_norm_power


def main() -> None:
    # The profile-PDE drift coefficient vanishes only at the critical alpha=1.
    assert drift_coefficient(F(1)) == 0
    assert drift_coefficient(F(3, 2)) == F(-1, 4)
    assert drift_coefficient(F(2)) == F(-1, 2)

    # After dividing by the leading R^(3-alpha) factor, diffusion
    # is R^-2 and convection is R^(-1-alpha), both vanishing for alpha>0.
    for alpha in (F(1, 4), F(1), F(3, 2), F(2), F(4)):
        assert weak_remainder_powers(alpha) == (F(-2), F(-1) - alpha)

    # A pointwise residual O(r^-beta) has annular L^p norm power 3/p-beta.
    # After the R^(alpha-3/p) normalization, its power is alpha-beta,
    # independently of p.  reciprocal_p=0 represents p=infinity.
    for alpha in (F(1, 4), F(1), F(3, 2), F(2), F(4)):
        for reciprocal_p in (F(1), F(1, 2), F(1, 3), F(0)):
            beta = alpha + F(1, 4)
            annular_power = 3 * reciprocal_p - beta
            assert normalized_residual_power(
                alpha, reciprocal_p, annular_power
            ) == F(-1, 4)
            beta = alpha
            annular_power = 3 * reciprocal_p - beta
            assert normalized_residual_power(
                alpha, reciprocal_p, annular_power
            ) == 0
            beta = alpha - F(1, 4)
            annular_power = 3 * reciprocal_p - beta
            assert normalized_residual_power(
                alpha, reciprocal_p, annular_power
            ) == F(1, 4)

    # At the 3D logarithmic energy endpoint, k=1-alpha=-1/2 and
    # k(k+1)=-1/4, which cannot be an eigenvalue of -Delta_{S^2}.
    alpha = F(3, 2)
    k = potential_degree(alpha)
    assert k == F(-1, 2)
    assert spherical_harmonic_eigenvalue(k) == F(-1, 4)
    assert spherical_harmonic_eigenvalue(k) < 0

    # For 0<alpha<1 and 2<alpha<3, the eigenvalue lies strictly
    # between 0 and the first positive spherical eigenvalue 2; for
    # 1<alpha<2 it is negative.
    for alpha in (
        F(1, 4), F(1, 2), F(3, 4),
        F(5, 4), F(3, 2), F(7, 4),
        F(9, 4), F(5, 2), F(11, 4),
    ):
        k = potential_degree(alpha)
        eigenvalue = spherical_harmonic_eigenvalue(k)
        if alpha < 1 or 2 < alpha < 3:
            assert 0 < eigenvalue < 2, (alpha, eigenvalue)
        else:
            assert eigenvalue < 0, (alpha, eigenvalue)

    # The only decaying harmonic-gradient exponents are alpha=ell+2.
    # The global zero-flux identity removes the ell=0 monopole.
    assert potential_degree(F(2)) == -1
    assert spherical_harmonic_eigenvalue(F(-1)) == 0
    for ell in range(1, 12):
        alpha = F(ell + 2)
        k = potential_degree(alpha)
        assert k == -ell - 1
        assert spherical_harmonic_eigenvalue(k) == ell * (ell + 1)

    # The alpha=1 potential branch is degree zero and yields only a
    # constant scalar potential, hence zero velocity.  The alpha=2
    # monopole has nonzero normalized flux coefficient -1; alpha=3 is
    # the first non-monopole harmonic-gradient exception.
    assert potential_degree(F(1)) == 0
    assert spherical_harmonic_eigenvalue(F(0)) == 0
    assert potential_degree(F(2)) == -1
    assert potential_degree(F(3)) == -2
    assert spherical_harmonic_eigenvalue(F(-2)) == 2

    print("PASS: weak annular rescaling powers")
    print("PASS: approximate-profile residual scaling")
    print("PASS: global zero-flux monopole exclusion")
    print("PASS: exact DSS tail-selection coefficients and harmonic exceptions")


if __name__ == "__main__":
    main()
