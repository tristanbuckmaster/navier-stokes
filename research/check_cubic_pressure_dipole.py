#!/usr/bin/env python3
"""Exact-rational checks for cubic-order pressure-dipole matching.

The tests verify angular identities on explicit homogeneous divergence-free
fields. They do not solve the profile PDE or certify a blow-up solution.
"""
from fractions import Fraction as F


def add(a: list[F], b: list[F]) -> list[F]:
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out


def scale(a: list[F], c: F) -> list[F]:
    return [c * x for x in a]


def mul(a: list[F], b: list[F]) -> list[F]:
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def deriv(a: list[F]) -> list[F]:
    if len(a) == 1:
        return [F(0)]
    return [F(i) * a[i] for i in range(1, len(a))]


def integ(a: list[F], lo: F = F(-1), hi: F = F(1)) -> F:
    return sum(
        c * (hi ** (i + 1) - lo ** (i + 1)) / F(i + 1)
        for i, c in enumerate(a)
    )


def equal_poly(a: list[F], b: list[F]) -> bool:
    return add(a, scale(b, F(-1))) == [F(0)] * max(1, len(add(a, scale(b, F(-1)))))


def mixed_mode_pressure_dipole() -> None:
    # z=cos(theta), A_r=f(z), A_T=H(z)*(e_z-z*theta).
    # f=z+P_2(z), H=(1+z)/2 gives div_S A_T=-A_r exactly.
    z = [F(0), F(1)]
    one_minus_z2 = [F(1), F(0), F(-1)]
    f = [F(-1, 2), F(1), F(3, 2)]
    h = [F(1, 2), F(1, 2)]
    fp, hp = deriv(f), deriv(h)

    div_at = add(
        mul(one_minus_z2, hp),
        scale(mul(z, h), F(-2)),
    )
    assert equal_poly(div_at, scale(f, F(-1)))

    at2 = mul(mul(h, h), one_minus_z2)
    mass = add(mul(f, f), at2)
    b_r = add(
        mul(mul(h, fp), one_minus_z2),
        scale(mass, F(-1)),
    )
    a_z = add(mul(z, f), mul(h, one_minus_z2))

    # B_r=A_T.grad_S(A_r)-|A|^2 and
    # 4*pi*b = integral(theta*B_r - A*A_r).
    b_from_boundary = F(1, 2) * integ(
        add(mul(z, b_r), scale(mul(a_z, f), F(-1)))
    )
    # Equivalent divergence-free simplification:
    # 4*pi*b = -integral(2*A_r*A_T + theta*|A|^2).
    b_from_A = -F(1, 2) * integ(
        add(scale(mul(mul(f, h), one_minus_z2), F(2)), mul(z, mass))
    )
    assert b_from_boundary == b_from_A == F(-1, 3)
    angular_energy = integ(mass)
    assert angular_energy == F(22, 15)
    assert abs(b_from_A) <= angular_energy

    # B_theta=g*d_theta(g), g=-H*sin(theta), so
    # div_S B_T = d_z[H(1-z^2)(H'(1-z^2)-Hz)].
    pressure_flux = mul(
        mul(h, one_minus_z2),
        add(mul(hp, one_minus_z2), scale(mul(h, z), F(-1))),
    )
    div_b_t = deriv(pressure_flux)
    g_a = add(scale(b_r, F(-1)), div_b_t)
    # The degree-one projection of G_A vanishes.
    assert integ(mul(z, g_a)) == 0

    # Solve -(Delta_S+2)Q=G_A in Legendre modes. The l=1 coefficient
    # is supplied by the global pressure moment b_z=-1/3.
    p0 = [F(1)]
    p1 = z
    p2 = [F(-1, 2), F(0), F(3, 2)]
    p3 = [F(0), F(-3, 2), F(0), F(5, 2)]
    p4 = [F(3, 8), F(0), F(-15, 4), F(0), F(35, 8)]
    q = add(
        add(scale(p0, F(-1, 10)), scale(p1, F(-1, 3))),
        add(
            scale(p2, F(5, 14)),
            add(scale(p3, F(3, 10)), scale(p4, F(8, 105))),
        ),
    )
    lap_q = add(
        mul(one_minus_z2, deriv(deriv(q))),
        scale(mul(z, deriv(q)), F(-2)),
    )
    pressure_operator = scale(add(lap_q, scale(q, F(2))), F(-1))
    assert equal_poly(pressure_operator, g_a)

    # Exact angular-gradient norm for A=f*theta+H*grad_S(z):
    # |grad_S A|^2=alpha^2(1-z^2)+2*beta^2
    #               +2*beta*gamma*(1-z^2)+gamma^2*(1-z^2)^2.
    alpha = add(fp, scale(h, F(-1)))
    beta = add(f, scale(mul(h, z), F(-1)))
    gamma = hp
    grad_norm = add(
        add(
            mul(mul(alpha, alpha), one_minus_z2),
            scale(mul(beta, beta), F(2)),
        ),
        add(
            scale(mul(mul(beta, gamma), one_minus_z2), F(2)),
            mul(mul(gamma, gamma), mul(one_minus_z2, one_minus_z2)),
        ),
    )
    grad_integral = integ(grad_norm)
    flux_integral = integ(mul(add(scale(mass, F(1, 2)), q), f))
    assert grad_integral == F(8, 3)
    assert flux_integral == F(131, 315)

    # c2(lambda)/(2*pi)=lambda^2*grad_integral-lambda^3*flux_integral.
    c2_at_one = grad_integral - flux_integral
    c2_at_seven = F(49) * grad_integral - F(343) * flux_integral
    lambda_critical = F(840, 131)
    c2_at_critical = (
        lambda_critical**2 * grad_integral
        - lambda_critical**3 * flux_integral
    )
    assert c2_at_one == F(709, 315)
    assert c2_at_seven == F(-3773, 315)
    assert c2_at_critical == 0

    print("mixed-mode divergence-free condition: PASS")
    print("automatic l=1 pressure compatibility: PASS")
    print("global pressure dipole matching: PASS (b_z=-1/3)")
    print("angular-energy dipole bound: PASS")
    print("mixed-mode angular pressure equation: PASS")
    print("mixed-mode c2 sign change: PASS (lambda=1 positive, lambda=7 negative)")


