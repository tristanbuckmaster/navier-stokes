#!/usr/bin/env python3
"""Exact-rational audit of the leading cutoff dilation-flux coefficient."""
from fractions import Fraction as F

def poly_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return out

def poly_integral_unit_interval(coefficients):
    return sum(c / F(i + 1) for i, c in enumerate(coefficients))

def main():
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    transition_mass = poly_integral_unit_interval(poly_mul(chi, chi))
    full_mass = F(1) + transition_mass  # include chi=1 on [0,1]
    dilation_coefficient = -full_mass  # integration by parts; no factor 2
    assert transition_mass == F(181, 462)
    assert full_mass == F(643, 462)
    assert dilation_coefficient == F(-643, 462)
    assert dilation_coefficient != F(-181, 462)  # plateau omitted
    assert dilation_coefficient != F(-181, 231)  # erroneous factor 2
    print(f'transition integral = {transition_mass}')
    print(f'full integral int chi^2 = {full_mass}')
    print(f'int rho*(chi^2)' + "'" + f' = {dilation_coefficient}')
    print('PASS: exact cutoff dilation coefficient')

if __name__ == '__main__': main()
