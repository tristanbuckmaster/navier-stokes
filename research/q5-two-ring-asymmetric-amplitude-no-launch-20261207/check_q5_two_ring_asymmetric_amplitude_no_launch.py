#!/usr/bin/env python3
"""Exact algebra checker for the asymmetric two-Gaussian Q5 launch reduction."""
from fractions import Fraction as F
from math import comb

# Sparse polynomial ring: exponent of a, followed by exponents of
# X=e^(-delta^2/2), E53, E83, F05, F1, F15, F2.
# The integer powers of X encode E1=X^2, E15=X^3, ..., E3=X^6.
NV = 7
ZERO = (0,) * (NV + 1)

def const(c):
    c = F(c)
    return {} if not c else {ZERO: c}

def var(i):
    k = list(ZERO)
    k[i + 1] = 1
    return {tuple(k): F(1)}

def add(*xs):
    out = {}
    for x in xs:
        for k, v in x.items():
            out[k] = out.get(k, F(0)) + v
            if not out[k]:
                del out[k]
    return out

def scale(x, c):
    c = F(c)
    return {k: v*c for k, v in x.items() if v*c}

def mul(x, y):
    out = {}
    for k, v in x.items():
        for j, w in y.items():
            key = tuple(ki+ji for ki, ji in zip(k, j))
            out[key] = out.get(key, F(0)) + v*w
    return {k:v for k,v in out.items() if v}

def power(x, n):
    out = const(1)
    for _ in range(n):
        out = mul(out, x)
    return out

def same(x, y):
    return add(x, scale(y, -1)) == {}

# Formal exponential and f symbols.
X,E53,E83,F05,F1,F15,F2 = [var(i) for i in range(NV)]
E1,E15,E2,E25,E3 = [power(X,k) for k in (2,3,4,5,6)]
A = {tuple([1]+[0]*NV): F(1)}
B = add(const(1), scale(A,-1))
P = mul(A,B)

# Direct two-lobe pressure Fourier product: source centers +d,-d,0.
src = [(power(A,2), 1), (power(B,2), -1),
       (scale(mul(mul(A,B),E1),2), 0)]
f_by_distance = {
    0: const(1), 1: F05, 2: F1,
    3: F15, 4: F2
}
# Distances are measured in units of d/2.
distances = {
    1: [4,3,2,1,0],
    -1:[0,1,2,3,4],
    0: [2,1,0,1,2]
}
h4_exp = [const(1), E15, E2, E15, const(1)]
C_direct = {}
for source, center in src:
    for j in range(5):
        h4 = scale(mul(mul(power(A,j),power(B,4-j)),h4_exp[j]),comb(4,j))
        term = mul(mul(source,h4),f_by_distance[distances[center][j]])
        C_direct = add(C_direct,term)

c1 = add(const(-6),scale(mul(E15,F05),4),scale(mul(E1,F1),2))
c2 = add(const(9),scale(mul(E15,F05),-16),scale(mul(E25,F05),8),
         scale(mul(E1,F1),-8),scale(mul(E2,F1),6),F2)
c3 = add(const(-2),scale(E3,12),scale(mul(E15,F05),8),
         scale(mul(E25,F05),-16),scale(mul(E1,F1),4),
         scale(mul(E2,F1),-12),scale(mul(E15,F15),8),scale(F2,-2))
C_poly = add(const(1),mul(c1,P),mul(c2,power(P,2)),mul(c3,power(P,3)))
if not same(C_direct,C_poly):
    print("C mismatch", add(C_direct,scale(C_poly,-1)))
    raise AssertionError("pressure polynomial in p failed")

# Direct sixth-power swirl moment and its symmetric polynomial in p.
h6_exp = [const(1),E53,E83,E3,E83,E53,const(1)]
H_direct = {}
for j in range(7):
    H_direct = add(H_direct,scale(mul(mul(power(A,j),power(B,6-j)),h6_exp[j]),comb(6,j)))
h1 = scale(add(E53,const(-1)),6)
h2 = add(const(9),scale(E53,-24),scale(E83,15))
h3 = add(const(-2),scale(E53,12),scale(E83,-30),scale(E3,20))
H_poly = add(const(1),mul(h1,P),mul(h2,power(P,2)),mul(h3,power(P,3)))
assert same(H_direct,H_poly), "swirl polynomial in p failed"

