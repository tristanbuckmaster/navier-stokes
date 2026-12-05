# Cutoff energy identity for discretely self-similar profiles

**Date:** 2026-12-05  
**Status:** exact compact-cutoff identity; conditional asymptotic diagnostic, not an existence theorem.  
**Purpose:** identify precisely why the formal unweighted energy argument cannot be applied to a profile with the paper's critical far-field decay.

## 1. Profile equation and conventions

With $\tau=T-t$, $s=-\log\tau$, $y=x/\sqrt{\tau}$ and
$u(t,x)=\tau^{-1/2}W(s,y)$, $p(t,x)=\tau^{-1}q(s,y)$, the unforced profile equation is

$$
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\qquad \nabla\cdot W=0.
$$

The signs below use this convention. Let $\chi\in C_c^\infty(\mathbb R^3)$ be radial, equal to one on $B_1$, zero outside $B_2$, and put $\chi_R(y)=\chi(y/R)$.

## 2. Exact localized energy identity

Assume temporarily that $W,q$ are smooth enough on the support of $\chi_R$. Multiply the profile equation by $W\chi_R^2$, integrate over $\mathbb R^3$, and integrate by parts. Writing $E_R(s)=\int \chi_R^2|W|^2$, one obtains

$$
\begin{aligned}
0={}&\frac12 E_R'(s)-\frac14 E_R(s)
 -\frac14\int |W|^2\,y\cdot\nabla(\chi_R^2)
 -\frac12\int |W|^2 W\cdot\nabla(\chi_R^2)\\
&-\int q W\cdot\nabla(\chi_R^2)
 +\int \chi_R^2|\nabla W|^2
 +2\int \chi_R W_i\,\partial_jW_i\,\partial_j\chi_R .
\end{aligned}
$$

Repeated indices are summed. In particular, the pressure term is a boundary-flux term because $\nabla\cdot W=0$. This identity is exact for every finite $R$; it does not discard any boundary contribution.

If $W$ is periodic in $s$ (or periodic up to a fixed spatial isometry preserving the cutoff integrals), averaging over one period removes the average of $E_R'(s)$. It does **not** remove the spatial cutoff terms.

## 3. Critical far-field scaling obstructs the naive global energy argument

The profile bounds relevant to the construction have the critical size
$|W(y)|\lesssim (1+|y|)^{-1}$ and $|q(y)|\lesssim (1+|y|)^{-2}$.
For a generic such tail, the unweighted kinetic energy diverges linearly:
$$
\int_{|y|\le R}|W|^2\,dy=O(R).
$$
Thus one cannot send $R\to\infty$ in the localized identity by simply declaring the cutoff terms zero.

On the annulus $R\lesssim |y|\lesssim 2R$:
- $|\nabla\chi_R|=O(R^{-1})$ and $|y\cdot\nabla(\chi_R^2)|=O(1)$.
- The dilation-flux term $\int |W|^2 y\cdot\nabla(\chi_R^2)$ can be $O(R)$.
- The convection flux $\int |W|^2 W\cdot\nabla(\chi_R^2)$ is at most $O(1)$ under the stated pointwise decay.
- The pressure flux $\int q W\cdot\nabla(\chi_R^2)$ is at most $O(1)$ under the stated pointwise decay.
- The diffusion cross term is $O(R^{-1})$ if $|\nabla W|\lesssim (1+|y|)^{-2}$.
- The tail of $\int |\nabla W|^2$ is integrable under the same gradient bound.

The $O(R)$ dilation flux is the same order as the truncated kinetic energy. It cannot be dropped. Its coefficient and cancellation must be evaluated from the actual far-field asymptotics, not just from an upper bound.

## 4. Consequence for proof audits

A proposed contradiction obtained by multiplying the profile equation by $W$, integrating over all space, and claiming
$0=-\frac14\int|W|^2-\int|\nabla W|^2$
is invalid under the critical $|W|\sim |y|^{-1}$ decay: the first integral need not be finite, and the dilation boundary flux need not vanish.

A valid global identity would need stronger integrability (for example $W\in L^2$ plus justified vanishing of all fluxes), or an explicit asymptotic expansion proving a precise cancellation/limit for the cutoff terms. Neither follows from the pointwise $O(|y|^{-1})$ profile bound alone.

This is a useful negative control for independent proof attempts: it rules out a tempting but unjustified energy shortcut; it does not support or refute the claimed profile construction.

## 5. Reproducible algebraic checks