def odd_parity_zero_dipole_sign_change() -> None:
    # A_r=P_2(z), A_T=(z/2)*(e_z-z*theta). This field is odd under
    # theta -> -theta, so its global pressure dipole vanishes.
    z = [F(0), F(1)]
    one_minus_z2 = [F(1), F(0), F(-1)]
    p0 = [F(1)]
    p2 = [F(-1, 2), F(0), F(3, 2)]
    p4 = [F(3, 8), F(0), F(-15, 4), F(0), F(35, 8)]
    f = p2
    h = [F(0), F(1, 2)]
    fp, hp = deriv(f), deriv(h)

    div_at = add(
        mul(one_minus_z2, hp),
        scale(mul(z, h), F(-2)),
    )
    assert equal_poly(div_at, scale(f, F(-1)))

    at2 = mul(mul(h, h), one_minus_z2)
    mass = add(mul(f, f), at2)
    b_r = add(
        mul(mul(h, fp), one_minus_z2),
        scale(mass, F(-1)),
    )
    b_z = -F(1, 2) * integ(
        add(scale(mul(mul(f, h), one_minus_z2), F(2)), mul(z, mass))
    )
    assert b_z == 0

    pressure_flux = mul(
        mul(h, one_minus_z2),
        add(mul(hp, one_minus_z2), scale(mul(h, z), F(-1))),
    )
    g_a = add(scale(b_r, F(-1)), deriv(pressure_flux))
    assert integ(mul(z, g_a)) == 0

    q = add(
        scale(p0, F(-1, 60)),
        add(scale(p2, F(1, 42)), scale(p4, F(8, 105))),
    )
    lap_q = add(
        mul(one_minus_z2, deriv(deriv(q))),
        scale(mul(z, deriv(q)), F(-2)),
    )
    pressure_operator = scale(add(lap_q, scale(q, F(2))), F(-1))
    assert equal_poly(pressure_operator, g_a)

    alpha = add(fp, scale(h, F(-1)))
    beta = add(f, scale(mul(h, z), F(-1)))
    gamma = hp
    grad_norm = add(
        add(
            mul(mul(alpha, alpha), one_minus_z2),
            scale(mul(beta, beta), F(2)),
        ),
        add(
            scale(mul(mul(beta, gamma), one_minus_z2), F(2)),
            mul(mul(gamma, gamma), mul(one_minus_z2, one_minus_z2)),
        ),
    )
    grad_integral = integ(grad_norm)
    flux_integral = integ(mul(add(scale(mass, F(1, 2)), q), f))
    assert grad_integral == F(2)
    assert flux_integral == F(1, 14)

    c2_at_one = grad_integral - flux_integral
    c2_at_29 = F(29**2) * grad_integral - F(29**3) * flux_integral
    c2_at_28 = F(28**2) * grad_integral - F(28**3) * flux_integral
    assert c2_at_one == F(27, 14)
    assert c2_at_29 == F(-841, 14)
    assert c2_at_28 == 0

    print("odd-parity zero-dipole pressure equation: PASS")
    print("odd-parity c2 sign change: PASS (lambda=1 positive, lambda=29 negative)")


def pure_swirl_pressure_and_mass() -> None:
    # A=e_z x theta: A_r=0, |A|^2=1-z^2, G_A=1-z^2.
    z = [F(0), F(1)]
    one_minus_z2 = [F(1), F(0), F(-1)]
    p2 = [F(-1, 2), F(0), F(3, 2)]
    q = add([F(-1, 3)], scale(p2, F(-1, 6)))
    q_prime, q_second = deriv(q), deriv(deriv(q))
    lap_q = add(
        mul(one_minus_z2, q_second),
        scale(mul(z, q_prime), F(-2)),
    )
    minus_lap_plus_two_q = scale(add(lap_q, scale(q, F(2))), F(-1))
    assert minus_lap_plus_two_q == one_minus_z2

    # b=0 by antipodal symmetry. For this field |grad_S A|^2=1+z^2,
    # so c_2/(4*pi)=(1/2)*integral_{-1}^1(1+z^2)dz=4/3.
    b_z = -F(1, 2) * integ(mul(z, one_minus_z2))
    assert b_z == 0
    normalized_c2 = F(1, 2) * integ([F(1), F(0), F(1)])
    assert normalized_c2 == F(4, 3)

    print("pure-swirl angular pressure equation: PASS")
    print("pure-swirl pressure dipole symmetry: PASS")
    print("pure-swirl radial-mass coefficient: PASS (c2/(4*pi)=4/3)")


def main() -> None:
    mixed_mode_pressure_dipole()
    odd_parity_zero_dipole_sign_change()
    pure_swirl_pressure_and_mass()
    print("PASS: all exact-rational cubic pressure-dipole checks")


if __name__ == "__main__":
    main()
