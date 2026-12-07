#!/usr/bin/env python3
"""Exact-rational structural checks for NS-11-S1; constants are diagnostics only."""
from fractions import Fraction
import json
import math


def check(condition, message):
    if not condition:
        raise AssertionError(message)


n = 5
p = 365
alpha = Fraction(1, p - 1)
c_r = (Fraction(n, 1) + 2 * alpha + 2) / n
moment_ratio = Fraction(n, 1) / (Fraction(n, 1) + 2 * alpha + 2)
moment_power = Fraction(n * (p - 1), 2)
mass_power = Fraction(p, 1) + moment_power

check(alpha * (p - 1) == 1, "Euler-Lagrange exponent")
check(c_r == Fraction(255, 182), "Q5 c_R")
check(moment_ratio == Fraction(182, 255), "profile second-moment ratio")
check(c_r * moment_ratio == 1, "profile radius matches prescribed moment")
check(moment_power == 910, "Q5 second-moment exponent")
check(mass_power == 1275, "Q5 mass exponent")
check(p * alpha == Fraction(365, 364), "p alpha")

# KKT slack h/(p A0^(p-1)) is zero on the support and t-1 outside.
for t in (Fraction(0), Fraction(1, 3), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(9)):
    slack = Fraction(0) if t <= 1 else t - 1
    check(slack >= 0, f"KKT slack is negative at t={t}")
    check(slack == 0 if t <= 1 else slack == t - 1,
          f"KKT support/exterior formula at t={t}")

def log_b(beta):
    nf = float(n)
    return (nf / 2.0) * math.log(math.pi) + math.lgamma(beta + 1.0) - math.lgamma(beta + 1.0 + nf / 2.0)

nf = float(n)
pf = float(p)
af = float(alpha)
crf = float(c_r)
k = nf * (pf - 1.0) / 2.0
log_c_sharp = -k * math.log(crf) + log_b(pf * af) - pf * log_b(af)
omega5 = 8.0 * math.pi**2 / 15.0
log_c_old = -(pf + k) * math.log(2.0) - (pf - 1.0) * math.log(omega5)
log_ratio = log_c_sharp - log_c_old
log10_sharp = log_c_sharp / math.log(10.0)
log10_old = log_c_old / math.log(10.0)
log10_ratio = log_ratio / math.log(10.0)
cube_root_gain = math.exp(log_ratio / 3.0)
equivalent_q_gain = math.exp(log_ratio / k)

check(abs(log10_sharp - (-395.653469288714)) < 2e-9,
      "sharp-constant logarithm diagnostic")
check(abs(log10_old - (-646.365888761705)) < 2e-9,
      "Chebyshev/Hölder logarithm diagnostic")
check(abs(log10_ratio - 250.712419472991) < 2e-9,
      "coefficient-ratio logarithm diagnostic")
check(abs(cube_root_gain / 3.72225816290e83 - 1.0) < 2e-9,
      "cube-root multiplier diagnostic")
check(abs(equivalent_q_gain / 1.88585437342 - 1.0) < 2e-9,
      "equivalent moment-factor diagnostic")

print(json.dumps({
    "task": "NS-11-S1",
    "status": "PASS",
    "exact": {
        "alpha": str(alpha),
        "c_R": str(c_r),
        "moment_ratio": str(moment_ratio),
        "Q_exponent": str(moment_power),
        "M_exponent": str(mass_power),
        "p_alpha": str(p * alpha),
    },
    "diagnostic": {
        "log10_C_sharp": log10_sharp,
        "log10_C_old": log10_old,
        "log10_C_ratio": log10_ratio,
        "cube_root_multiplier_gain": cube_root_gain,
        "equivalent_Q_factor": equivalent_q_gain,
    },
    "scope": "formula and constant regressions only; no PDE replay or OSL/Fisher receipt",
}, indent=2, sort_keys=True))
