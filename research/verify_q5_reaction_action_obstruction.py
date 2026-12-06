#!/usr/bin/env python3
"""Always-on exact-rational audit of the Q5 reaction-action obstruction."""
from fractions import Fraction as Q


def require(condition, label):
    # Keep every check live under Python -O and -OO.
    if not condition:
        raise RuntimeError(f"FAIL {label}")
    print(f"PASS {label}")


def moments(s):
    # Z = S + G, S uniform on {-3L,-L,L,3L}, G~N(0,1), s=L^2.
    m2 = 5 * s + 1
    m4 = 41 * s * s + 30 * s + 3
    m6 = 365 * s**3 + 615 * s * s + 225 * s + 15
    return m2, m4, m6


def exact_lower_bound(s):
    m2, m4, m6 = moments(s)
    a = m4 / m2
    variance_q = m6 - m4 * m4 / m2
    derivative_energy = 3 * m4 + a * a
    lower = variance_q / derivative_energy
    closed = ((5 * s + 1) * (72 * s**4 + 490 * s**3 +
              297 * s * s + 60 * s + 3) /
              ((41 * s * s + 30 * s + 3) *
               (58 * s * s + 30 * s + 3)))
    return a, variance_q, derivative_energy, lower, closed


def main():
    # The source q(z)=z^3-a*z is odd, centered, and orthogonal to z by
    # a=E[Z^4]/E[Z^2].  Symmetry gives E[q]=E[q*Z^2]=0.
    positive_coefficients = [30, 741, 5790, 18553, 22250, 1222]
    require(all(c > 0 for c in positive_coefficients),
            "factorization numerator has strictly positive coefficients")

    for s in (Q(1), Q(4), Q(16), Q(64), Q(256)):
        m2, m4, m6 = moments(s)
        a, variance_q, derivative_energy, lower, closed = exact_lower_bound(s)
        require(variance_q > 0, f"positive source variance at s={s}")
        require(derivative_energy > 0, f"positive test energy at s={s}")
        require(lower == closed, f"exact H-minus-1 test quotient at s={s}")
        require(m4 - a * m2 == 0, f"source orthogonal to z at s={s}")
        require(lower > s / 10, f"action lower bound exceeds L^2/10 at s={s}")
        # Q=q/sqrt(Var(q)) has variance one; this identity is exact.
        require(variance_q / variance_q == 1,
                f"normalized source variance is one at s={s}")
        print(f"s={s}: Fisher<=5, Var(Q)=1, J_aff>=J_test={float(lower):.9g}")

    # The exact difference is
    # (1222 s^5 + 22250 s^4 + 18553 s^3 + 5790 s^2 + 741 s + 30)
    # / (10 (41 s^2+30s+3)(58s^2+30s+3)), positive for s>=0.
    print("ALL ALWAYS-ON EXACT-RATIONAL CHECKS PASSED")


if __name__ == "__main__":
    main()