The powers in the annular estimates follow from shell volume $O(R^3)$:
- dilation: $R^3\cdot R^{-2}\cdot 1=R$;
- convection: $R^3\cdot R^{-3}\cdot R^{-1}=R^{-1}$ (a sharper bound than $O(1)$);
- pressure: $R^3\cdot R^{-2}\cdot R^{-1}\cdot R^{-1}=R^{-1}$;
- diffusion cross term: $R^3\cdot R^{-1}\cdot R^{-2}\cdot R^{-1}=R^{-1}$.

The convection and pressure bounds in Section 3 are intentionally conservative; the displayed power count gives $O(R^{-1})$ for both with the stated pointwise decay. The dilation term alone is potentially order $R$.

## 6. Next research steps

1. Transcribe the precise far-field hypotheses for $W,q$ from the pinned paper and Lean profile definitions.
2. Derive the leading-order asymptotic contribution of the dilation flux for the actual discretely self-similar profile class.
3. Check whether the profile equation supplies cancellations between dilation, convection and pressure fluxes at infinity.
4. Formalize the finite-$R$ identity first; only introduce an $R\to\infty$ limit after proving uniform integrability or a renormalized flux limit.
5. Compare the resulting boundary-flux conditions with the certificate's decay and symmetry constraints.

**Conclusion:** the compact-cutoff energy identity is rigorous at finite radius and shows exactly where a naive global energy contradiction fails. The critical $r^{-1}$ velocity tail makes the dilation boundary flux potentially order $R$, so the far-field flux is a substantive part of the profile problem.


## 7. Leading dilation flux from a critical far-field profile

The potentially linear cutoff term can be sharpened if the profile has a uniform angular asymptotic expansion

$$
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1})
$$

on the cutoff annulus, with an error uniform enough in $(s,\theta)$ to pass through the annular integral. For the dilation flux appearing in Section 2,

$$
D_R(s)=\int |W|^2 y\cdot\nabla(\chi_R^2)\,dy,
$$

write $r=R\rho$. Since $y\cdot\nabla(\chi_R^2)=\rho(\chi^2)'(\rho)$ and $dy=r^2dr\,d\theta$, the leading term is

$$
D_R(s)=R\left(\int_0^\infty \rho(\chi^2)'(\rho)\,d\rho\right)
\left(\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta\right)+o(R).
$$

Because $\chi$ is compactly supported and equals one near zero, integration by parts yields

$$
\boxed{D_R(s)=-R\left(\int_0^\infty\chi(\rho)^2\,d\rho\right)
\left(\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta\right)+o(R).}
$$

The leading dilation flux is nonpositive and is strictly negative at order $R$ whenever the leading angular profile is nonzero. If the profile is periodic in $s$, the same formula can be averaged over one period, provided the asymptotic remainder is uniform and integrable in $s$. This coefficient depends on the cutoff through $\int\chi^2$ and on the profile through its angular $L^2$ mass; it is not determined by the pointwise upper bound $|W|\lesssim r^{-1}$ alone.

**Paired-term correction.** The full identity in Section 2 contains both the zeroth-order term $-\frac14 E_R(s)$, where $E_R(s)=\int\chi_R^2|W|^2$, and the dilation term $-\frac14D_R(s)$. Under the same uniform angular asymptotic,
$$
E_R(s)=R\left(\int_0^\infty\chi(\rho)^2\,d\rho\right)
\left(\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta\right)+o(R),
$$
while Section 7 gives the opposite leading term for $D_R(s)$. Consequently,
$$
E_R(s)+D_R(s)=o(R).
$$
The order-$R$ terms cancel inside $-\frac14(E_R+D_R)$. It is therefore incorrect to compare $D_R$ alone with the smaller convection, pressure, and diffusion-cross terms.

Under $|W|=O(r^{-1})$, $|q-c(s)|=O(r^{-2})$, and $|\nabla W|=O(r^{-2})$, the convection, pressure, and diffusion-cross annular terms are each $O(R^{-1})$. These bounds do not determine the subleading part of $E_R+D_R$. A uniform $o(r^{-1})$ remainder gives only $o(R)$ after integration and need not give a finite limit. The relevant quantity is the finite or divergent remainder of the combined drift functional. Its two-term asymptotics and the conditions for a finite renormalized energy are derived in TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md. The spherical identity and finite-part condition are developed in CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md. Neither result verifies the missing numerical certificate.

### Exact cutoff coefficient check

For the compactly supported quintic cutoff $\chi(\rho)=1$ for $\rho\le1$, $\chi(\rho)=1-10z^3+15z^4-6z^5$ for $z=\rho-1\in[0,1]$, and $\chi=0$ for $\rho\ge2$, direct polynomial integration gives $\int_0^\infty\chi^2\,d\rho=643/462$. Therefore the coefficient in $D_R$ is $-643R/462$ times the angular mass. The value is cutoff-specific; the sign and linear scaling are not.
