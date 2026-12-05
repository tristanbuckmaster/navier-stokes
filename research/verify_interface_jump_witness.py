#!/usr/bin/env python3
"""Exact-rational check of the compactly supported interface-jump witness.

Take g(s)=(1-s^2)^m on [-1,1] and zero outside, with m>=4. After
extension by zero, g is C^(m-1); the potential A=(0,phi*chi,0) is
C^(m-1), and v=curl(A) is C^(m-2). Thus the least-regular m=4 case
already gives a compactly supported C^2 divergence-free field, enough
for the integration-by-parts identity below. If a C_c^infinity test field
is required, convolve v with a compactly supported smooth mollifier:
divergence-free and compact support are preserved, v_epsilon converges
in C^1, and the positive interface contribution persists. The
distributional Hessian of |z| has surface term 2 delta_{z=0} e_3 tensor e_3.

The weighted identity reduces exactly to
  LHS = 2 (int phi_x^2 dxdy) (J1+J2),
where J1=int |z| chi'(z)^2 dz and J2=int |z| chi(z) chi''(z) dz.
Integration by parts gives J1+J2=chi(0)^2=1.  This script verifies
that cancellation using only fractions and polynomial arithmetic.
It is a regression check for the witness, not a Navier-Stokes blow-up proof.
"""
from fractions import Fraction as Q


def add(a, b):
    out = [Q(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return trim(out)


def scale(a, c):
    return trim([Q(c) * x for x in a])


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def deriv(a):
    return trim([Q(i) * a[i] for i in range(1, len(a))] or [Q(0)])


def integral_0_1(a):
    return sum((c / Q(i + 1) for i, c in enumerate(a)), Q(0))


def integral_even(a):
    """Integral over [-1,1] of an even polynomial."""
    return 2 * integral_0_1(a)


def weighted_even(a):
    """Integral over [-1,1] of |x| times an even polynomial."""
    return 2 * integral_0_1(mul([Q(0), Q(1)], a))


def bump_power(m):
    # Binomial expansion of (1-s^2)^m, coefficients in ascending powers.
    from math import comb
    out = [Q(0)] * (2 * m + 1)
    for k in range(m + 1):
        out[2 * k] = Q((-1) ** k * comb(m, k))
    return trim(out)


def run(m):
    if m < 4:
        raise ValueError("m>=4 gives a C^2 compactly supported velocity witness")
    g = bump_power(m)
    gp = deriv(g)
    gpp = deriv(gp)
    g2 = mul(g, g)
    gp2 = mul(gp, gp)
    g_gpp = mul(g, gpp)

    # phi_x = g'(x)g(y); chi=g(z), chi(0)=1.
    phi_x_sq_integral = integral_even(gp2) * integral_even(g2)
    j1 = weighted_even(gp2)
    j2 = weighted_even(g_gpp)
    lhs = 2 * phi_x_sq_integral * (j1 + j2)
    rhs = 2 * phi_x_sq_integral

    checks = (
        (g[0] == 1, "chi(0)=1"),
        (j1 + j2 == 1, f"J1+J2 for m={m}: {j1}+{j2}"),
        (lhs == rhs, f"weighted identity for m={m}: {lhs} != {rhs}"),
    )
    for passed, message in checks:
        if not passed:
            raise AssertionError(message)
    return {
        "m": m,
        "regularity_of_g": f"C^{m - 1}",
        "regularity_of_potential": f"C^{m - 1}",
        "regularity_of_velocity": f"C^{m - 2}",
        "integral_phi_x_squared": str(phi_x_sq_integral),
        "J1_weighted_chi_prime_squared": str(j1),
        "J2_weighted_chi_chi_second": str(j2),
        "J1_plus_J2": str(j1 + j2),
        "weighted_identity_lhs": str(lhs),
        "interface_term_rhs": str(rhs),
        "exact_match": True,
    }


if __name__ == "__main__":
    for power in (4, 6, 8):
        print(run(power))
