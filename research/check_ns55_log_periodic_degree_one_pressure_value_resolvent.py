#!/usr/bin/env python3
"""Exact-rational checks for the NS-54 degree-one pressure value resolvent."""
from fractions import Fraction as F
from math import comb, factorial


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def clean(poly):
    return {key: F(value) for key, value in poly.items() if value}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return clean(out)


def scale(poly, coefficient):
    coefficient = F(coefficient)
    return clean({key: coefficient * value for key, value in poly.items()})


def multiply(left, right):
    out = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, F(0)) + a * b
    return clean(out)


def dx(poly):
    return clean({(i - 1, j): i * value
                  for (i, j), value in poly.items() if i})


def dz(poly):
    return clean({(i, j - 1): j * value
                  for (i, j), value in poly.items() if j})


def zshift(poly, amount=1):
    return clean({(i, j + amount): value
                  for (i, j), value in poly.items()})


def integrate_z(poly):
    """Integrate z from -1 to 1, leaving a polynomial in xi."""
    out = {}
    for (i, j), value in poly.items():
        if j % 2 == 0:
            key = (i, 0)
            out[key] = out.get(key, F(0)) + value * F(2, j + 1)
    return clean(out)


def polynomial_xi(coefficients):
    return clean({(i, 0): F(value)
                  for i, value in enumerate(coefficients) if value})


def future_resolvent(poly):
    """Return integral_0^infinity exp(-3u) poly(xi+u,z) du exactly."""
    out = {}
    for (degree_xi, degree_z), value in poly.items():
        for u_degree in range(degree_xi + 1):
            key = (degree_xi - u_degree, degree_z)
            moment = F(factorial(u_degree), 3 ** (u_degree + 1))
            out[key] = (out.get(key, F(0))
                        + value * comb(degree_xi, u_degree) * moment)
    return clean(out)


def verify_axisymmetric_family(alpha_coeffs, beta_coeffs, gamma_coeffs):
    # rho = alpha(xi) z + beta(xi) P_2(z).
    alpha = polynomial_xi(alpha_coeffs)
    beta = polynomial_xi(beta_coeffs)
    gamma = polynomial_xi(gamma_coeffs)
    one = {(0, 0): F(1)}
    z2 = zshift(one, 2)
    one_minus_z2 = add(one, scale(z2, -1))
    p2 = scale(add(scale(z2, 3), scale(one, -1)), F(1, 2))
    z = zshift(one, 1)

    rho = add(zshift(alpha, 1), multiply(beta, p2))
    # b_theta = H(xi,z) sin(theta), b_phi = gamma(xi) sin(theta).
    H = add(
        scale(add(dx(alpha), alpha), F(-1, 2)),
        scale(zshift(add(dx(beta), beta), 1), F(-1, 2)),
    )
    G = gamma

    # Verify rho_xi + rho + div_S(b) = 0.
    div_b = scale(dz(multiply(one_minus_z2, H)), -1)
    require(not add(dx(rho), rho, div_b),
            "axisymmetric test field is not divergence-free")

    rho2 = multiply(rho, rho)
    b2 = multiply(one_minus_z2, add(multiply(H, H), multiply(G, G)))

    # Radial component f and meridional tangential coefficient K of
    # (W dot grad)W = r^-3 (f e_r + K sin(theta) e_theta + ...).
    f = add(
        multiply(rho, dx(rho)),
        scale(rho2, -1),
        scale(multiply(multiply(H, one_minus_z2), dz(rho)), -1),
        scale(b2, -1),
    )
    K = add(
        multiply(rho, dx(H)),
        scale(multiply(multiply(H, one_minus_z2), dz(H)), -1),
        zshift(add(multiply(H, H), scale(multiply(G, G), -1)), 1),
    )
    div_tangent = scale(dz(multiply(one_minus_z2, K)), -1)
    source = add(dx(f), scale(f, -1), div_tangent)

    # Degree-one source coefficient: (3/2) integral_{-1}^1 z source dz.
    source_l1 = scale(integrate_z(zshift(source, 1)), F(3, 2))

    # Renormalized moment M_z = (3/2) integral z[
    # d_xi(rho^2)-rho^2-|b|^2 ] + 2 rho H(1-z^2) dz.
    moment_integrand = add(
        zshift(add(dx(rho2), scale(rho2, -1), scale(b2, -1)), 1),
        scale(multiply(multiply(rho, H), one_minus_z2), 2),
    )
    moment = scale(integrate_z(moment_integrand), F(3, 2))
    require(source_l1 == dx(moment),
            "degree-one double-stress source is not the moment derivative")

    # Pressure response from the future resolvent of M.
    q_from_moment = future_resolvent(moment)

    # Integrate the derivative of rho^2 by parts to remove all xi-derivatives.
    future_value_integrand = add(
        zshift(scale(rho2, 2), 1),
        zshift(scale(b2, -1), 1),
        scale(multiply(multiply(rho, H), one_minus_z2), 2),
    )
    q_from_values = scale(
        integrate_z(add(
            zshift(scale(rho2, -1), 1),
            future_resolvent(future_value_integrand),
        )),
        F(3, 2),
    )
    require(q_from_moment == q_from_values,
            "derivative-free pressure formula does not match the moment resolvent")

    # Q'' - 3 Q' = -M' exactly.
    pressure_ode_residual = add(
        dx(dx(q_from_values)),
        scale(dx(q_from_values), -3),
        dx(moment),
    )
    require(not pressure_ode_residual,
            "value-only pressure response fails the resonant pressure ODE")


def verify_fourier_resolvent():
    # For every integer frequency n, Q_n=M_n/(3-i n) and
    # (-n^2-3 i n) Q_n = -i n M_n.
    for n in range(-64, 65):
        denominator = 9 + n * n
        inverse = (F(3, denominator), F(n, denominator))  # 1/(3-i n)
        laplace_multiplier = (F(-n * n), F(-3 * n))
        lhs = (
            laplace_multiplier[0] * inverse[0]
            - laplace_multiplier[1] * inverse[1],
            laplace_multiplier[0] * inverse[1]
            + laplace_multiplier[1] * inverse[0],
        )
        require(lhs == (F(0), F(-n)),
                "Fourier pressure multiplier identity failed")
        require(F(1, denominator) <= F(1, 9),
                "future-resolvent multiplier exceeds its 1/3 norm bound")


def main():
    families = (
        ((1, 1, 2), (2, -1, 1), (1, -2, 1)),
        ((0, 1, 0, 1), (1, 0, 1), (2, 1)),
        ((2, -1, 3), (-1, 2), (1, 0, -1)),
        ((1, 0, -2, 3, 1), (3, -2, 1, 5), (0, 1, 0, 2)),
        ((-2, 3, 1), (2, 0, -1, 1), (3, -1, 2)),
    )
    for family in families:
        verify_axisymmetric_family(*family)
    verify_fourier_resolvent()
    print("PASS: five exact-rational divergence-free radial/tangential tail families")
    print("PASS: degree-one double-stress source equals the renormalized moment derivative")
    print("PASS: derivative-free future pressure formula equals the moment resolvent")
    print("PASS: Q'' - 3 Q' = -M' for the exact polynomial test families")
    print("PASS: Fourier pressure multiplier and uniform 1/3 norm bound for n=-64..64")
    print("Scope: conditional local pressure identity; no profile certificate or blow-up proof.")


if __name__ == "__main__":
    main()
