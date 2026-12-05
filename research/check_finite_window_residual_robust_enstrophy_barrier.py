#!/usr/bin/env python3
"""Exact-rational regression checks for the finite-window enstrophy barrier.

This checks scalar constants, the residual/endpoint defect normalization,
and rational sample instances of Cauchy/Hölder. It is not a PDE proof or
a validated profile certificate.
"""
from fractions import Fraction as F
from itertools import product


def check_weighted_am_gm() -> int:
    # For nu,c,z > 0:
    # (nu*z + c/z**3)**4 >= 256*nu**3*c/27.
    nus = (F(1, 7), F(1, 2), F(1), F(5, 3), F(4))
    cs = (F(1, 32), F(1, 16), F(1, 8), F(1, 4))
    zs = (F(1, 3), F(1, 2), F(1), F(3, 2), F(3))
    count = 0
    for nu, c, z in product(nus, cs, zs):
        lhs = nu * z + c / z**3
        rhs_fourth = F(256, 27) * nu**3 * c
        assert lhs**4 >= rhs_fourth, (nu, c, z)
        count += 1
    return count


def check_optimizer_equality() -> int:
    # Equality occurs exactly when nu*z**4 = 3*c.
    count = 0
    for c, z in product((F(1, 32), F(1, 8), F(1, 4), F(3, 8)),
                        (F(1, 2), F(1), F(3, 2), F(2))):
        nu = 3 * c / z**4
        lhs = (nu * z + c / z**3)**4
        rhs = F(256, 27) * nu**3 * c
        assert lhs == rhs, (nu, c, z)
        count += 1
    return count


def check_defect_budget() -> int:
    # eta = C/A + |G1-G0|/(2*A**2); the positive coefficient is 1/4-eta.
    cases = (F(0), F(1, 32), F(1, 16), F(1, 8), F(3, 16))
    for eta in cases:
        c = F(1, 4) - eta
        assert c > 0
        assert 4 * c == 1 - 4 * eta
    assert F(1, 4) - F(1, 4) == 0
    assert F(1, 4) - F(5, 16) < 0

    # Verify the normalization after dividing averaged defects by A**2/L.
    for length, area, residual, endpoint in (
        (F(2), F(3), F(1, 4), F(1, 8)),
        (F(5, 3), F(7, 2), F(2, 5), F(3, 7)),
        (F(11, 4), F(9, 5), F(1, 6), F(1, 9)),
    ):
        residual_average = residual * area / length
        endpoint_average = endpoint / (2 * length)
        enstrophy_average = area**2 / length
        normalized = (residual_average + endpoint_average) / enstrophy_average
        expected = residual / area + endpoint / (2 * area**2)
        assert normalized == expected
    return len(cases) + 3


def check_cauchy_and_holder_samples() -> tuple[int, int]:
    vectors = (
        ((F(1), F(2), F(3)), (F(3), F(1), F(2))),
        ((F(1, 2), F(3, 2), F(5, 2)), (F(2), F(1, 3), F(4, 5))),
    )
    for a, b in vectors:
        dot = sum(x * y for x, y in zip(a, b))
        assert dot**2 <= sum(x*x for x in a) * sum(y*y for y in b)

    # Put X_i=a_i**2 and Y_i=b_i**2; fourth powers remove all radicals.
    samples = (
        ((F(1), F(2), F(3)), (F(3), F(1), F(2))),
        ((F(1, 2), F(3, 2), F(5, 2)), (F(2), F(1, 3), F(4, 5))),
        ((F(1, 4), F(1), F(2)), (F(2), F(3, 2), F(1, 3))),
    )
    for a, b in samples:
        n = len(a)
        lhs = sum(x**3 * y**3 for x, y in zip(a, b)) / n
        rhs_fourth = (sum(x**4 for x in a) / n)**3
        rhs_fourth *= (sum(y**4 for y in b) / n)**3
        assert lhs**4 <= rhs_fourth
    return len(vectors), len(samples)


def check_constants() -> None:
    # C_S = 2**(2/3)/(sqrt(3)*pi**(2/3)); hence C_S**6*pi**4=16/27.
    cs_sixth_pi_fourth = F(2**4, 3**3)
    assert cs_sixth_pi_fourth == F(16, 27)
    # C_str = C_S**(3/2)/(3*sqrt(3)); hence C_str**4*pi**4=C_S**6*pi**4/3**6.
    cstr_fourth_pi_fourth = cs_sixth_pi_fourth / 3**6
    assert cstr_fourth_pi_fourth == F(16, 3**9)
    # X_c = C_str**(-1)*(4*nu/3)**(3/4).
    # Thus X_c**4/(pi**4*nu**3) = (3**9/16)*(4/3)**3 = 2916.
    xc_fourth_coefficient = (1 / cstr_fourth_pi_fourth) * F(4, 3)**3
    assert xc_fourth_coefficient == 2916
    assert 3**4 * 6**2 == 2916


def main() -> None:
    amgm = check_weighted_am_gm()
    equalities = check_optimizer_equality()
    budgets = check_defect_budget()
    cauchy, holder = check_cauchy_and_holder_samples()
    check_constants()
    print(f"PASS: {amgm} exact AM-GM cases; {equalities} equality cases;")
    print(f"      {budgets} exact defect-budget cases; {cauchy} Cauchy and {holder} Holder samples.")
    print("LIMIT: algebraic regression only; no PDE or profile certificate.")


if __name__ == "__main__":
    main()
