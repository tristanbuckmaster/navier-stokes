#!/usr/bin/env python3
"""Exact-rational regression for the DSS critical-vorticity transfer algebra.

This checks radial-tail constants, a conservative rational core radius,
Hodge/triangle-inequality constants, physical scaling exponents, and the
critical vorticity norm identity. It does not verify any PDE estimate,
profile, stability theorem, numerical certificate, or interval computation.
"""

from fractions import Fraction as F


def radial_tail_integral(radius: F) -> F:
    """Exact integral int_R^infty r^2/(1+r)^4 dr."""
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    z = 1 + radius
    return F(1, z) - F(1, z * z) + F(1, 3 * z * z * z)


def conservative_radius(c_decay: F, m_floor: F) -> F:
    """Use pi < 22/7 to make the tail at most m_floor^2/4."""
    if c_decay <= 0 or m_floor <= 0:
        raise ValueError("profile constants must be positive")
    return max(F(1), F(704, 7) * c_decay * c_decay / (m_floor * m_floor))


def check_radial_tail() -> None:
    for radius in (F(1), F(3, 2), F(2), F(7), F(25), F(100)):
        exact = radial_tail_integral(radius)
        assert exact > 0
        assert exact <= F(1, radius)


def check_core_radius_and_hodge_floor() -> None:
    cases = (
        (F(1, 100), F(1)),       # radius clipped at one
        (F(1), F(1)),            # large-radius branch
        (F(7, 3), F(2, 5)),
        (F(1, 5), F(3, 2)),
        (F(11, 4), F(1, 7)),
        (F(13, 9), F(5, 3)),
    )
    pi_upper = F(22, 7)
    for c_decay, m_floor in cases:
        radius = conservative_radius(c_decay, m_floor)
        assert radius >= 1
        tail_from_exact_integral = (
            8 * pi_upper * c_decay * c_decay * radial_tail_integral(radius)
        )
        tail_from_coarse_bound = 8 * pi_upper * c_decay * c_decay / radius
        assert tail_from_exact_integral <= tail_from_coarse_bound
        assert tail_from_coarse_bound <= m_floor * m_floor / 4
        assert m_floor * m_floor - tail_from_coarse_bound >= (
            3 * m_floor * m_floor / 4
        )


def check_transfer_threshold() -> None:
    # |curl E|_2^2 <= 2 |grad E|_2^2.
    # If |grad E|_2^2 <= 3 m^2/32, then |curl E|_2 <= sqrt(3)m/4.
    for m_floor in (F(1, 7), F(1), F(3, 2), F(11, 4)):
        epsilon_squared = 3 * m_floor * m_floor / 32
        curl_error_squared = 2 * epsilon_squared
        assert curl_error_squared == 3 * m_floor * m_floor / 16
        # The profile core norm is >= sqrt(3)m/2; subtracting the
        # error sqrt(3)m/4 leaves sqrt(3)m/4.
        assert (3 * m_floor * m_floor / 4) == 4 * (
            3 * m_floor * m_floor / 16
        )


def check_physical_scaling() -> None:
    # omega = tau^-1 Omega and dx = tau^(3/2) dy in dimension three.
    l2_exponent = F(-1) + F(3, 4)
    assert l2_exponent == F(-1, 4)
    # A ball of fixed similarity radius has physical volume ~ tau^(3/2).
    volume_exponent = F(3, 2)
    assert volume_exponent / 2 == F(3, 4)
    # L^infinity lower-bound exponent: -1/4 - 3/4 = -1.
    assert l2_exponent - volume_exponent / 2 == F(-1)


def check_critical_vorticity_line() -> None:
    for q in (F(2), F(5, 2), F(3), F(4), F(8), F(17, 2), F(20)):
        p = 2 * q / (2 * q - 3)
        assert 2 / p + 3 / q == 2
        assert p * (1 - F(3, 2) / q) == 1

    # q = infinity is represented by 1/q = 0 and p = 1.
    inverse_q = F(0)
    p_infinity = F(1)
    assert 2 / p_infinity + 3 * inverse_q == 2
    assert p_infinity * (1 - F(3, 2) * inverse_q) == 1

    # Squared lower-bound coefficient for q=infinity using pi < 22/7:
    # (3m/(8 sqrt(pi) R^(3/2)))^2 > (63/1408) m^2/R^3.
    assert F(9, 64) / F(22, 7) == F(63, 1408)


def main() -> None:
    check_radial_tail()
    check_core_radius_and_hodge_floor()
    check_transfer_threshold()
    check_physical_scaling()
    check_critical_vorticity_line()
    print(
        "PASS: exact radial tail, rational core radius, Hodge transfer "
        "constants, physical scaling, and critical vorticity exponents"
    )


if __name__ == "__main__":
    main()
