# Sharpness of the strain-superlevel enstrophy fraction bound

**Date:** 2026-12-05  
**Status:** sharp abstract moment inequality; conditional application to periodic Navier–Stokes profiles.  
**Scope:** this establishes optimality using only the weighted first-moment identity and an essential upper bound. It does not establish that an extremizing strain distribution is realized by a Navier–Stokes profile.

## 1. Enstrophy-weighted probability measure

Under the hypotheses of the periodic vorticity-enstrophy identity, let
[
B=overline{|Omega|_2^2}>0,qquad
kappa=rac14+
urac{A}{B},qquad
A=overline{|
ablaOmega|_2^2}.
]
Define a probability measure on space-time by
[
dmu(s,y)=rac{|Omega(y,s)|^2}{B},dy,ds
]
(with the similarity-period normalization included in (ds)). Let (X(s,y)=lambda_{max}(S(s,y))). The Rayleigh estimate and the averaged identity imply
[
mathbb E_mu Xgekappa.
]
If (Xle M) almost everywhere, then necessarily (Mgekappa).

## 2. Tail-mass inequality

For any (c<kappa), Markov's elementary two-region estimate gives
[
mathbb E_mu X
le c,mu(Xle c)+M,mu(X>c)
le c+(M-c)mu(X>c).
]
Combining with (mathbb E_mu Xgekappa) yields
[
oxed{quad
mu(X>c)gerac{kappa-c}{M-c}
=rac{
u A/B+	frac14-c}{M-c}.
quad}
]
This is the sharpest possible lower bound on the superlevel fraction that can follow from only the first-moment lower bound (mathbb E_mu Xgekappa), the support constraint (Xle M), and no further information about the distribution.

At (c=1/4), it gives
[
mu(X>1/4)gerac{
u A}{B(M-1/4)}.
]

## 3. Sharpness proof

Fix (c<kappale M), and put
[
p=rac{kappa-c}{M-c}in(0,1].
]
Consider the two-point probability distribution
[
mu_*=(1-p)delta_c+pdelta_M.
]
It satisfies
[
mathbb E_{mu_*}X=(1-p)c+pM=kappa,
qquad
mu_*(X>c)=p.
]
Thus equality holds in the tail-mass bound. No universally larger lower bound is possible from those abstract moment and support data alone.

This is an abstract extremizer, not a claim that a smooth divergence-free Navier–Stokes profile realizes a two-valued principal-strain field. Any stronger profile-specific estimate must exploit additional PDE structure: eigenvector alignment, smoothness, compatibility of (S=operatorname{sym}
abla W), vorticity transport, pressure, or spatial decay.

## 4. Consequence for the blow-up programme

The previous layer-cake estimate is optimal at the level of the single weighted mean and a global cap. Therefore further progress cannot come from algebraically sharpening that same one-moment argument. It must add genuinely new information, for example:
- a second moment or variance bound for (lambda_{max}(S)) under the enstrophy measure;
- constraints coupling high strain to (|
ablaOmega|^2);
- geometric restrictions on alignment of (Omega) with the top eigenspace;
- local-in-space pressure or Biot–Savart constraints that prevent arbitrary two-point distributions;
- quantitative smoothness/decay restrictions on the strain superlevel geometry.

This gives a concrete next target: derive an independent PDE-controlled second-moment or covariance estimate and determine whether it improves the sharp first-moment tail bound.

## 5. Limitations

- The starting weighted mean is a necessary consequence of the assumed profile identity, not an existence theorem.
- The cap (M) must be a rigorous global essential-supremum bound.
- The two-point measure proves abstract optimality only; it is not a Navier–Stokes profile.
- No finite-time blow-up, global regularity, or profile existence conclusion follows.
