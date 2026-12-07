# NS-03-S1 — Time-periodic similarity profile to physical time-space DSS

**Parent task:** NS-03 (formal statement / theorem-correspondence audit)  
**Status:** first-pass derivation complete; profile existence remains a separate theorem obligation  
**Date:** 2026-12-07  
**Scope:** derive the physical scaling implied by the actual periodic similarity-profile hypothesis. This note does not prove that such a profile exists.

## 1. Formal profile hypothesis

The inspected Lean statement uses a profile periodic in logarithmic similarity time up to an orthogonal spatial rotation:
[
W(s+P,y)=R,W(s,R^{-1}y), qquad Rin O(3),quad P>0.
]
The similarity residual contains
[
partial_s W+	frac12 W+	frac12(ycdot
abla)W-
uDelta W
 +(Wcdot
abla)W+
abla q=0.
]
The coefficients (1/2) identify the convention
[
	au=T-t,qquad s=-log	au,qquad y=x/sqrt{	au},
]
with physical velocity and pressure
[
u(t,x)=	au^{-1/2}W(s,y),qquad p(t,x)=	au^{-1}q(s,y).
]
Set (lambda=e^{P/2}).

**Important distinction:** this is periodicity in (s), not a spatial DSS identity for the fixed-time field (W(s,cdot)).

## 2. Physical time-space DSS identity

Let (t=T-	au), and define
[
	au'=	au e^{-P}=	au/lambda^2,qquad
t'=T-	au',qquad x'=x/lambda.
]
Then
[
-log	au'=s+P,qquad
rac{x'}{sqrt{	au'}}=rac{x}{sqrt{	au}}=y.
]
Using the profile periodicity,
[
egin{aligned}
u(t',x/lambda)
 &= (	au/lambda^2)^{-1/2}W(s+P,y)\
 &= lambda	au^{-1/2}R,W(s,R^{-1}y)\
 &= lambda R,u(t,R^{-1}x).
end{aligned}
]
Thus the physical symmetry is
[
oxed{u(T-	au/lambda^2,x/lambda)
       =lambda R,u(T-	au,R^{-1}x).}
]
It couples two different times. It is not (u(t,lambda x)=lambda^{-1}Q,u(t,Q^Tx)) at one fixed time.

## 3. Norm scaling between geometric times

For every finite (p) for which the norms exist, change variables (z=x/lambda) and use orthogonality of (R):
[
oxed{|u(T-	au/lambda^2)|_p
       =lambda^{1-3/p}|u(T-	au)|_p.}
]
For the gradient,
[

abla u(t',x/lambda)
 =lambda^2R,(
abla u(t,R^{-1}x))R^{-1},
]
hence
[
oxed{|
abla u(T-	au/lambda^2)|_2
       =lambda^{1/2}|
abla u(T-	au)|_2.}
]
Independently, direct similarity-variable scaling gives
[
|u(t)|_p=	au^{3/(2p)-1/2}|W(s)|_p,qquad
|
abla u(t)|_2=	au^{-1/4}|
abla W(s)|_2.
]
The profile periodicity preserves its spatial (L^p) and gradient (L^2) norms:
[
|W(s+P)|_p=|W(s)|_p,qquad
|
abla W(s+P)|_2=|
abla W(s)|_2.
]

## 4. Profile integrability and the spatial-DSS non-applicability

If the profile has the stated pointwise envelope
[
|W(s,y)|leq C(1+|y|)^{-1},
]
then for every (p>3)
[
|W(s)|_p^p
 leq 4pi C^pint_0^inftyrac{r^2}{(1+r)^p},dr
 =rac{8pi C^p}{(p-1)(p-2)(p-3)}.
]
In particular, the envelope gives a uniform (L^6) bound. It does **not** establish (L^2) integrability: the (1/r) upper envelope is too weak to decide the energy tail. The formal weak-profile class separately assumes the relevant gradient (L^2) control.

A spatial-DSS lemma for a fixed field (U) satisfying
[
U(lambda x)=lambda^{-1}Q,U(Q^Tx)
]
has a different hypothesis. Its shell-scaling (L^p) obstruction cannot be applied to (W(s,cdot)) from the time-periodic relation above. It may only be applied after proving a separate fixed-time spatial symmetry.

## 5. What this establishes — and what it does not

- Establishes the exact change-of-variables identity from the Lean profile periodicity to physical time-space DSS.
- Establishes the (L^p) and (dot H^1) scaling exponents, conditional on the physical ansatz and existence of the norms.
- If (|
abla W(s_0)|_2>0) at one phase, periodicity gives the same positive value at (s_0+nP); consequently (|
abla u(t_n)|_2) diverges like (	au_n^{-1/4}) along the corresponding geometric sequence (	au_n=	au_0e^{-nP}).
- A two-sided (dot H^1) rate for every (t) additionally requires a positive lower bound for (|
abla W(s)|_2) over a full period.
- Does not prove profile existence, the fixed-point theorem, certificate validity, or the gluing to admissible initial data.
- Does not infer finite physical kinetic energy from the (1/r) profile envelope. The exact theorem's energy and solution-class conclusions must be audited separately.

## 6. Sources and reproducibility

Primary source: [Alpöge–Buckmaster Navier–Stokes repository](https://github.com/tristanbuckmaster/navier-stokes), especially `lean/README.md`, `lean/Challenge.lean`, and the profile definitions under `lean/Breakdown/`. Compare the exact profile statement with the paper's self-similar change of variables before applying any spatial-DSS theorem.

The accompanying test checks only the rational scaling exponents and beta-integral constants. It is a regression check for this derivation, not a proof of the PDE theorem.
