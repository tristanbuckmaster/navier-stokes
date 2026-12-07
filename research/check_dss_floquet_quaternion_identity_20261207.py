#!/usr/bin/env python3
"""Exact-rational SO(3) verification of the DSS Floquet transverse defect.

Uses rational unit quaternions and Fraction arithmetic only.  No floating-point
trigonometry or tolerance is used in the proof-critical identity.
"""
from fractions import Fraction as F
from itertools import product

Vec = tuple[F, F, F]
Quat = tuple[F, F, F, F]


def rotation(q: Quat) -> tuple[Vec, Vec, Vec]:
    w, x, y, z = q
    assert w*w + x*x + y*y + z*z == 1
    return (
        (1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)),
        (2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)),
        (2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)),
    )


def matvec(m: tuple[Vec, Vec, Vec], v: Vec) -> Vec:
    return tuple(sum(m[i][j]*v[j] for j in range(3)) for i in range(3))  # type: ignore


def norm2(v: Vec) -> F:
    return sum(x*x for x in v)


def dot(a: Vec, b: Vec) -> F:
    return sum(x*y for x, y in zip(a, b))


def check(q: Quat, f: Vec) -> None:
    w, x, y, z = q
    v = (x, y, z)
    lhs_vec = tuple(a-b for a, b in zip(matvec(rotation(q), f), f))
    lhs = norm2(lhs_vec)  # |(Q-I)f|^2
    s2 = norm2(v)         # sin(theta/2)^2
    rhs = 4 * (s2*norm2(f) - dot(v, f)**2)
    assert lhs == rhs, (q, f, lhs, rhs)

    # The rotation-axis component is annihilated exactly.
    if s2:
        axis_multiple = tuple(3*component for component in v)
        assert norm2(tuple(a-b for a, b in zip(matvec(rotation(q), axis_multiple),
                                                axis_multiple))) == 0


def main() -> None:
    quaternions: tuple[Quat, ...] = (
        (F(1), F(0), F(0), F(0)),                 # identity
        (F(1,2), F(1,2), F(1,2), F(1,2)),        # 120 degrees, diagonal axis
        (F(0), F(3,5), F(4,5), F(0)),            # half-turn
        (F(3,5), F(0), F(0), F(4,5)),
        (F(4,5), F(3,5), F(0), F(0)),
        (F(5,13), F(12,13), F(0), F(0)),
    )
    vectors = tuple((F(a), F(b), F(c))
                    for a, b, c in product(range(-2, 3), repeat=3))
    for q in quaternions:
        for f in vectors:
            check(q, f)
        # q and -q encode the same SO(3) transformation.
        qneg = tuple(-entry for entry in q)
        for f in ((F(1), F(2), F(-1)), (F(0), F(0), F(0))):
            assert matvec(rotation(q), f) == matvec(rotation(qneg), f)

    print(f"PASS: {len(quaternions) * len(vectors)} exact SO(3) Floquet identity cases")


if __name__ == "__main__":
    main()
