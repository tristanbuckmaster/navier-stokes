# Betchov–Talenti explicit peak-enstrophy floor for DSS profiles

**Date:** 2026-12-05  
**Status:** conditional analytic necessary bound; not a profile construction or blow-up theorem.  
**Target:** smooth unforced three-dimensional backward discretely self-similar profiles, including profiles periodic up to a fixed proper rotation.

## 1. Hypotheses and notation

Let (W(s,y)) be a smooth divergence-free profile satisfying
[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
]
with (\nu>0). Assume sufficient spatial decay and integrability to justify the gradient-enstrophy identity, the integrated Betchov identity, and all integrations by parts below. Assume (s\mapsto W(s,\cdot)) is periodic, or recurs after a fixed (Q\in SO(3)). In the latter case all scalar spatial norms below are still periodic because rotations preserve Lebesgue measure and Frobenius norms.

Set
[
X(s)=\|\nabla W(s)\|_{L^2},\qquad
Y(s)=\|\Delta W(s)\|_{L^2}.
]
The profile gradient-enstrophy identity is
[
\frac12\frac{d}{ds}X(s)^2+\nu Y(s)^2+N(W(s))
+\frac14X(s)^2=0,
\tag{1}
]
where
[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\tag{2}
]

## 2. Integrated Betchov identity

Write (A=\nabla W), (S=(A+A^T)/2), and (K=(A-A^T)/2). Let (\omega=\nabla\times W). Incompressibility gives (\operatorname{tr}S=0) and
[
K^2=\frac14(\omega\otimes\omega-|\omega|^2I).
\]
The nonlinear term can be written
[
N(W)=\int\operatorname{tr}(A^TA^2)\,dy.
]
Expanding (A=S+K), using symmetry/skew-symmetry and cyclicity of trace,
[
\operatorname{tr}(A^TA^2)
=\operatorname{tr}(S^3)-\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)-\frac14\omega\cdot S\omega.
\tag{3}
]
Independently, pairing the divergence-free vorticity equation with (\omega) gives
[
N(W)=-\int\omega\cdot S\omega\,dy.
\tag{4}
]
Combining (3) and (4) yields the integrated Betchov identity
[
\boxed{
N(W)=\frac43\int\operatorname{tr}(S^3)\,dy.
}
\tag{5}
]
These are spatial integral identities, not pointwise equalities between the cubic integrands.

## 3. Sharp trace-free strain bound

For every symmetric trace-free (3\times3) matrix,
[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3.
\tag{6}
]
Indeed, if the eigenvalues are (\lambda_1,\lambda_2,\lambda_3), then their sum is zero. Maximizing the cubic subject to fixed sum of squares gives equality when two eigenvalues coincide, for example ((2a,-a,-a)).

Consequently,
[
|N(W)|\le\frac4{3\sqrt6}\|S\|_{L^3}^3.
\tag{7}
]

## 4. Talenti interpolation and exact strain norms

Talenti's sharp scalar Sobolev constant in three dimensions is
[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\qquad
\|f\|_6\le C_S\|\nabla f\|_2.
\]
Applying the scalar inequality to the Frobenius norm of a matrix field and using Kato's inequality gives the same valid bound for matrix-valued fields. Interpolation yields
[
\|S\|_3^3
\le C_S^{3/2}\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\tag{8}
]
For divergence-free decaying (W), integration by parts or Plancherel gives
[
\|S\|_2^2=\frac12X^2,
\qquad
\|\nabla S\|_2^2=\frac12Y^2.
\tag{9}
]
Substituting (9) into (8), then into (7), gives
[
\boxed{
|N(W)|\le
\frac{C_S^{3/2}}{3\sqrt3}
X^{3/2}Y^{3/2}.
}
\tag{10}
]
The factor follows from
[
\frac4{3\sqrt6}\,2^{-3/2}=\frac1{3\sqrt3}.
]

## 5. Explicit peak-enstrophy floor

Since (X(s)) is periodic, it attains a maximum at some (s_*), where (X'(s_*)=0). For a nonzero decaying profile, (X_*,Y_*>0). Equations (1) and (10) imply
[
\nu Y_*^2+\frac14X_*^2
\le \frac{C_S^{3/2}}{3\sqrt3}
X_*^{3/2}Y_*^{3/2}.
]
Set (r=Y_*/X_*>0). Dividing by (X_*^2) gives
[
X_*\ge\frac{3\sqrt3}{C_S^{3/2}}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\tag{11}
]
The expression in parentheses has its unique minimum at
[
r^2=\frac3{4\nu},
qquad
\min_{r>0}\left(\nu r^{1/2}+\frac14r^{-3/2}\right)
=\left(\frac{4\nu}{3}\right)^{3/4}.
]
Using (C_S^{3/2}=2/(3^{3/4}\pi)) therefore gives
[
\boxed{
\max_s\|\nabla W(s)\|_2
\ge 3\sqrt6\,\pi\,\nu^{3/4}.
}
\tag{12}
]
Equivalently,
[
\boxed{
\max_s\|\nabla W(s)\|_2^2
\ge54\pi^2\nu^{3/2}.
}
\tag{13}
]

## 6. Comparison with the direct Talenti floor

The direct pointwise matrix estimate combined with Talenti's scalar Sobolev inequality gives the weaker amplitude floor (2\sqrt3\pi\nu^{3/4}). The integrated Betchov reduction to symmetric strain improves this by
[
\frac{3\sqrt6}{2\sqrt3}=\frac3{\sqrt2}
]
in amplitude, or (9/2) in squared enstrophy. The scalar Talenti constant is a valid universal choice; it is not claimed to be optimal among gradients of divergence-free fields.

## 7. Certificate use and limitations

A rigorously certified upper bound for the full-period quantity (\max_s\|\nabla W(s)\|_2) below (12) would exclude a nonzero profile in this smooth, decaying class. Sparse time samples or an uncertified spatial truncation are not enough. A profile above the threshold is merely consistent with this necessary condition; it is not thereby shown to exist.

This result does not:
- construct the DSS profile;
- verify the missing numerical certificate;
- establish the profile's hypotheses;
- prove finite-codimension stability;
- construct smooth finite-energy initial data;
- prove finite-time blow-up.

**Classification:** conditional analytic necessary bound. The Betchov identity, sharp matrix inequality, Sobolev interpolation, and period-maximum argument must all be justified in the function class of the proposed profile.

## References

- Talenti, G. (1976), “Best constant in Sobolev inequality,” *Annali di Matematica Pura ed Applicata* **110**, 353–372.