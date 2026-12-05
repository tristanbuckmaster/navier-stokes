# Backward-DSS profile and critical-L3 compatibility audit

Date: 2026-12-05  
Status: analytical consistency check; not a refutation of the Alpöge–Buckmaster claim.

## 1. Standard backward self-similar variables

Let \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt{\tau}\), and consider the standard backward self-similar ansatz

\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad
p(t,x)=\tau^{-1}P(s,y).
\]

A direct differentiation gives

\[
\partial_t u
=\tau^{-3/2}\left(W_s+\frac12W+\frac12y\cdot\nabla W\right),
\]

\[
(u\cdot\nabla)u=\tau^{-3/2}(W\cdot\nabla)W,\qquad
\nabla p=\tau^{-3/2}\nabla P,\qquad
\nu\Delta u=\nu\tau^{-3/2}\Delta W.
\]

Thus the rescaled equation is

\[
W_s+\frac12W+\frac12(y\cdot\nabla)W
+(W\cdot\nabla)W
=-\nabla P+\nu\Delta W,\qquad
\nabla\cdot W=0.
\]

A discretely self-similar profile is periodic in \(s\) (with the period fixed by the discrete scaling factor), subject to the exact symmetry conventions of the construction.

## 2. Exact norm scaling

For an integer derivative order \(k\geq0\) and \(1\leq q<\infty\),

\[
\|D^k u(t)\|_{L^q_x}
=\tau^{-1/2-k/2+3/(2q)}
  \|D^k W(s)\|_{L^q_y}.
\]

In particular,

\[
\|u(t)\|_{L^2_x}=\tau^{1/4}\|W(s)\|_{L^2_y},
\]

\[
\|u(t)\|_{L^3_x}=\|W(s)\|_{L^3_y},
\]

\[
\|\nabla u(t)\|_{L^2_x}
=\tau^{-1/4}\|\nabla W(s)\|_{L^2_y}.
\]

Therefore the reported \((T-t)^{-1/4}\) homogeneous-\(H^1\) rate is exactly the natural DSS scaling when the profile gradient norm is finite and nonzero. That rate alone does not establish a singularity; the theorem must prove the required profile and perturbation estimates.

## 3. The Escauriaza–Seregin–Šverák endpoint obstruction

The critical Prodi–Serrin endpoint says that a suitable unforced 3D Navier–Stokes solution with

\[
u\in L^\infty_tL^3_x
\]

cannot develop a singularity at the endpoint time.

Under the global DSS ansatz,

\[
\|u(t)\|_{L^3_x}=\|W(s)\|_{L^3_y}.
\]

Consequently, if the profile is periodic in \(s\) and has finite \(L^3_y\) norm, then its \(L^3\) norm is uniformly bounded over a period, and the resulting solution lies in the endpoint class. A blow-up construction using this global ansatz must therefore avoid uniform strong-\(L^3\) control, or avoid one of the hypotheses needed to apply the endpoint theorem.

A useful sufficient condition that would trigger this obstruction is uniform control of both \(L^2_y\) and \(\dot H^1_y\) for the profile. In three dimensions,

\[
\|W\|_{L^3}
\leq \|W\|_{L^2}^{1/2}\|W\|_{L^6}^{1/2}
\leq C\|W\|_{L^2}^{1/2}\|\nabla W\|_{L^2}^{1/2}.
\]

Thus a profile that is periodic and uniformly bounded in \(L^2_y\cap\dot H^1_y\) is uniformly bounded in \(L^3_y\). If the exact solution is globally represented by that profile, this would conflict with the endpoint regularity theorem.

This is a conditional consistency test, not a claim that the authors' hypotheses imply those uniform bounds. The exact scope of the profile representation, its spatial domain, and its norm assumptions must be read from the theorem and perturbation argument.

## 4. What the stated \(1/|y|\) decay does and does not imply

A uniform pointwise upper bound

\[
|W(s,y)|\leq \frac{C}{1+|y|}
\]

implies a weak-\(L^3\) bound: if \(|W|>\lambda\), then \(|y|\lesssim C/\lambda\), so the superlevel-set measure is \(O((C/\lambda)^3)\). Hence \(W(s)\in L^{3,\infty}\) with a uniform bound.

The upper bound alone does **not** prove that \(W\notin L^3\); faster decay or angular cancellation may yield strong \(L^3\). Conversely, a matching lower bound of order \(1/|y|\) on a set of directions of positive surface measure would force logarithmic divergence of the \(L^3\) integral. The distinction between an upper bound and an asymptotic lower bound is essential.

The \(1/|y|\) upper bound also does not by itself establish \(L^2\) integrability. A tail that actually saturates \(1/|y|\) has a divergent \(L^2\) integral in three dimensions. The exact solution's finite-energy condition and the profile's global/local spatial scope therefore need to be reconciled explicitly.

## 5. Proof-audit checklist for the unforced DSS claim

1. Is the DSS ansatz global in \(x\), or is it used only in a shrinking core with a separate far-field matching region?
2. Is \(W(s,\cdot)\) in \(L^2_y\) for one (hence, under exact periodicity, every) phase?
3. Is \(\nabla W(s,\cdot)\) in \(L^2_y\), and is this norm uniformly bounded over one period?
4. Does the perturbation preserve or destroy a uniform \(L^3_x\) bound?
5. Is the theorem's \(\dot H^1\) rate an upper bound, lower bound, or two-sided asymptotic?
6. Does the stated \(1/|y|\) condition give only weak-\(L^3\), or is strong \(L^3\) proved elsewhere?
7. Which exact hypothesis prevents the Escauriaza–Seregin–Šverák endpoint criterion from applying?

If global DSS, finite \(L^2_y\), and uniformly finite \(\dot H^1_y\) all hold for the profile, the interpolation argument above gives uniform \(L^3_y\). At least one of those assumptions must then fail, or the representation must not be global, for a genuine endpoint-time blow-up to be compatible with known regularity theory.

## 6. Limits

This audit does not establish or disprove the claimed theorem. It derives a necessary compatibility check from the standard DSS scaling and a known endpoint regularity theorem. The exact profile definition and all norms must be checked against the authors' current paper, formal statements, and perturbation construction before drawing a conclusion.

## Primary regularity reference

Escauriaza, Seregin and Šverák, “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58 (2003), 211–250. Preprint: https://arxiv.org/abs/math/0302010.

The endpoint used here is the strong \(L^\infty_tL^3_x\) regularity criterion. Do not conflate it with a weak-\(L^3\) bound \(L^{3,\infty}\).
