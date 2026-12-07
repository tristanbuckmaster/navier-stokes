# Orientation-reversing DSS monodromy: co-rotating double-period identity

**Task:** NS-103  
**Base:** `85373c911de6fbb10792f95026923fd7cfb31323`  
**Related:** NS-78 (orientation-preserving co-rotating average), NS-40 (orthogonal relative-DSS covariance)  
**Evidence target:** R1 conditional identity, with R2 exact algebraic regression  
**Scope:** coefficient-level identity only; no profile, certificate, or blow-up solution is constructed.

## 1. Problem

The NS-78 co-rotating average assumes the degree-one monodromy (Q\in SO(3)), so a real skew generator (A\in\mathfrak{so}(3)) can be chosen with (e^{PA}=Q). The actual relative-DSS interface permits (Q\in O(3)), including orientation-reversing isometries. Such a (Q) cannot itself be the exponential of a real skew-symmetric matrix because (det(e^{PA})=1).

In three dimensions, the orientation-reversing case has a simple factorization that avoids a complex logarithm.

## 2. Factorization and anti-periodicity

Assume
[
Q\in O(3),\qquad \det Q=-1.
]
Set
[
R=-Q.
]
Since the dimension is three,
[
R^TR=I,\qquad \det R=(-1)^3\det Q=1,
]
so (R\in SO(3)). Choose (A\in\mathfrak{so}(3)) such that
[
e^{PA}=R.
]
This exists for every proper three-dimensional rotation (R).

Suppose the degree-one velocity, nonlinear and pressure-gradient coefficients obey the same relative-periodic covariance:
[
f(s+P,r)=Qf(s,r),\quad
n(s+P,r)=Qn(s,r),\quad
q_1(s+P,r)=Qq_1(s,r).
]
Define
[
\widetilde f=e^{-sA}f,\quad
\widetilde n=e^{-sA}n,\quad
\widetilde q_1=e^{-sA}q_1.
]
Then
[
\begin{aligned}
\widetilde f(s+P,r)
&=e^{-(s+P)A}Qf(s,r)\\
&=e^{-sA}R^{-1}(-R)f(s,r)\\
&=-\widetilde f(s,r).
\end{aligned}
]
The same calculation applies to (\widetilde n) and (\widetilde q_1). Thus all three transformed coefficients are anti-periodic over (P) and periodic over (2P).

This is the key point: the reflection/inversion parity is not discarded. It becomes an anti-periodic sign, and a doubled period restores ordinary periodicity.

## 3. Averaged equation

Assume the projected degree-one equation is
[
\partial_s f-\nu L_1f+n+\frac12(rf)_r+\partial_rq_1=0,
\qquad L_1=\partial_r^2+\frac4r\partial_r.
]
As (A) is independent of (r),
[
e^{-sA}\partial_s f=\partial_s\widetilde f+A\widetilde f,
\qquad e^{-sA}L_1f=L_1\widetilde f.
]
The transformed equation is therefore
[
\partial_s\widetilde f+A\widetilde f-\nu L_1\widetilde f
+\widetilde n+\frac12(r\widetilde f)_r
+\partial_r\widetilde q_1=0.
]
Because (\widetilde f,\widetilde n,\widetilde q_1) are (2P)-periodic, average over the doubled period:
[
\langle h\rangle_{2P}:=\frac1{2P}\int_0^{2P}h(s,\cdot)\,ds.
]
The time derivative averages to zero, giving
[
\boxed{
(r\langle\widetilde f\rangle_{2P})'
=2\nu L_1\langle\widetilde f\rangle_{2P}
-2\big(\langle\widetilde n\rangle_{2P}
+\partial_r\langle\widetilde q_1\rangle_{2P}\big)
-2A\langle\widetilde f\rangle_{2P}.
}
\tag{1}
]
This is the same generator-corrected identity as the orientation-preserving case, but the averaging interval is (2P) and the generator is a logarithm of (R=-Q), not of (Q).

Special case (Q=-I): then (R=I), choose (A=0), and the coefficient is already anti-periodic over (P); its (2P)-average obeys the ordinary zero-generator identity.

## 4. Covariance obligations

For the full relative-DSS law
[
W(s+P,y)=QW(s,Q^Ty),
]
the degree-one vector coefficient of (W) transforms by (Q). The convective field (N=(W\cdot\nabla)W) has the same vector covariance because (Q) is constant orthogonal:
[
N(s+P,y)=QN(s,Q^Ty).
]
A scalar pressure is covariant by pullback, up to its spatially constant gauge; its gradient therefore transforms as a vector by (Q). Consequently the degree-one pressure-gradient coefficient has the same monodromy.

These statements must be derived in the same pressure gauge and projection convention as the source equation. If the source variable is defined as a vorticity or pseudovector rather than a polar vector, its orthogonal covariance includes the determinant factor and must not be silently identified with the velocity coefficient.

The argument transforms only the projected coefficient vectors (f,n,q_1). It does not assert that (e^{-sA}W(s,e^{sA}y)) is a periodic full-field solution of the original profile PDE; that full spatial coordinate change has its own angular-transport terms.

## 5. Relationship to NS-78 and limitations

- NS-78 treats (Q\in SO(3)) and the one-period co-rotating average.
- NS-103 treats (Q\in O(3)\setminus SO(3)), factors (Q=-R), and uses a two-period average.
- Both retain the angular-generator term and use distinct co-rotating versus laboratory-frame averages.
- The two cases together cover every (Q\in O(3)) at the level of the degree-one coefficient identity.

No source-tail cancellation follows from anti-periodicity alone. The doubled-period mean of (\widetilde n) or (\widetilde q_1) need not vanish. No actual candidate monodromy, pressure source, profile regularity, certificate, finite-energy reconstruction, or blow-up solution has been verified.

## 6. Next falsifiable checks

1. Extract the exact (Q) from the candidate profile theorem/certificate and determine its determinant.
2. For (det Q=-1), compute (R=-Q), its rotation axis/angle, and a real skew logarithm (A).
3. Verify the velocity, nonlinear and pressure-gradient degree-one covariance with the exact projection/gauge conventions.
4. Evaluate the (2P)-average and check the generator term on the same candidate data; do not infer a vanishing source from parity without proving its phase dependence.
