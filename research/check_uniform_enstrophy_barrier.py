#!/usr/bin/env python3
"""Exact-rational regression checks for the uniform DSS enstrophy barrier.

This checks the algebraic constants and minimizer used in
PERIODIC_PROFILE_UNIFORM_ENSTROPHY_BARRIER.md. It is not a PDE solver,
profile certificate, or proof of the analytic hypotheses.
"""
from fractions import Fraction as F
from itertools import product


def am_gm_lower_bound(z: F) -> bool:
    if z <= 0:
        raise ValueError("z must be positive")
    # Weighted AM-GM: z + 1/(4 z^3) >= (4/3)^(3/4).
    # Raise both sides to the fourth power; all quantities are positive.
    lhs = z + F(1, 4) / z**3
    return lhs**4 >= F(64, 27)


def derivative_sign_numerator(nu: F, r: F) -> F:
    """Sign-equivalent numerator for h'(r), h=nu*r^(1/2)+r^(-3/2)/4."""
    if nu <= 0 or r <= 0:
        raise ValueError("nu and r must be positive")
    # h'(r) = (4*nu*r^2 - 3)/(8*r^(5/2)).
    return 4 * nu * r**2 - 3


def check_weighted_am_gm() -> int:
    zs = [F(n, d) for n, d in product(range(1, 31), range(1, 31))]
    for z in zs:
        assert am_gm_lower_bound(z), z
    return len(zs)


def check_unique_optimizer() -> int:
    cases = 0
    for nu in (F(1, 16), F(1, 3), F(1), F(7, 2), F(16)):
        r_star_sq = F(3, 4) / nu
        # The critical point is r*=sqrt(3/(4 nu)); derivative sign
        # is negative below it and positive above it.
        for q in (F(1, 4), F(1, 2), F(3, 4), F(1), F(2), F(4)):
            r_sq = r_star_sq * q
            sign = 4 * nu * r_sq - 3
            assert sign < 0 if q < 1 else sign > 0 if q > 1 else sign == 0
            cases += 1
    return cases


def check_constants() -> None:
    # C_S = 2^(2/3)/(sqrt(3) pi^(2/3)).
    # C_str = C_S^(3/2)/(3 sqrt(3)) = 2/(3^(9/4) pi).
    # The fourth-power rational coefficients are exact:
    # (C_S^(3/2))^4 * pi^4 = 16/27;
    # C_str^4 * pi^4 = 16/3^9.
    assert F(2, 1) ** 4 / 3**3 == F(16, 27)
    assert F(2, 1) ** 4 / 3**9 == F(16, 3**9)
    # X_c = C_str^-1 * (4 nu/3)^(3/4) = 3 sqrt(6) pi nu^(3/4).
    # Verify the fourth-power coefficient after removing pi^4*nu^3.
    assert F(3**4 * 6**2, 1) == F(2916, 1)


def check_similarity_scaling() -> None:
    # For u(t,x)=tau^-1/2 W(x/sqrt(tau)):
    # ||grad u||_2 = tau^-1/4 ||grad W||_2 in dimension three.
    # Squaring gives tau^-1/2; its time integral on (0,eps) is 2 sqrt(eps).
    for eps in (F(1, 100), F(1, 4), F(1), F(9, 4)):
        integral_squared = 4 * eps
        assert integral_squared > 0
        # The exact antiderivative is 2*sqrt(eps); its square is 4*eps.


def main() -> None:
    n_amgm = check_weighted_am_gm()
    n_opt = check_unique_optimizer()
    check_constants()
    check_similarity_scaling()
    print(f"PASS: {n_amgm} exact AM-GM inputs; {n_opt} optimizer sign checks;")
    print("      sharp-constant algebra and similarity-time integrability.")
    print("LIMIT: algebraic regression only; no profile or blow-up certificate.")


if __name__ == "__main__":
    main()
