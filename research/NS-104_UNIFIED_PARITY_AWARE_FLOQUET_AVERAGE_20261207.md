# Unified parity-aware Floquet identity for all O(3) DSS monodromies

**Task:** NS-104  
**Base:** `06caf16f333955de4093850b92609e154bbc2596`  
**Related:** NS-78 (proper rotations), NS-103 (improper rotations), NS-40 (orthogonal relative-DSS covariance)  
**Evidence:** R1 conditional coefficient identity; R2 exact-rational parity regression  
**Scope:** coefficient-level identity only; no profile, certificate, or blow-up solution is constructed.

## 1. Unified orthogonal factorization

Let (Q\in O(3)), and set
[
\delta=\det Q\in\{+1,-1\},\qquad R=\delta Q.
]
Since the dimension is three,
[
R^TR=I,\qquad \det R=\delta^3\det Q=1,
]
so (R\in SO(3)). Choose a real skew-symmetric (A\in\mathfrak{so}(3)) such that
[
e^{PA}=R.
]
This is possible for every proper three-dimensional rotation.

Suppose the degree-one polar-vector coefficients satisfy
[
f(s+P,r)=Qf(s,r),\quad
n(s+P,r)=Qn(s,r),\quad
q_1(s+P,r)=Qq_1(s,r).
]
For (c\in\{f,n,q_1\}), define
[
\widetilde c(s,r)=e^{-sA}c(s,r).
]
Then
[
\widetilde c(s+P,r)
=e^{-sA}R^{-1}Q c(s,r)
=\delta\widetilde c(s,r).
]
Thus a single parity parameter (delta) handles both proper and improper monodromy:
- (delta=+1): the co-rotating coefficient is (P)-periodic.
- (delta=-1): the co-rotating coefficient is anti-periodic over (P), hence periodic over (2P).

## 2. Unified one-period average

Assume the projected degree-one equation
[
\partial_s f-\nu L_1f+n+\tfrac12(rf)_r+\partial_rq_1=0,
\qquad L_1=\partial_r^2+\frac4r\partial_r.
]
The co-rotating equation is
[
\partial_s\widetilde f+A\widetilde f-\nu L_1\widetilde f
+\widetilde n+\tfrac12(r\widetilde f)_r
+\partial_r\widetilde q_1=0.
]
Define the one-period average
[
\overline h_P(r)=\frac1P\int_0^P\widetilde h(s,r)\,ds.
]
The Floquet endpoint relation gives
[
\frac1P\int_0^P\partial_s\widetilde f\,ds
=\frac{\delta-1}{P}\widetilde f(0,r).
]
Averaging and rearranging therefore yields the unified identity
[
\boxed{
(r\overline f_P)'=
2\nu L_1\overline f_P
-2\big(\overline n_P+\partial_r\overline q_{1,P}\big)
-2A\overline f_P
+\frac{2(1-\delta)}{P}\widetilde f(0,r).
}
\tag{1}
]

This single formula recovers both earlier cases:
- If (det Q=+1), then (delta=1), the endpoint term vanishes, and (1) is the NS-78 proper-rotation identity.
- If (det Q=-1), then (delta=-1), the endpoint term is (+4\widetilde f(0,r)/P), exactly the corrected NS-103 anti-Floquet identity.

The one-period average is deliberate. In the improper case, the unweighted (2P) mean of every anti-periodic transformed coefficient is zero and its averaged equation is vacuous.

## 3. Covariance and scope

For the full relative-DSS law (W(s+P,y)=QW(s,Q^Ty)), the degree-one velocity coefficient is a polar vector and transforms by (Q). The convective field ((W\cdot\nabla)W) has the same covariance under constant orthogonal (Q). A scalar pressure transforms by pullback, up to its spatially constant gauge, so its gradient and degree-one pressure-gradient coefficient also transform by (Q).

The projection, pressure gauge, and polar-vector convention must match the projected equation. Vorticity is an axial pseudovector and acquires an additional determinant factor under improper (Q); it cannot be substituted for a polar coefficient without accounting for that factor.

Only the projected coefficient vectors are transformed here. This is not a claim that a full spatially co-rotating field transformation has no angular-transport terms.

## 4. Limitations and next checks

1. Extract the exact candidate (Q) and period (P); do not infer monodromy from approximate numerical symmetry.
2. Verify that the candidate velocity, nonlinear and pressure-gradient degree-one coefficients share the polar-vector monodromy.
3. Instantiate (A) from (R=\delta Q) and evaluate the endpoint term on the same candidate profile.
4. Establish the candidate's pressure gauge, smoothness, spatial tails and finite-energy reconstruction independently.

The identity does not force the nonlinear or pressure one-period averages to vanish. It does not establish profile existence, certificate validity, or finite-time blow-up.
