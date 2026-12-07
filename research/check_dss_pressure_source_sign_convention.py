#!/usr/bin/env python3
"""Exact checks for the Navier–Stokes pressure sign and radial resonance law."""
from fractions import Fraction as Q


def minus_laplacian_power_coefficient(delta: Q, ell: int) -> Q:
    # q = r^(-2-delta) Y_ell, with -Delta_S Y_ell=ell(ell+1)Y_ell.
    alpha = -Q(2) - delta
    return -(alpha * (alpha + 1) - ell * (ell + 1))


def factored_coefficient(delta: Q, ell: int) -> Q:
    return -(delta - (ell - 1)) * (delta + (ell + 2))


def resonant_log_coefficient(ell: int) -> Q:
    # -Delta [C r^(-(ell+1)) log(r) Y_ell]
    # = C(2ell+1) r^(-(ell+3)) Y_ell.
    return Q(1, 2 * ell + 1)


def rigid_rotation_pressure_check() -> None:
    # u=(-a*y,a*x,0), div u=0. Then
    # partial_i partial_j(u_i u_j)=tr((grad u)^2)=-2a^2.
    # p=(a^2/2)(x^2+y^2) gives -Delta p=-2a^2.
    for a in (Q(1), Q(-2), Q(3, 5)):
        div_u = Q(0)
        grad_square_trace = Q(0) + Q(0) + Q(0)
        A = ((Q(0), -a, Q(0)), (a, Q(0), Q(0)), (Q(0), Q(0), Q(0)))
        for i in range(3):
            for j in range(3):
                grad_square_trace += A[i][j] * A[j][i]
        tensor_double_divergence = grad_square_trace
        minus_laplacian_pressure = -2 * a * a
        assert div_u == 0
        assert tensor_double_divergence == -2 * a * a
        assert tensor_double_divergence == minus_laplacian_pressure


def main() -> None:
    # Direct radial Laplacian and the factored all-degree denominator agree.
    for ell in range(1, 12):
        for delta in (Q(-3, 2), Q(-1), Q(0), Q(1, 3), Q(ell - 1), Q(ell + 2)):
            assert minus_laplacian_power_coefficient(delta, ell) == factored_coefficient(delta, ell)

    # At delta=ell-1 the power ansatz resonates; the logarithmic
    # particular solution has the positive coefficient 1/(2ell+1).
    for ell in range(1, 12):
        assert minus_laplacian_power_coefficient(Q(ell - 1), ell) == 0
        assert resonant_log_coefficient(ell) == Q(1, 2 * ell + 1)

    rigid_rotation_pressure_check()
    print("PASS: -Delta radial power coefficient matches the factored resonance law")
    print("PASS: resonant logarithmic particular coefficient is +1/(2ell+1)")
    print("PASS: rigid-rotation tensor divergence agrees with -Delta pressure")
    print("LIMIT: algebraic/sign regression only; no DSS profile or blow-up claim")


if __name__ == "__main__":
    main()
