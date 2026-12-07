# Uniformly bounded next-order DSS corrector from the period resolvent

Date: 2026-12-07 UTC  
Branch: `research/dss-next-order-resolvent-20261207`  
Parent: `DSS_LOG_RADIUS_PERIOD_UNIFORM_MONODROMY_20261207_GPT62.md`  
Classification: conditional coefficient estimate; not a profile construction or blow-up theorem.

## Statement

Suppose the rescaled DSS tail has a next-order expansion
[
F(s,\tau)=V_\infty(\tau-s/2)+e^{-2\tau}Z_3(s,\tau-s/2)+o(e^{-2\tau}),
]
with the differentiated remainder controlled strongly enough to identify the coefficient equation. Assume the rescaled source has a bounded coefficient (E_2) in the same Banach space (X), and that the next-order coefficient satisfies
[
(\partial_s-1)Z_3(s,\xi)=E_2(s,\xi),\quad
Z_3(P,\cdot)=T Z_3(0,\cdot),
]
where (P>0) and (T:X\to X) is a linear contraction, (\|T\|\le1). This includes an isometric twisted DSS shift on a full log-radius space and a one-sided tail shift whose sup norm is contractive.

Then the period boundary problem has a unique bounded initial coefficient and
[
Z_3(0)=-(e^P I-T)^{-1}\int_0^P e^{P-s}E_2(s)\,ds.
]
In particular,
[
\boxed{\|Z_3(0)\|_X\le \sup_{0\le s\le P}\|E_2(s)\|_X.}
]
More generally, for any (s\in[0,P]),
[
\|Z_3(s)\|_X\le
e^s\|Z_3(0)\|_X+e^s\int_0^s e^{-\sigma}\|E_2(\sigma)\|_X d\sigma
\le e^P(1+P)\|E_2\|_{L^\infty_sX}.
]
The sharper initial-slice bound is independent of the period as (P\downarrow0); it does not lose a spurious (1/P) factor.

## Proof

Variation of constants gives
[
Z_3(s)=e^s Z_3(0)+\int_0^s e^{s-\sigma}E_2(\sigma)\,d\sigma.
]
At (s=P), impose the twisted period:
[
T Z_3(0)=e^P Z_3(0)+\int_0^P e^{P-\sigma}E_2(\sigma)\,d\sigma.
]
Thus
[
(e^P I-T)Z_3(0)=-\int_0^P e^{P-\sigma}E_2(\sigma)\,d\sigma.
]
Since (\|e^{-P}T\|\le e^{-P}<1), the Neumann series converges in operator norm:
[
(e^P I-T)^{-1}=e^{-P}\sum_{n=0}^\infty e^{-nP}T^n,
\qquad
\|(e^P I-T)^{-1}\|\le\frac1{e^P-1}.
]
Consequently,
[
\|Z_3(0)\|\le\frac{\|E_2\|_{L^\infty}}{e^P-1}
\int_0^P e^{P-s}ds
=\|E_2\|_{L^\infty}.
]
Uniqueness follows from invertibility. The estimate is sharp at the level of this abstract bound (for the scalar isometry (T=I) and constant source, equality holds).

## Interpretation for Navier–Stokes

For the backward DSS profile equation with the convention
[
\partial_s W+\tfrac12(W+y\cdot\nabla W)+(W\cdot\nabla)W+\nabla q-\nu\Delta W=0,
]
the log-radius transport uses (c=1/2). If the source has a genuine (e^{-2\tau}) coefficient (E_2), the next coefficient is governed by ((\partial_s-1)Z_3=E_2). The result above says the period matching problem cannot amplify a uniformly bounded source coefficient by a factor diverging as the DSS period becomes small.

This is a stability estimate for the *coefficient boundary problem*, not evidence that the source coefficient (E_2) exists. The leading-tail envelope (E=O(e^{-2\tau})) alone does not imply convergence of (e^{2\tau}E), nor a differentiated expansion. Those asymptotic hypotheses must be proved from the actual profile equation or verified from a certified profile.

## Scope and proof obligations

1. Establish the (e^{-2\tau}) source coefficient and a uniform remainder, including the required derivatives.
2. Fix the precise Banach space and prove the twisted shift (T) is contractive there.
3. Verify the profile equation's sign and time orientation; reversing the convention changes the scalar exponent and resolvent.
4. Verify pressure is the canonical Leray pressure and that all source terms are included.
5. Do not infer this coefficient expansion from the weaker (O(e^{-2\tau})) envelope alone.

The statement does not construct (W), prove a certificate, establish a physical trajectory, or resolve Navier–Stokes regularity.
