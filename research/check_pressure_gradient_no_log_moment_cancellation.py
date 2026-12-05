#!/usr/bin/env python3
"""Exact-rational decay bookkeeping for the DSS pressure-gradient moment lemma.

This verifies exponents and radial powers only. It does not verify the PDE,
the Riesz-kernel representation, or the smooth-profile hypotheses.
"""
from fractions import Fraction as F


def main() -> None:
    # F = W tensor W, with W=O(r^-1), grad W=O(r^-2),
    # Hessian W=O(r^-3).
    f_decay = F(-2)
    grad_f_decay = F(-3)
    hess_f_decay = F(-4)
    kernel_decay = F(-3)
    grad_kernel_decay = F(-4)

    assert f_decay == -2
    assert grad_f_decay == f_decay - 1
    assert hess_f_decay == grad_f_decay - 1
    assert grad_kernel_decay == kernel_decay - 1

    # Boundary moment: area R^2 times F(R)=O(R^-2) is O(1).
    boundary_moment_power = f_decay + 2
    assert boundary_moment_power == 0

    # Inner constant-kernel term: K(x)=O(r^-3) times bounded moment.
    inner_constant_power = kernel_decay + boundary_moment_power
    assert inner_constant_power == -3

    # Inner kernel difference: grad K=O(r^-4), with radial integral
    # int_0^(r/2) rho^3/(1+rho)^3 d rho <= r/2.
    inner_difference_power = grad_kernel_decay + 1
    assert inner_difference_power == -3

    # Near-x subtraction: grad g=O(r^-4), and
    # int_0^(r/2) |K(z)| |z| dz scales like r^1.
    near_x_power = hess_f_decay + 1
    assert near_x_power == -3

    # Middle annulus: K * g * volume = r^-3 * r^-3 * r^3.
    annulus_power = kernel_decay + grad_f_decay + 3
    assert annulus_power == -3

    # Outer tail: radial integrand is rho^-3 * rho^-3 * rho^2 = rho^-4;
    # integrating from r to infinity contributes r^-3.
    outer_integrand_power = kernel_decay + grad_f_decay + 2
    assert outer_integrand_power == -4
    outer_integral_power = outer_integrand_power + 1
    assert outer_integral_power == -3

    # Local delta term has the same decay as g.
    assert grad_f_decay == -3

    # Naive absolute inner estimate has rho^-1 and hence a logarithm.
    naive_radial_power = grad_f_decay + 2
    assert naive_radial_power == -1

    # The mean-value subtraction inserts one factor rho; its radial
    # integrand rho^3/(1+rho)^3 is bounded by one for rho >= 0.
    for rho in (F(0), F(1, 2), F(1), F(2), F(100)):
        assert rho >= 0
        assert rho**3 <= (1 + rho)**3

    print("PASS: F, grad F, Hessian F decay exponents")
    print("PASS: derivative boundary moment is uniformly O(1)")
    print("PASS: inner constant and kernel-difference terms are O(r^-3)")
    print("PASS: near-x, annulus, outer, and local terms are O(r^-3)")
    print("PASS: naive absolute inner estimate is logarithmic; moment subtraction removes it")


if __name__ == "__main__":
    main()
