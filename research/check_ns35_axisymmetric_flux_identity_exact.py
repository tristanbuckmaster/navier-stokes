#!/usr/bin/env python3
"""Independent exact-rational axisymmetric audit of the l=1 pressure dipole identity.

For B=b(mu) grad_S(mu), div_S B=(1-mu^2)b'-2mu*b and A=-div_S B.
This checks the vector-flux expression, the reduced leading-tail formula,
and the vanishing angular mean of the leading convective vector for several
rational polynomial b. It is an algebraic regression, not a PDE profile.
"""
from fractions import Fraction as F


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else F(0)) +
                 (b[i] if i < len(b) else F(0)) for i in range(n)])


def scale(a, c):
    return trim([x * c for x in a])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def deriv(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def integ_minus1_1(a):
    total = F(0)
    for i, c in enumerate(a):
        if i % 2 == 0:
            total += c * F(2, i + 1)
    return total


ONE = [F(1)]
MU = [F(0), F(1)]
MU2 = mul(MU, MU)
ONE_MINUS_MU2 = [F(1), F(0), F(-1)]


def check(b):
    # Solenoidal leading tail V=A*omega+B.
    A = add(scale(mul(ONE_MINUS_MU2, deriv(b)), F(-1)),
            scale(mul(MU, b), F(2)))
    B2 = mul(mul(b, b), ONE_MINUS_MU2)
    Bz = mul(b, ONE_MINUS_MU2)
    B_dot_grad_A = mul(mul(b, ONE_MINUS_MU2), deriv(A))
    Cr = add(add(scale(mul(A, A), F(-1)), B_dot_grad_A),
             scale(B2, F(-1)))
    Vz = add(mul(A, MU), Bz)

    # z-component of integral (C_r*omega + nabla^S_B B).
    # For B=b grad_S(mu), nabla^S_B B =
    # [b(1-mu^2)b' - mu*b^2] grad_S(mu).
    ct_coeff = add(mul(mul(b, ONE_MINUS_MU2), deriv(b)),
                   scale(mul(MU, mul(b, b)), F(-1)))
    ct_z = mul(ct_coeff, ONE_MINUS_MU2)
    c_mean = integ_minus1_1(add(mul(MU, Cr), ct_z))

    # z-component of the exact boundary-flux moment.
    m_boundary = integ_minus1_1(add(mul(MU, Cr),
                                    scale(mul(A, Vz), F(-1))))

    # z-component of the reduced leading-tail expression.
    m_tail = -integ_minus1_1(add(
        mul(MU, add(mul(A, A), B2)),
        scale(mul(A, Bz), F(2))))

    if c_mean != 0:
        raise AssertionError(f"leading convective vector mean != 0: {c_mean}")
    if m_boundary != m_tail:
        raise AssertionError(f"dipole mismatch: {m_boundary} != {m_tail}")
    return c_mean, m_boundary, m_tail


def main():
    profiles = [
        [F(1)],
        [F(0), F(1)],
        [F(1), F(1)],
        [F(1), F(0), F(1)],
        [F(2, 3), F(-1, 2), F(3, 5)],
        [F(-2), F(1, 3), F(0), F(1, 4)],
        [F(1, 7), F(-2, 5), F(3, 8), F(-1, 6), F(1, 9)],
    ]
    nonzero = 0
    for i, b in enumerate(profiles):
        cm, mb, mt = check(b)
        nonzero += (mb != 0)
        print(f"profile={i} b={b} convective_mean={cm} M_boundary={mb} M_tail={mt}")
    if nonzero == 0:
        raise AssertionError("test family failed to exercise a nonzero dipole")
    print(f"PASS: {len(profiles)} exact polynomial profiles; "
          f"{nonzero} nonzero dipoles; convective mean and dipole identities agree")


if __name__ == "__main__":
    main()
