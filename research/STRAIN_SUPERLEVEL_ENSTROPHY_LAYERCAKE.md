# Layer-cake form of the periodic strain-excess constraint

**Date:** 2026-12-05  
**Status:** exact necessary inequality, conditional on the smooth periodic-profile identity.  
**Scope:** unforced three-dimensional incompressible Navier–Stokes backward self-similar profile class; not a profile construction or a blow-up theorem.

## 1. Hypotheses and notation

Let (W(y,s)) be a smooth divergence-free profile, periodic in similarity time (s), with sufficient spatial decay to justify all integrations by parts and averages below. Set
[
S=	frac12(
abla W+
abla W^{mathsf T}),qquad
Omega=
abla	imes W,qquad
lambda(y,s)=lambda_{max}(S(y,s)).
]
Write the space-time average over one similarity period as an overbar and define
[
A=overline{|
ablaOmega|_2^2},qquad
B=overline{|Omega|_2^2}.
]
Assume (A,B>0) and that the vorticity-enstrophy balance has been rigorously established:
[
overline{int_{mathbb R^3}Omegacdot SOmega,dy}
=
u A+	frac14B.
]
This identity is a hypothesis here; the note does not prove the existence of such a profile.

## 2. Threshold-excess inequality

Since (S) is symmetric, the Rayleigh quotient gives
[
Omegacdot SOmegalelambda|Omega|^2.
]
For every real threshold (c),
[
(lambda-c)|Omega|^2le(lambda-c)_+|Omega|^2.
]
After averaging and using the identity,
[
oxed{quad
overline{int(lambda-c)_+|Omega|^2,dy}
ge 
u A+(	frac14-c)B.
quad}
]
At the distinguished drift threshold (c=1/4), this becomes
[
overline{int(lambda-	frac14)_+|Omega|^2,dy}ge
u A.
]
Thus the profile must pay a strictly positive, quantitatively controlled enstrophy-weighted strain excess above (1/4).

## 3. Layer-cake representation

Assume additionally that (lambdale M) almost everywhere, where (M>c), and define the enstrophy distribution function
[
F(s)=overline{int_{{lambda>s}}|Omega|^2,dy},qquad cle sle M.
]
Tonelli's theorem applied to the nonnegative integrand gives the exact layer-cake identity
[
overline{int(lambda-c)_+|Omega|^2,dy}
=int_c^M F(s),ds.
]
Consequently,
[
oxed{quad
int_c^M F(s),dsge
u A+(	frac14-c)B.
quad}
]
This is an integrated lower bound on the entire strain-superlevel enstrophy tail, not merely a pointwise statement about the maximum strain.

Since (F) is nonincreasing,
[
F(c)gerac{
u A+(	frac14-c)B}{M-c}
]
whenever the numerator is positive. Equivalently, the enstrophy mass in ({lambda>c}), averaged over the similarity period, obeys
[
oxed{quad
rac{F(c)}{B}ge
rac{
u A/B+	frac14-c}{M-c}.
quad}
]
For (c=1/4), at least (
u A/[B(M-1/4)]) of the averaged enstrophy must lie in the region where the principal strain eigenvalue exceeds (1/4).

A useful way to supply a global cap is through the full gradient. Since (S) is symmetric and trace-free in three dimensions, its eigenvalues satisfy (||S||_op <= sqrt(2/3)||S||_F); moreover, symmetrization is an orthogonal projection, so (||S||_F <= ||grad W||_F). If (Sigma = ess sup_{y,s} ||grad W(y,s)||_F), then (M <= sqrt(2/3) Sigma). Consequently, when (sqrt(2/3) Sigma > c) and the numerator is positive,
[
F(c)/B >= (nu A/B + 1/4 - c)/(sqrt(2/3) Sigma - c).
]
At (c=1/4), this gives a gradient-controlled lower bound on the enstrophy fraction above the principal-strain threshold. If (sqrt(2/3) Sigma <= c), the positive threshold-excess identity is impossible under the stated hypotheses. The cap (Sigma) must be a rigorous global essential-supremum enclosure, including spatial tails and all similarity times.

If this lower bound exceeds one, the proposed (M) is incompatible with the assumed profile identity and hypotheses. A finite-grid estimate of (M) is not enough: (M) must be an essential-supremum enclosure over the full space-time domain, including tails.

## 4. Equality and strictness

The chain uses two inequalities:
1. (Omegacdot SOmegalelambda|Omega|^2), with equality only where (Omega) lies in the top eigenspace (or (Omega=0));
2. ((lambda-c)|Omega|^2le(lambda-c)_+|Omega|^2), with equality wherever (lambdage c) or (Omega=0).

Therefore equality in the excess bound requires the vorticity to align with the top eigenspace almost everywhere where it is nonzero, as well as no negative-threshold contribution on the set (lambda<c). These are stringent geometric conditions. The lower bound alone does not establish that equality is attainable.

## 5. Research use

For a candidate profile, rigorous enclosures of (A/B) and (M) immediately give a rejection test or a minimum superlevel-enstrophy fraction. More informative than one maximum is a certified enclosure of (F(s)) on a threshold partition; its integral must meet the lower bound. This suggests a computer-assisted audit that reports the entire monotone distribution envelope, with rigorous spatial-tail control.

For a proof programme, the identity says that diffusion (
u A) plus the similarity drift (	frac14B) must be supplied by vortex stretching. The layer-cake version quantifies how much vorticity-weighted strain must remain above every chosen threshold. A global regularity argument would need to preclude this concentration pattern for every admissible profile; a blow-up construction would need to realize it while satisfying the full profile PDE and matching conditions.

## 6. Limitations

- The estimate is necessary, not sufficient, for a profile or singularity.
- It does not show that any such profile exists.
- It assumes the exact period-averaged vorticity identity and its decay/integration-by-parts hypotheses.
- The bound (M) must be a rigorous global essential-supremum bound, not a sampled maximum.
- It does not by itself match a backward profile to smooth finite-energy initial data.
- No numerical certificate or formal verification of a blow-up theorem is supplied here.

## 7. Reproducibility

Run:
```sh
python3 -B research/check_strain_superlevel_layercake.py
```
The companion script uses exact rational arithmetic to test the threshold identities, monotonicity, layer-cake integration on piecewise-constant enstrophy distributions, and rejection when a proposed strain cap is incompatible.
