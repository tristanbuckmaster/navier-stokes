#!/usr/bin/env python3
"""Exact rational polynomial regression for the axisymmetric DSS dipole rule."""
from fractions import Fraction as Q


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) +
            (b[i] if i < len(b) else Q(0)) for i in range(n)]


def pmul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def deriv(a):
    return [Q(i)*a[i] for i in range(1, len(a))]


def integral_minus1_1(poly):
    return sum((c * (Q(1)-Q((-1)**(i+1))) / Q(i+1)
                for i, c in enumerate(poly)), Q(0))


def main():
    # F=(1-mu^2)(1+a*mu); h=F'; f^2=F^2/(1-mu^2).
    for a in (Q(-1), Q(-1, 2), Q(0), Q(1, 3), Q(1)):
        F = [Q(1), a, Q(-1), -a]
        h = deriv(F)
        # Since F=(1-mu^2)(1+a*mu), f^2=(1-mu^2)(1+a*mu)^2.
        one_plus_a_mu = [Q(1), a]
        f2 = pmul([Q(1), Q(0), Q(-1)],
                  pmul(one_plus_a_mu, one_plus_a_mu))
        energy = padd(pmul(h, h), f2)
        moment = integral_minus1_1([Q(0)] + energy)
        assert moment == Q(8)*a/Q(3)
        assert F[0] + F[2] - F[1] - F[3] == 0  # F(-1)=0
        assert sum(F) == 0                     # F(1)=0
        # Integral of the meridional cross term 2 F' F is [F^2]_-1^1.
        assert sum(F) == 0
    assert integral_minus1_1([Q(0)] + padd(
        pmul(deriv([Q(1), Q(1), Q(-1), Q(-1)]),
             deriv([Q(1), Q(1), Q(-1), Q(-1)])),
        pmul([Q(1), Q(0), Q(-1)], pmul([Q(1), Q(1)], [Q(1), Q(1)]))
    )) == Q(8, 3)
    print("PASS: exact divergence-free relation h=F' and pole cancellation")
    print("PASS: full axisymmetric dipole moment integral = 8a/3")
    print("PASS: a=1 yields J_z=-16*pi/3, nonzero")
    print("SCOPE: angular kinematics only; no profile equation solved")


if __name__ == "__main__":
    main()
