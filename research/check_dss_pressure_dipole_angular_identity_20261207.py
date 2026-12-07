#!/usr/bin/env python3
"""Exact polynomial regression for the DSS pressure dipole angular identity.

Coefficients are formal labels; polynomial exponents are exact integers.
"""
from collections import defaultdict

ZERO = {}
def const(c):
    return {} if c == 0 else {(0, 0, 0): c}
def var(i):
    e = [0, 0, 0]; e[i] = 1
    return {tuple(e): 1}
def add(*ps):
    out = defaultdict(int)
    for p in ps:
        for m, c in p.items(): out[m] += c
    return {m:c for m,c in out.items() if c != 0}
def scale(c, p):
    return {m:c*v for m,v in p.items() if c*v != 0}
def mul(p, q):
    out = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            out[tuple(i+j for i,j in zip(a,b))] += x*y
    return {m:c for m,c in out.items() if c != 0}
def dot(a, b):
    return add(*(mul(x,y) for x,y in zip(a,b)))
def neg_omega(p):
    return {m: ((-1)**sum(m))*c for m,c in p.items()}

def main():
    w = [var(i) for i in range(3)]
    # A is an arbitrary constant symmetric matrix. The parity conclusion
    # also holds for any angular A satisfying A(-w)=A(w).
    a = [[const(2), const(3), const(5)],
         [const(3), const(7), const(11)],
         [const(5), const(11), const(13)]]
    Aw = [add(*(mul(a[i][j], w[j]) for j in range(3))) for i in range(3)]
    trA = add(*(a[i][i] for i in range(3)))
    omega_A_omega = dot(w, Aw)
    B = [add(scale(2, Aw[k]), mul(w[k], add(trA, scale(-1, omega_A_omega))))
         for k in range(3)]
    C = [mul(w[k], omega_A_omega) for k in range(3)]
    J = [add(scale(-1, B[k]), C[k]) for k in range(3)]
    for k in range(3):
        assert J[k] == add(scale(-2, Aw[k]),
                           mul(w[k], add(scale(2, omega_A_omega), scale(-1, trA))))
        assert neg_omega(J[k]) == scale(-1, J[k])

    # Homogeneous pure swirl V=(-w2,w1,0), A=V tensor V.
    V = [scale(-1, w[1]), w[0], ZERO]
    S = [[mul(V[i], V[j]) for j in range(3)] for i in range(3)]
    Sw = [add(*(mul(S[i][j], w[j]) for j in range(3))) for i in range(3)]
    trS = add(*(S[i][i] for i in range(3)))
    wSw = dot(w, Sw)
    for k in range(3):
        Js = add(scale(-2, Sw[k]), mul(w[k], add(scale(2, wSw), scale(-1, trS))))
        assert neg_omega(Js) == scale(-1, Js)

    print("PASS: exact polynomial contraction identity")
    print("PASS: antipodal-even angular stress has zero integrated dipole")
    print("PASS: homogeneous degree -1 pure-swirl stress satisfies parity cancellation")

if __name__ == "__main__":
    main()
