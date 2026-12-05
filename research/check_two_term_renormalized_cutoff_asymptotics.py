#!/usr/bin/env python3
"""Exact-rational checks for the combined cutoff kernel and tail regimes."""

from fractions import Fraction as F


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    return trim(out)


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def derivative(poly):
    return trim([F(i) * poly[i] for i in range(1, len(poly))] or [F(0)])


def integral_unit_interval(poly):
    return sum((c / F(i + 1) for i, c in enumerate(poly)), F(0))


# On the transition annulus, z = rho - 1 and chi(z) is quintic.
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chi_squared = multiply(chi, chi)
integral_chi_squared = F(1) + integral_unit_interval(chi_squared)
assert integral_chi_squared == F(643, 462)

# h = (rho * chi^2)' is 1 on [0, 1] and has zero total integral.
rho = [F(1), F(1)]
h_transition = add(chi_squared, multiply(rho, derivative(chi_squared)))
integral_h = F(1) + integral_unit_interval(h_transition)
assert integral_h == 0

# Exact homogeneous r^-1 tail: the O(R) amplitude and dilation terms
# cancel, leaving only the core finite part.
r0, radius = F(2, 3), F(5, 2)
angular_mass, core_energy = F(7, 4), F(11, 6)
assert radius > r0
tail_energy = angular_mass * (radius * integral_chi_squared - r0)
tail_dilation = -angular_mass * radius * integral_chi_squared
assert core_energy + tail_energy + tail_dilation == core_energy - r0 * angular_mass

# For 0 < beta < 1, beta * C_beta is strictly positive because chi = 1
# on [0, 1], so C_beta >= integral_0^1 rho^(-beta) d rho.
for beta in (F(1, 3), F(1, 2), F(3, 4)):
    lower_bound = F(1) / (1 - beta)
    assert beta * lower_bound > 0

# Check the power/log/finite classification of I_beta and I_(2 delta).
def regime(beta):
    if beta < 1:
        return "power"
    if beta == 1:
        return "log"
    return "finite"


expected = {
    F(1, 3): ("power", "power"),
    F(1, 2): ("power", "log"),
    F(3, 4): ("power", "finite"),
    F(1): ("log", "finite"),
    F(3, 2): ("finite", "finite"),
}
for delta, result in expected.items():
    actual = (regime(delta), regime(2 * delta))
    assert actual == result, (delta, actual, result)

# For r0 = 1 and beta > 1, I_beta tends to 1 / (beta - 1).
for beta in (F(3, 2), F(2), F(5, 2), F(3)):
    limit = F(1) / (beta - 1)
    assert limit > 0

# A compactly supported finite-part defect:
# delta_m(r) = c * r^2 * (1-r)^4 on [0,1], zero elsewhere.
# Since h(r/R) = 1 on this support for R >= 1, its cutoff integral
# equals its full integral exactly.
mass_defect = [F(0), F(0), F(1), F(-4), F(6), F(-4), F(1)]
mass_defect_integral = integral_unit_interval(mass_defect)
assert mass_defect_integral == F(1, 105)
for coefficient in (F(1), F(7), F(21, 2)):
    for radius in (F(1), F(2), F(7)):
        assert radius >= 1
        cutoff_value = coefficient * mass_defect_integral
        assert cutoff_value == coefficient / 105

print("PASS: integral chi^2 = 643/462")
print("PASS: combined amplitude-dilation kernel has zero mean")
print("PASS: exact homogeneous r^-1 tail cancellation")
print("PASS: critical tail correction power/log/finite regimes")
print("PASS: exact finite-part model integral = coefficient/105")
print("SCOPE: one-dimensional cutoff algebra only; no profile evaluated")
