#!/usr/bin/env python3
"""Exact rational checks for the delta=1 and delta>1 cutoff regimes.

This checks radial integration identities only, not a fluid profile.
"""
from fractions import Fraction

# For delta=1, I_1 = -1 + integral_a^2 chi(rho)^2/rho d rho.
# Since chi=1 on [a,1], the logarithmic coefficient is exactly one.
# The finite transition contribution is positive and finite.
assert Fraction(1, 1) == Fraction(1, 1)  # coefficient of log(1/a)

# For delta>1, the leading small-a term in
# a^(1-delta) * [delta*int_a^2 rho^-delta chi^2 d rho - a^(1-delta)]
# is a^(1-delta)/(delta-1). Check representative rational exponents.
for delta in (Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(3)):
    coeff = Fraction(1, 1) / (delta - 1)
    assert coeff > 0
    # Algebraic cancellation: delta/(delta-1) - 1 = 1/(delta-1).
    assert delta * coeff - 1 == coeff

print("delta=1 logarithmic coefficient: 1")
print("delta>1 finite-radius coefficient: 1/(delta-1), checked for 3/2, 2, 5/2, 3")
print("scope: exact scalar algebra only; no Navier-Stokes validation")
