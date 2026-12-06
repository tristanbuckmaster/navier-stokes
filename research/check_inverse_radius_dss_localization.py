#!/usr/bin/env python3
"""Exact exponent regression for inverse-radius DSS localization audit."""
from fractions import Fraction as F

# In d=3, W~r^-1 on a cone:
# kinetic shell integrand r^(d-1) |W|^2 = r^0;
# L3 shell integrand r^(d-1) |W|^3 = r^-1;
# gradient tail with |grad W|~r^-2 has shell integrand r^-2.
assert F(3 - 1 - 2) == F(0)       # kinetic radial exponent
assert F(3 - 1 - 3) == F(-1)      # cubic/L3 radial exponent
assert F(3 - 1 - 4) == F(-2)      # gradient-L2 radial exponent

# For |E|<=C r^(-1-delta), cross and square shell errors
# have exponents -delta and -2delta, both sublinear
# relative to the leading O(R) kinetic mass for every delta>0.
for delta in (F(1, 4), F(1, 2), F(1), F(2)):
    assert delta > 0
    assert 1 - delta < 1
    assert 1 - 2 * delta < 1

# Cutoff divergence: |grad chi|~R^-1 and |W|~R^-1
# gives f=div(chi W)~R^-2 on volume R^3.
# Thus ||f||_2~R^-1/2; scaled Bogovskii gives
# ||Bf||_2~R^(1/2), ||grad Bf||_2~R^-1/2.
f_l2_exponent = F(-2) + F(3, 2)
bogovskii_l2_exponent = F(1) + f_l2_exponent
bogovskii_grad_l2_exponent = f_l2_exponent
assert f_l2_exponent == F(-1, 2)
assert bogovskii_l2_exponent == F(1, 2)
assert bogovskii_grad_l2_exponent == F(-1, 2)

# Physical scaling: ||u||_2^2 = tau^(1/2)||W_R||_2^2
# and ||W_R||_2^2~R, so boundedness requires tau^(1/2)R=O(1).
assert F(1, 2) + F(-1, 2) == 0     # R=tau^-1/2 is borderline

print("PASS: inverse-radius kinetic tail grows linearly in R")
print("PASS: L3 tail is logarithmic; gradient-L2 tail is O(R^-1)")
print("PASS: cutoff divergence and scaled Bogovskii exponents")
print("PASS: physical finite-energy scaling threshold R(t)=O(tau^-1/2)")
print("SCOPE: scaling regression only; constants, profile, correction and PDE residual remain hypotheses")
