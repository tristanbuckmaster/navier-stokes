#!/usr/bin/env python3
"""Exact rational check for the quintic cutoff coefficient in CUTOFF_PROFILE_ENERGY_IDENTITY.md."""
from fractions import Fraction

# chi(z) = 1 - 10 z^3 + 15 z^4 - 6 z^5 on z in [0, 1].
chi = [1, 0, 0, -10, 15, -6]
square = [sum(chi[i] * chi[k - i] for i in range(len(chi)) if 0 <= k - i < len(chi))
          for k in range(2 * len(chi) - 1)]
transition_integral = sum((Fraction(c, k + 1) for k, c in enumerate(square)), Fraction())
# chi is identically one on [0, 1], then follows the transition polynomial on [1, 2].
integral_chi_squared = Fraction(1) + transition_integral
assert integral_chi_squared == Fraction(643, 462), integral_chi_squared
dilation_coefficient = -integral_chi_squared
assert dilation_coefficient == Fraction(-643, 462), dilation_coefficient
print(f"integral chi^2 = {integral_chi_squared}")
print(f"leading D_R coefficient = {dilation_coefficient} * R * angular_mass")
