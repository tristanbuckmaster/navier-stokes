[Reading 131 lines from start (total: 123 lines, 0 remaining)]

# Independent audit: weak-DSS characteristic pullback and annular convolution

**Date:** 2026-12-07 UTC  
**Branch:** `research/dss-moving-test-negative-sobolev-20261207`  
**Status:** proof audit and exact-scaling regression; no certificate bytes, profile construction, or blow-up theorem claimed.

## 1. Scope and formal-source check

Inspected the public `lean/Challenge.lean` and `lean/README.md` at the branch base. The weak-profile predicate supplies, for every similarity time, uniform (L^6) control of (W) and (L^2) control of its weak gradient (G), together with period-integrated (L^2) control of the second weak derivative (H). The weak equation is imposed against compactly supported space-time divergence-free tests. The README explicitly distinguishes this weak predicate from the paper's smoothness upgrade (Proposition 7.11).

This audit checks the analytic moving-tail argument conditional on those exact hypotheses. It does not independently prove the Lean certificate theorem, the paper's Proposition 7.11, or the missing interval-arithmetic certificate.

## 2. Forcing estimate: exponents and assumptions

Write
[
F=
uDelta W-mathbb P((Wcdot
abla)W).
]
The Leray projection is an (L^2) contraction. In dimension three, Sobolev applied to each component of (
abla W), followed by interpolation, gives for a.e. (s)
[
|
abla W(s)|_6le C_S|Delta W(s)|_2,qquad
|
abla W(s)|_3le
|
abla W(s)|_2^{1/2}|
abla W(s)|_6^{1/2}.
]
Thus, with (M_6=sup_s|W(s)|_6), (M_1=sup_s|
abla W(s)|_2), and (D_2=|Delta W|_{L^2_sL^2_y(0,P)}),
[
|(Wcdot
abla)W|_2
le C_S^{1/2}M_6M_1^{1/2}|Delta W|_2^{1/2}.
]
Integrating in time and using Hölder,
[
F_2:=|F|_{L^2_sL^2_y(0,P)}
le 
u D_2+
C_S^{1/2}M_6M_1^{1/2}P^{1/4}D_2^{1/2}.
]
The power (P^{1/4}) is correct: square the nonlinear estimate, integrate (|Delta W|_2), then take a square root.

**Required care:** (H) must indeed represent all distributional second spatial derivatives, so that (Delta Win L^2_sL^2_y). This follows from the weak-gradient-of-(G) clause only after identifying the tensor indices and summing the three diagonal second derivatives. It must not be inferred from the (L^2) bound on (G) alone.

## 3. Characteristic pullback and weak chain rule

Set (R(s)=R_0e^{(s-s_0)/2}), (V(s,z)=R(s)W(s,R(s)z)). The projected profile equation is
[
partial_sW+	frac12(W+ycdot
abla W)=F.
]
For smooth fields, direct differentiation gives
[
partial_s V
=	frac12RW+Rpartial_sW+	frac12R(ycdot
abla W)
=RF(s,Rz).
]
For the weak fields, the same identity is valid distributionally on every compact time interval and compact annulus away from (z=0), provided the equation is first read in the local (L^1_sL^2_y) sense. Indeed, (Fin L^2_sL^2_y), while (W,
abla Win L^infty_sL^2_{
m loc}); hence the equation gives (partial_sWin L^1_{
m loc,s}L^2_{
m loc,y}). A standard space-time mollification on a slightly larger annulus proves the chain rule, and convergence of the mollified terms gives the displayed distributional identity. This mollification step should be made explicit in any formal proof.

For a fixed compact annulus (ASubsetmathbb R^3setminus{0}), change variables (y=Rz):
[
|partial_sV(s)|_{L^2(A)}
le R(s)^{-1/2}|F(s)|_2.
]
Since (|F(s+P)|_2=|F(s)|_2), summing periods gives
[
int_{s_0}^infty|partial_sV(s)|_{L^2(A)},ds
le rac{sqrt P,F_2}{1-lambda^{-1/2}}R_0^{-1/2},
quad lambda=e^{P/2}.
]
Therefore (V(s)) is Cauchy in (L^2(A)) as (s	oinfty), and compatible limits on overlapping annuli define (V_inftyin L^2_{
m loc}(mathbb R^3setminus{0})). Divergence-free passes to the limit distributionally.

## 4. Annular ℓ² convolution: independent index audit

Let (A_lambda={1<|z|<lambda}), (R_k=R_0lambda^k), and
[
b_k^2=int_0^Pint_{R_k e^{sigma/2}A_lambda}
|F(s_0+sigma,y)|^2,dy,dsigma.
]
For each fixed (sigma), the annuli in (kge0) are disjoint and tile ({|y|>R_0e^{sigma/2}}), so (sum_kb_k^2le F_2^2).

If (V_infty=0) on (A_lambda), absolute continuity in (L^2(A_lambda)) gives
[
|V(s_n)|_{L^2(A_lambda)}
le int_{s_n}^infty R(s)^{-1/2}
|F(s)|_{L^2(R(s)A_lambda)},ds,
quad s_n=s_0+nP.
]
Split (s=s_0+kP+sigma), use twisted periodicity and radial invariance, and apply Cauchy–Schwarz in (sigma):
[
|W(s_0)|_{L^2(R_nA_lambda)}
le sqrt Psum_{kge n}lambda^{-(k-n)/2}b_k.
]
The one-sided kernel (h_m=lambda^{-m/2}) has (ell^1)-norm ((1-lambda^{-1/2})^{-1}). Young's inequality on sequences therefore yields
[
left(sum_n|W(s_0)|_{L^2(R_nA_lambda)}^2
ight)^{1/2}
le rac{sqrt P}{1-lambda^{-1/2}}F_2.
]
Because these shells tile the exterior, the zero-limit branch implies (W(s_0)in L^2(mathbb R^3)), using (L^6_{
m loc}) on the interior ball.

The index shift is important: the convolution is causal in the shell index (k-nge0); replacing it with a two-sided convolution is unnecessary and would obscure the geometric decay.

## 5. Implication and limitations

The zero-limit-to-(L^2) implication is independent of pointwise far-field decay. To exclude the zero-limit branch, one still needs the smoothness/suitability bridge and the exact endpoint continuation theorem cited by the paper. Once bounded (L^infty_tL^3_x) is established for the physical solution, ESS continuation contradicts nonzero DSS recurrence. This is not supplied by the weak-profile Lean statement alone unless its separate weak-to-smooth route is fully verified.

The nonzero moving limit is therefore conditional on that bridge. A nonzero divergence-free limit that is not curl-free admits a fixed compactly supported solenoidal detector (Phi=
abla	imes B). The existence of such a detector does not provide a numerical lower bound for its pairing; that still requires certificate data and a verified finite-scale margin.

## 6. Regression coverage

`check_dss_moving_tail_convolution.py` checks exact scaling exponents, geometric-series constants, and finite truncations of the one-sided ℓ² convolution bound using rational arithmetic. These are regression checks of algebra and indexing, not a substitute for the functional-analytic proof above.

## 7. Falsifiable next step

Extract the precise weak-profile field/tensor declarations and the weak-to-smooth theorem used in the actual paper/Lean proof. Verify that the weak equation implies (partial_sWin L^1_{
m loc}L^2_{
m loc}) with the required time representative, and that the orthogonal twist preserves the full forcing (F). If any of these facts requires an unrecorded pressure or global integrability assumption, isolate it as a missing hypothesis rather than importing it silently.