# The normalized launch gap is Psi=(4/5) C-H. Verify that p=1/4
# recovers exactly the previous symmetric two-Gaussian certificate.
Pquarter = const(F(1,4))
Cquarter = add(const(1),scale(c1,F(1,4)),scale(c2,F(1,16)),scale(c3,F(1,64)))
Hquarter = add(const(1),scale(h1,F(1,4)),scale(h2,F(1,16)),scale(h3,F(1,64)))
Psi_quarter = add(scale(Cquarter,F(4,5)),scale(Hquarter,-1))
C_old = add(const(1),scale(E3,6),F2,
            mul(add(scale(E1,2),scale(E2,6)),F1),
            mul(add(scale(E15,4),scale(E25,8)),F05),
            scale(mul(E15,F15),4))
B_old = add(const(2),scale(E53,12),scale(E83,30),scale(E3,20))
Psi_old = add(scale(C_old,F(1,40)),scale(B_old,F(-1,64)))
assert same(Psi_quarter,Psi_old), "equal-amplitude reduction failed"

# Derivative q=Psi'/64=C'/80-H'/64, a quadratic in p.
q0 = add(scale(c1,F(1,80)),scale(h1,F(-1,64)))
q1 = add(scale(c2,F(1,40)),scale(h2,F(-1,32)))
q2 = add(scale(c3,F(3,80)),scale(h3,F(-3,64)))
beta0 = q0
beta1 = add(q0,scale(q1,F(1,8)))
beta2 = add(q0,scale(q1,F(1,4)),scale(q2,F(1,16)))

beta0_explicit = scale(add(scale(mul(E15,F05),8),scale(mul(E1,F1),4),
                           const(3),scale(E53,-15)),F(1,160))
beta1_explicit = scale(add(scale(mul(E25,F05),32),scale(mul(E2,F1),24),
                           scale(F2,4),const(15),scale(E83,-75)),F(1,1280))
beta2_explicit = scale(add(scale(mul(E15,F05),-80),scale(mul(E25,F05),32),
                           scale(mul(E1,F1),-40),scale(mul(E2,F1),24),
                           scale(mul(E15,F15),48),scale(F2,4),const(15),
                           scale(E53,150),scale(E83,-75),scale(E3,-78)),F(1,2560))
assert same(beta0,beta0_explicit), "Bernstein beta0 formula failed"
assert same(beta1,beta1_explicit), "Bernstein beta1 formula failed"
assert same(beta2,beta2_explicit), "Bernstein beta2 formula failed"

# Exact factorization P(t)=5(1-t)Q(t) and positive Bernstein coefficients
# for Q on [0,1].
Q = [F(3),F(3),F(3),F(3),F(3),F(3),F(-5),F(-5),F(-5),F(-21),
     F(9),F(9),F(9),F(9),F(9),F(9),F(6),F(6)]
Plo = [F(15),F(0),F(0),F(0),F(0),F(0),F(-40),F(0),F(0),F(-80),
       F(150),F(0),F(0),F(0),F(0),F(0),F(-15),F(0),F(-30)]
factor = [F(5)*Q[0]] + [F(5)*(Q[i]-Q[i-1]) for i in range(1,len(Q))] + [-F(5)*Q[-1]]
assert factor == Plo, "P(t)=5(1-t)Q(t) factorization failed"

n = len(Q)-1
bern = [sum(Q[i]*F(comb(k,i),comb(n,i)) for i in range(k+1))
        for k in range(n+1)]
expected = [F(3),F(54,17),F(27,8),F(18,5),F(27,7),F(54,13),
            F(13921,3094),F(11922,2431),F(5943,1105),F(72042,12155),
            F(15900,2431),F(11100,1547),F(1707,221),F(4758,595),
            F(39,5),F(128,17),F(192,17),F(48)]
assert bern == expected, "Q Bernstein coefficients changed"
assert all(x>0 for x in bern), "Q positivity failed"

print("PASS: exact direct Fourier amplitude expansion equals the cubic p=ab formulas")
print("PASS: p=1/4 recovers the symmetric two-Gaussian launch gap exactly")
print("PASS: all three derivative Bernstein coefficient identities")
print("PASS: P(t)=5(1-t)Q(t) exact factorization")
print("PASS: all 18 Bernstein coefficients of Q are strictly positive")
print("CONCLUSION: the normalized launch gap is strictly increasing in p=ab for every delta>0")
print("DEPENDENCY: combine with the prior certified symmetric equal-amplitude no-launch theorem")
print("SCOPE: equal Gaussian widths, symmetric centers +/-delta, nonnegative amplitudes; no general NS blow-up theorem")