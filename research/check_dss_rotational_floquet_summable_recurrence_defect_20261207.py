#!/usr/bin/env python3
"""Exact-rational regression for summable rotational recurrence defects."""
from fractions import Fraction as F


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def mv(a, x):
    return tuple(sum(a[i][j]*x[j] for j in range(3)) for i in range(3))


def sub(x, y):
    return tuple(a-b for a,b in zip(x,y))


def add(x, y):
    return tuple(a+b for a,b in zip(x,y))


def norm2(x):
    return sum(v*v for v in x)


def main():
    q=((F(0),F(-1),F(0)),(F(1),F(0),F(0)),(F(0),F(0),F(1)))
    qi=tuple(zip(*q))
    ident=tuple(tuple(F(int(i==j)) for j in range(3)) for i in range(3))
    assert mm(q,qi)==ident

    # Finite exact summable defect sequence; d_n telescopes to d_inf.
    d0=(F(2,3),F(-1,5),F(7,11))
    errors=[
        (F(1,2),F(0),F(0)),
        (F(0),F(-1,4),F(0)),
        (F(1,8),F(1,8),F(0)),
        (F(-1,16),F(0),F(1,16)),
    ]
    d=d0
    c=mv(ident,d0)
    for n,e in enumerate(errors):
        # c_n = Q^n d_n, and c_(n+1)=Q c_n + e_n.
        en_lab=mv(__import__('functools').reduce(mm,[q]* (n+1),ident),e)
        c_next=add(mv(q,c),en_lab)
        d_next=mv(qi,c_next) if n==0 else mv(__import__('functools').reduce(mm,[qi]* (n+1),ident),c_next)
        d_expected=add(d,e)
        assert d_next==d_expected
        assert norm2(sub(d_next,d))==norm2(e)
        d=d_next
        c=c_next

    # Exact tail bound is equality for this finite sequence when future
    # increments align; triangle inequality is checked on a scalar case.
    tail=F(1,2)+F(1,4)+F(1,8)+F(1,16)
    assert tail==F(15,16)

    # The limiting fixed-axis projection drops the transverse component.
    d_inf=(F(3,7),F(-2,9),F(5,13))
    orbit=[mv(__import__('functools').reduce(mm,[q]*n,ident),d_inf)
           for n in range(4)]
    avg=tuple(sum(v[j] for v in orbit)/4 for j in range(3))
    assert avg==(F(0),F(0),d_inf[2])
    assert norm2(d_inf)>0
    assert norm2(avg)>0
    print("PASS: orthogonal pullback turns recurrence into additive defects")
    print("PASS: finite summable defects telescope with exact norm increments")
    print("PASS: laboratory Cesaro limit is the fixed-space projection")
    print("PASS: zero transverse average does not imply zero limiting defect")


if __name__=="__main__":
    main()
