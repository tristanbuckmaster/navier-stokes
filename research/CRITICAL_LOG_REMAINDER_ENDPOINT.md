# Logarithmic endpoint for the two-term critical far-field expansion

**Date:** 2026-12-05  
**Status:** conditional asymptotic lemma; no profile existence or blow-up conclusion.  
**Depends on:** `CUTOFF_PROFILE_ENERGY_IDENTITY.md` and `TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md`.

## 1. Setup

In three dimensions let `chi_R(r)=chi(r/R)`, where `chi=1` on `[0,1]` and `chi=0` on `[2,infinity)`. Put
[
h(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
       =(\rho\chi(\rho)^2)'.
]
Then (h=1) on ([0,1]), is supported in ([0,2]), and (int_0^2h=0).

The combined drift quantity is
[
\mathcal R_R(s)=E_R(s)+D_R(s)
=\int_{S^2}\int_0^{2R}r^2|W(s,r\theta)|^2h(r/R)\,dr\,d\theta.
]

## 2. Critical second term

Assume uniformly in similarity time on the interval under consideration and uniformly in angle that, for (r\ge r_0>0),
[
W(s,r\theta)=r^{-1}A(s,\theta)+r^{-2}B(s,\theta)+o(r^{-2}),
]
where (A,B) are bounded and the remainder is uniform. Assume the corresponding squared expansion has a uniform integrable error of (o(r^{-1})) after multiplication by (r^2). Then
[
r^2|W|^2=|A|^2+2r^{-1}A\cdot B+o(r^{-1}).
]

The leading (|A|^2) term contributes only (O(1)): since (int_0^2h=0), truncating the asymptotic integral at (r_0) leaves the bounded lower-end correction (-r_0), and the actual interior contribution is bounded by hypothesis.

For the cross term, use (h=1) on ([0,1]):
[
\begin{aligned}
\int_{r_0}^{2R}\frac{h(r/R)}r\,dr
&=\int_{r_0/R}^{2}\frac{h(\rho)}\rho\,d\rho\\
&=\log(R/r_0)+\int_1^2\frac{h(\rho)}\rho\,d\rho.
\end{aligned}
]
The transition integral is a finite constant depending only on the cutoff. The remainder integrates to (o(\log R)) under the stated uniform little-o condition.

Consequently,
[
\boxed{
\mathcal R_R(s)=
2\log R\int_{S^2}A(s,\theta)\cdot B(s,\theta)\,d\theta
+o(\log R).
}
]
Changing the length unit inside (log R) changes only the bounded constant, not the coefficient of (log R).

## 3. Interpretation

The (delta=1) endpoint of the two-term expansion is genuinely logarithmic, not a finite correction and not a power (R^{1-\delta}). The coefficient is the angular cross-correlation (2\int A\cdot B).

- If this angular correlation is positive, the renormalized drift grows positively like (log R).
- If it is negative, it grows negatively like (log R).
- If it vanishes, the logarithmic term cancels and the next asymptotic order must be analyzed.
- A bound (W-r^{-1}A=O(r^{-2})) alone does not force the correlation to vanish.

For (0<\delta<1), the previous power law (R^{1-\delta}) applies. For a remainder decaying strictly faster than (r^{-2}) ((\delta>1)), the cross term is radially integrable and the renormalized contribution can converge, subject to the corresponding remainder and interior bounds.

## 4. Proof obligations

1. Obtain (A) and (B) from the profile equation or a verified certificate; do not infer them solely by fitting finite-range data.
2. Establish uniformity in similarity time and angle.
3. Bound the squared remainder strongly enough to integrate it as (o(\log R)).
4. Include the finite interior contribution and all pressure, convection, and diffusion terms in the same cutoff identity.
5. If period averaging is used, justify uniform domination before exchanging limits and averages.

**Claim limit:** this identifies the endpoint contribution of the energy/dilation pair. It neither constructs nor rules out a discretely self-similar Navier–Stokes profile.
