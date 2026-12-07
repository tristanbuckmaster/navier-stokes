#!/usr/bin/env python3
"""Exact-rational checks for the beta=3/2 closed-form detector radius."""
from fractions import Fraction as Q


def main():
    # For beta=3/2, E(R)=a*sqrt(R)+(b+C)/sqrt(R).
    # Set x=sqrt(R), so E(x^2)=a*x+(b+C)/x.
    # The derivative vanishes at x^2=(b+C)/a.
    a, b, c = Q(2), Q(3), Q(1)
    r_star = (b + c) / a
    assert r_star == Q(2)
    assert a * r_star == b + c

    # Verify the squared optimum exactly, without irrational arithmetic:
    # E(R*)^2 = [a*R* + b+C]^2 / R* = 4*a*(b+C).
    error_sq = (a * r_star + b + c) ** 2 / r_star
    assert error_sq == 4 * a * (b + c)

    # Including the profile-tail remainder strictly shifts the optimum
    # above the two-term balance R=b/a whenever C>0.
    assert r_star > b / a

    print("PASS: beta=3/2 exact detector-radius and error-minimum identities")


if __name__ == "__main__":
    main()
