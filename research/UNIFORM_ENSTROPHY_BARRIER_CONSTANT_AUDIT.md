# Exact audit of the uniform enstrophy barrier constant

**Date:** 2026-12-05  
**Scope:** algebraic verification of the constant in `PERIODIC_PROFILE_UNIFORM_ENSTROPHY_BARRIER.md`.  
**Status:** exact scalar/algebraic audit only; no new profile existence or blow-up claim.

## 1. Scalar minimization without floating point

The barrier proof reduces to
[
inf_{z>0}left(z+rac{1}{4z^3}ight)
=left(rac43ight)^{3/4}.
]
Set (a=z^4>0). Raising both positive sides to the fourth power, the desired inequality is equivalent to
[
rac{(4a+1)^4}{256a^3}gerac{64}{27},
]
or
[
27(4a+1)^4-16384a^3ge0.
]
The left-hand side factors exactly:
[
oxed{27(4a+1)^4-16384a^3
=(4a-3)^2(432a^2+56a+3).}
]
The second factor is strictly positive for (a>0), so equality occurs precisely at (a=3/4), i.e. (z^4=3/4). This proves the minimization and uniqueness of the equality point using polynomial positivity alone.

## 2. Propagation to the profile threshold

The strain estimate uses
[
C_{m str}=rac{2}{3^{9/4}pi},qquad
X_{m c}=C_{m str}^{-1}(4
u/3)^{3/4}.
]
Then
[
X_{m c}
=rac{3^{9/4}pi}{2}rac{2^{3/2}}{3^{3/4}}
u^{3/4}
=3sqrt6,pi,
u^{3/4}.
]
The exact checker verifies the factorization coefficient-by-coefficient and the simplification of the powers of 2 and 3. It also samples positive rational (a) values to guard against transcription errors; the factorization, not the samples, is the proof.

## 3. Exact trace-free cubic inequality

For eigenvalues (x,y,-x-y), let
[
p=x^3+y^3-(x+y)^3,qquad q=x^2+y^2+(x+y)^2.
]
A direct polynomial factorization gives
[
oxed{q^3-6p^2
=2(x-y)^2(x+2y)^2(2x+y)^2ge0.}
]
Thus (|\operatorname{tr}(S^3)|\le |S|_F^3/\sqrt6). Equality is attained when two eigenvalues coincide (including permutations), so the constant is sharp over all symmetric trace-free (3\times3) matrices. The companion checker verifies this polynomial identity with exact rational polynomial arithmetic.

## 4. Logical scope

This audit verifies only the one-variable minimization and constant simplification used by the conditional periodic-profile barrier. It does not verify the PDE integrations by parts, the Betchov identity, the sharp Sobolev constant, profile hypotheses, or the tracking theorem. It does not prove a profile exists or that Navier–Stokes blows up.
