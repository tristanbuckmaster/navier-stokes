#!/usr/bin/env python3
"""Exact-rational regression for the critical-tail Betchov estimate.

Checks the pointwise strain algebra, sharp trace-free matrix inequality,
critical-tail boundary powers, volume integrability, and coefficient arithmetic.
It is a regression aid, not a proof of the Betchov identity.
"""
from fractions import Fraction as F


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def quadratic(v, a):
    return dot(v, [sum((a[i][j] * v[j] for j in range(3)), F(0))
                   for i in range(3)])


def pointwise_strain_algebra() -> None:
    samples = [
        [[F(1), F(2), F(-1)], [F(0), F(-2), F(3)], [F(4), F(-1), F(1)]],
        [[F(2), F(-3), F(1)], [F(5), F(-1), F(2)], [F(-2), F(4), F(-1)]],
        [[F(0), F(1), F(2)], [F(-3), F(1), F(4)], [F(2), F(-5), F(-1)]],
    ]
    for a in samples:
        assert trace(a) == 0
        at = transpose(a)
        s = [[(a[i][j] + a[j][i]) / 2 for j in range(3)]
             for i in range(3)]
        a2 = matmul(a, a)
        lhs = trace(matmul(at, a2))
        s3 = trace(matmul(matmul(s, s), s))
        omega = [a[2][1] - a[1][2],
                 a[0][2] - a[2][0],
                 a[1][0] - a[0][1]]
        rhs = s3 - F(1, 4) * quadratic(omega, s)
        assert lhs == rhs, (lhs, rhs)

        norm_sq = sum((s[i][j] ** 2 for i in range(3) for j in range(3)), F(0))
        assert 6 * s3 * s3 <= norm_sq ** 3


def surface_flux_power(*decays: F) -> F:
    """Power of R for a surface integral over S_R in three dimensions."""
    return F(2) - sum(decays, F(0))


def radial_density_power(*decays: F) -> F:
    """Power of r in r^2 times a product with the supplied decay powers."""
    return F(2) - sum(decays, F(0))


def tail_integral_power(density_power: F) -> F:
    """Power of R for the integral from R to infinity, when density_power < -1."""
    if density_power >= -1:
        raise ValueError("tail is not power-integrable")
    return density_power + 1


def main() -> None:
    pointwise_strain_algebra()
    u, grad_u, hess_u = F(1), F(2), F(3)
    omega, forcing, pressure = F(2), F(3), F(2)

    expected_surface = {
        "advective_gradient": F(-3),
        "curl_pairing": F(-3),
        "vorticity_transport": F(-3),
        "strain_norm_cross": F(-1),
        "profile_amplitude": F(-1),
        "profile_drift": F(-1),
        "pressure_pairing": F(-3),
    }
    actual_surface = {
        "advective_gradient": surface_flux_power(u, grad_u, grad_u),
        "curl_pairing": surface_flux_power(forcing, omega),
        "vorticity_transport": surface_flux_power(u, omega, omega),
        "strain_norm_cross": surface_flux_power(u, grad_u),
        "profile_amplitude": surface_flux_power(u, grad_u),
        "profile_drift": F(3) - 2 * grad_u,
        "pressure_pairing": surface_flux_power(pressure, hess_u),
    }
    assert actual_surface == expected_surface, (actual_surface, expected_surface)
    assert all(power < 0 for power in actual_surface.values())

    cubic_density = radial_density_power(grad_u, grad_u, grad_u)
    stretching_density = radial_density_power(omega, omega, grad_u)
    hessian_density = radial_density_power(hess_u, hess_u)
    assert cubic_density == stretching_density == hessian_density == F(-4)
    assert tail_integral_power(cubic_density) == F(-3)
    assert tail_integral_power(stretching_density) == F(-3)
    assert tail_integral_power(hessian_density) == F(-3)

    # (4/(3 sqrt(6))) * 2^(-3/2) = 1/(3 sqrt(3)),
    # checked after squaring both positive sides.
    lhs_squared = F(4, 3) ** 2 / (F(6) * F(2) ** 3)
    rhs_squared = F(1, 27)
    assert lhs_squared == rhs_squared

    print("PASS: pointwise strain algebra, sharp matrix inequality, "
          "critical-tail powers, and strain coefficient")


if __name__ == "__main__":
    main()
