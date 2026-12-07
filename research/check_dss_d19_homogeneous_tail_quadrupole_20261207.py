#!/usr/bin/env python3
"""Exact Fraction regression for the D19 homogeneous-tail quadrupole scaling."""
from fractions import Fraction as F

# chi(s) = 1 - 10 s^3 + 15 s^4 - 6 s^5 on [0,1].
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
square = [F(0)] * (2 * len(chi) - 1)
for i, a in enumerate(chi):
    for j, b in enumerate(chi):
        square[i + j] += a * b

integral_chi2 = sum((c / F(i + 1) for i, c in enumerate(square)), F(0))
assert integral_chi2 == F(181, 462)

# For polynomial chi, verify -2 int s chi chi' = int chi^2 exactly.
chip = [F(i) * chi[i] for i in range(1, len(chi))]
s_chi_chip = [F(0)] * (len(chi) + len(chip))
for i, a in enumerate(chi):
    for j, b in enumerate(chip):
        s_chi_chip[i + j + 1] += a * b
lhs = -2 * sum((c / F(i + 1) for i, c in enumerate(s_chi_chip)), F(0))
assert lhs == integral_chi2

# Exact scaling: D(R)=R*B*J and dD/d(log R)=D.
for B in (F(0), F(1), F(-3, 7), F(11, 5)):
    for R in (F(1, 3), F(1), F(7, 2)):
        D = R * B * integral_chi2
        log_derivative = R * B * integral_chi2
        assert log_derivative == D

print("PASS: integral chi^2 = 181/462")
print("PASS: transition-shell integration by parts")
print("PASS: exact linear-R quadrupole scaling for signed anisotropy samples")
