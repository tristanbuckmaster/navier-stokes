# Certified gradient-cap improvement for the strain-excess Sobolev closure

**Date:** 2026-12-05  
**Status:** conditional analytic improvement; depends on a certified pointwise gradient cap for the candidate profile.

## 1. Pointwise envelope and scaling

For (c>0), let (Phi_c(Q)) be the exact sharp pointwise envelope derived in
`SHIFTED_STRAIN_EXCESS_POINTWISE.md):
[
(lambda_{max}(S)-c)_+^2|Omega|^2lePhi_c(Q),
qquad Q=|
abla W|_F^2.
]
Define (R_c(Q)=Phi_c(Q)/Q^2) for (Q>0), and (R_c(0)=0).

Writing (z=ysqrt Q) in the fixed-(Q) maximization gives
[
R_c(Q)=max_{0le ylesqrt{2/3}}
2(1-	frac32y^2)(y-c/sqrt Q)_+^2.
]
For each fixed (y), the expression is nondecreasing in (Q), because
(c/sqrt Q) decreases. Taking the maximum preserves monotonicity.
Therefore (R_c) is nondecreasing.

## 2. Consequence of a certified pointwise cap

Suppose the actual profile satisfies the global bound
[
|
abla W(s,x)|_F^2le Q_*
quad	ext{for almost every }(s,x),
]
where (Q_*) is a rigorous certificate upper bound. Then
[
Phi_c(Q)le R_c(Q_*)Q^2
=alpha(c,Q_*)Q^2,qquad
alpha(c,Q_*)=rac{Phi_c(Q_*)}{Q_*^2}.
]
If (Q_*le3c^2/2), then (alpha=0): the shifted excess vanishes
pointwise. This is a contradiction when a strictly positive lower bound
for that same threshold is independently available. In the present
enstrophy argument, the established positive lower bound is specifically
for (c=1/4). If (Q_*>3c^2/2), then (0<alpha<1/3), a strict improvement
over the unshifted (Q^2/3) envelope.

Using the sharp scalar Sobolev inequality and Kato interpolation,
[
int Q^2=|
abla W|_4^4
le C_S^3|
abla W|_2|Delta W|_2^3,
quad C_S=rac{2^{2/3}}{sqrt3pi^{2/3}},
]
we obtain
[
overline{int(lambda_{max}(S)-c)_+^2|Omega|^2}
le C_S^3alpha(c,Q_*)X_*Y_*^3.
]
For the optimized second-moment lower bound at (c=1/4), this yields
[
oxed{quad
rac{
u^2A^2}{B}
le rac{4,alpha(1/4,Q_*)}{3sqrt3pi^2}X_*Y_*^3.
quad}
]
Since (alpha(1/4,Q_*)<1/3) whenever (Q_*>3/32), this improves
the previous coefficient (4/(9sqrt3pi^2)). If (Q_*le3/32), the
positive lower bound and pointwise upper envelope are incompatible.

## 3. What the certificate must establish

The cap must hold globally in space and uniformly over the full similarity
period. A finite grid maximum is not sufficient without validated
interpolation/remainder bounds. The profile must also satisfy the exact
averaged enstrophy identity and all regularity/decay assumptions from the
underlying derivation. This inequality is a necessary profile obstruction,
not a construction or a blow-up theorem.

## 4. Reproducibility

Run:
`python3 research/check_gradient_cap_sobolev_closure.py`

The regression script checks monotonicity of (R_c), the strict coefficient
improvement, the cutoff contradiction, and the pointwise implication over
sampled values. The analytic monotonicity proof is the argument in Section 1;
the script is not a substitute for a validated profile certificate.
