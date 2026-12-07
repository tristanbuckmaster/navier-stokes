#!/usr/bin/env python3
"""Exact-rational O(3) Floquet defect checks; validations survive -O and -OO."""
from fractions import Fraction as F
from itertools import product

Mat = tuple[tuple[F, F, F], tuple[F, F, F], tuple[F, F, F]]
Vec = tuple[F, F, F]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def dot(a: Vec, b: Vec) -> F:
    return sum(x*y for x, y in zip(a, b))


def norm2(a: Vec) -> F:
    return dot(a, a)


def sub(a: Vec, b: Vec) -> Vec:
    return tuple(x-y for x, y in zip(a, b))


def scale(k: F, a: Vec) -> Vec:
    return tuple(k*x for x in a)


def transpose(m: Mat) -> Mat:
    return tuple(tuple(m[j][i] for j in range(3)) for i in range(3))  # type: ignore


def matmul(a: Mat, b: Mat) -> Mat:
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3))
                 for i in range(3))  # type: ignore


def matvec(m: Mat, v: Vec) -> Vec:
    return tuple(sum(m[i][j]*v[j] for j in range(3)) for i in range(3))  # type: ignore


def det(m: Mat) -> F:
    a,b,c = m[0]
    d,e,f = m[1]
    g,h,i = m[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def identity() -> Mat:
    return ((F(1),F(0),F(0)), (F(0),F(1),F(0)), (F(0),F(0),F(1)))


def quaternion_rotation(q: tuple[F,F,F,F]) -> Mat:
    w,x,y,z=q
    require(w*w+x*x+y*y+z*z == 1, "non-unit rational quaternion")
    return (
        (1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)),
        (2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)),
        (2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)),
    )


def planar_rotation(t: F) -> tuple[F,F]:
    den=1+t*t
    return (1-t*t)/den, 2*t/den


def conjugated_axis_isometry(p: Mat, c: F, s: F, improper: bool) -> Mat:
    first=F(-1) if improper else F(1)
    base: Mat=((first,F(0),F(0)),
               (F(0),c,-s),
               (F(0),s,c))
    return matmul(matmul(p,base),transpose(p))


def verify_case(q: Mat, axis: Vec, f: Vec, c: F, improper: bool) -> None:
    require(matmul(transpose(q),q) == identity(), "Q^T Q != I")
    require(det(q) == (F(-1) if improper else F(1)), "wrong determinant")
    sign=F(-1) if improper else F(1)
    require(matvec(q,axis) == scale(sign,axis), "distinguished eigenaxis mismatch")

    lhs=norm2(sub(matvec(q,f),f))
    axial=dot(axis,f)
    transverse2=norm2(f)-axial*axial
    planar_gap2=2*(1-c)
    rhs=(4*axial*axial if improper else F(0))+planar_gap2*transverse2
    require(lhs == rhs, f"Floquet identity mismatch: {lhs} != {rhs}")


def main() -> None:
    params=(F(0),F(1,7),F(1,3),F(1),F(2))
    conjugators=(
        identity(),
        quaternion_rotation((F(1,2),F(1,2),F(1,2),F(1,2))),
        quaternion_rotation((F(3,5),F(4,5),F(0),F(0))),
    )
    vectors=tuple((F(a),F(b),F(c)) for a,b,c in product(range(-2,3),repeat=3))
    cases=0
    for p in conjugators:
        axis=matvec(p,(F(1),F(0),F(0)))
        for t in params:
            c,s=planar_rotation(t)
            require(c*c+s*s==1, "rational planar rotation is not orthogonal")
            for improper in (False,True):
                q=conjugated_axis_isometry(p,c,s,improper)
                for f in vectors:
                    verify_case(q,axis,f,c,improper)
                    cases+=1

    # Explicit reflection and central-inversion endpoints.
    reflection=conjugated_axis_isometry(identity(),F(1),F(0),True)
    inversion=conjugated_axis_isometry(identity(),F(-1),F(0),True)
    require(det(reflection)==-1 and det(inversion)==-1, "endpoint determinant")
    for f in vectors:
        verify_case(reflection,(F(1),F(0),F(0)),f,F(1),True)
        verify_case(inversion,(F(1),F(0),F(0)),f,F(-1),True)

    print(f"PASS: {cases + 2*len(vectors)} exact O(3) Floquet cases (assertions active in all Python modes)")


if __name__ == "__main__":
    main()
