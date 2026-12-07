# Conditional exclusion of zero moving-tail limit via the direct weak-profile mild route

**Date:** 2026-12-07 UTC  
**Parent:** weak-DSS moving-tail audit and Lean weak-profile dependency audit.  
**Status:** new bridge lemma candidate; standard energy/suitability details require independent proof review. No certificate or blow-up theorem claimed.

## 1. Objective

The moving-tail estimate proves
[
V_\infty=0\text{ on }A_\lambda
\quad\Longrightarrow\quad W(s_0)\in L^2(\mathbb R^3).
	ag{1}
]
The earlier audit treated the exclusion of this branch as dependent on the paper's Proposition 7.11 smoothness upgrade. Source inspection of the Lean package shows a separate whole-space route: `breakdownOnSpace_of_weak` constructs a mild physical solution directly from a weak DSS profile. This suggests a route that does not invoke Proposition 7.11.

## 2. Energy propagation from one (L^2) slice

Assume (1), together with the weak-profile bounds:
[
\sup_s\|W(s)\|_6<\infty,\quad
\sup_s\|\nabla W(s)\|_2<\infty,\quad
\int_0^P\|\nabla^2W(s)\|_2^2\,ds<\infty.
]
Then (W(s_0)\in H^1\). On a finite similarity-time interval, the profile equation can be tested against spatial cutoffs times (W), with the cutoff radius sent to infinity. The drift boundary term is controlled by the (L^2) tail; the convection term is integrable because
[
\left|\int (W\cdot\nabla)W\cdot W\right|
\le \|W\|_6\|\nabla W\|_2\|W\|_3,
\qquad
\|W\|_3\le\|W\|_2^{1/2}\|W\|_6^{1/2}.
]
The resulting energy identity/inequality is
[
\frac12\frac{d}{ds}\|W(s)\|_2^2
-\frac14\|W(s)\|_2^2
+\nu\|\nabla W(s)\|_2^2\le0.
\tag{2}
]
Dropping dissipation and applying Gronwall gives
[
\|W(s)\|_2^2\le e^{(s-s_0)/2}\|W(s_0)\|_2^2,
\qquad s\in[s_0,s_0+P].
]
The orthogonal twisted periodicity preserves the (L^2) norm across periods. Thus
[
\sup_{s\in\mathbb R}\|W(s)\|_2<\infty.
\tag{3}
]
This energy step must be written carefully for the weak time representative; in particular, justify the cutoff limit and the time chain rule before using (2).

## 3. Critical physical-space bound

For the physical self-similar field
[
u(t,x)=(T-t)^{-1/2}
W\left(-\log(T-t),\frac{x}{\sqrt{T-t}}\right),
]
the scaling identities are
[
\|u(t)\|_3=\|W(s)\|_3,
\qquad
\|u(t)\|_2^2=(T-t)^{1/2}\|W(s)\|_2^2,
\qquad
\|\nabla u(t)\|_2^2=(T-t)^{-1/2}\|\nabla W(s)\|_2^2.
]
By (3) and the uniform (L^6) bound,
[
\sup_{t<T}\|u(t)\|_3
\le
\left(\sup_s\|W(s)\|_2\right)^{1/2}
\left(\sup_s\|W(s)\|_6\right)^{1/2}<\infty.
\tag{4}
]
Moreover, the physical energy is bounded and
[
\int^{T}\|\nabla u(t)\|_2^2\,dt
\le C\int^{T}(T-t)^{-1/2}\,dt<\infty.
]
The weak-profile construction in the Lean source supplies a mild physical solution through `OrbitPhysical` and the weak orbit/transfer route. If the mild solution is shown to be a finite-energy suitable weak solution with the initial datum (W(s_0)\in H^1\), then the Escauriaza–Seregin–Šverák endpoint theorem applied to (4) gives regularity at (T).

## 4. Contradiction with nonzero DSS recurrence

Regularity through (T) implies (u) is locally bounded near ((T,0)), hence
[
W(s,y)=e^{-s/2}u(T-e^{-s},e^{-s/2}y)\longrightarrow0
]
locally uniformly in (y) as (s\to\infty). But
[
W(s_0+nP,O^n y)=O^nW(s_0,y)
]
for the orthogonal twist (O). Since (O^ny) stays on a fixed compact sphere, local uniform convergence forces (W(s_0,y)=0) for every (y), contradicting the nonzero-profile hypothesis.

Consequently, once the energy and suitable-solution bridge in Sections 2–3 is rigorously supplied, the zero-limit alternative in (1) is impossible. This would establish (V_\infty\ne0) using the weak-profile norm package and the direct mild route, without invoking the paper's Proposition 7.11.

## 5. Exact remaining proof obligations

1. Prove the cutoff energy inequality (2) for the weak profile, including the (y\cdot\nabla W) drift boundary term and the time representative.
2. Show the physical field from `OrbitPhysical` is a Leray–Hopf/suitable weak solution on ([0,T)), not merely a mild solution in an abstract (L^6)-based space.
3. Check the initial datum (W(s_0)\in H^1\) and the energy bounds are in the exact solution class required by ESS.
4. Apply endpoint continuation with the verified uniform (L^\infty_tL^3_x) bound.
5. Reconcile the resulting contradiction with the exact twist/period convention in `Challenge.lean`.

Until these are proved, the nonzero-tail conclusion remains conditional. This note identifies a promising route and narrows the gap; it is not itself a completed proof.
