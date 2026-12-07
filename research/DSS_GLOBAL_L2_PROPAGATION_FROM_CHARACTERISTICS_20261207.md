[Reading 115 lines from start (total: 115 lines, 0 remaining)]

# Global (L^2) propagation from the characteristic pullback

**Date:** 2026-12-07 UTC  
**Status:** key simplification of the zero-tail branch; conditional on the weak profile equation and forcing estimate, with a Bochner representative argument spelled out below.

## 1. Main observation

The characteristic pullback
[
R(s)=R_0e^{(s-s_0)/2},\qquad
V(s,z)=R(s)W(s,R(s)z)
]
satisfies
[
\partial_sV(s,z)=R(s)F(s,R(s)z),
\qquad
F=\nu\Delta W-\mathbb P((W\cdot\nabla)W).
	ag{1}
]
This identity was previously used only locally on annuli to prove the moving-tail limit. If the zero-limit branch has already supplied (W(s_0)\in L^2(\mathbb R^3)), (1) yields a much simpler global propagation argument. No spatial energy cutoff, pressure reconstruction, or Bogovskii correction is needed.

## 2. The forcing belongs to (L^2_sL^2_y)

Let
[
M_6=\sup_s\|W(s)\|_6,\quad
M_1=\sup_s\|\nabla W(s)\|_2,\quad
D_2=\|\nabla^2W\|_{L^2((s_0,s_0+P);L^2)}.
]
Sobolev and interpolation give a.e. (s)
[
\|\nabla W(s)\|_6\le C_S\|\nabla^2W(s)\|_2,
\qquad
\|\nabla W(s)\|_3
\le \|\nabla W(s)\|_2^{1/2}\|\nabla W(s)\|_6^{1/2}.
]
Consequently
[
\|(W\cdot\nabla)W\|_{L^2_sL^2_y}
\le C_S^{1/2}M_6M_1^{1/2}P^{1/4}D_2^{1/2}.
]
Together with (|\Delta W\|_{L^2_sL^2_y}\le C D_2) and the (L^2)-contraction of Leray projection, this proves
[
F\in L^2((s_0,s_0+P);L^2(\mathbb R^3)).
	ag{2}
]
The twisted DSS law and orthogonal covariance of (Delta) and (mathbb P) imply (|F(s+P)\|_2=|F(s)\|_2) for a.e. (s).

## 3. Global Bochner estimate

Changing variables (y=R(s)z) in (1) gives the exact scaling
[
\|\partial_sV(s)\|_2
=R(s)^{-1/2}\|F(s)\|_2.
	ag{3}
]
Hence, for (s\in[s_0,s_0+P]),
[
\int_{s_0}^{s}\|\partial_\sigma V(\sigma)\|_2\,d\sigma
\le R_0^{-1/2}\sqrt P\,F_2,
\qquad
F_2=\|F\|_{L^2((s_0,s_0+P);L^2)}.
]
If (W(s_0)\in L^2), then (V(s_0)\in L^2) and
[
\boxed{
\|V(s)\|_2
\le R_0^{-1/2}\big(\|W(s_0)\|_2+\sqrt P F_2\big),
\quad s\in[s_0,s_0+P].
}
	ag{4}
]

**Bochner-representative detail.** The weak profile equation gives (partial_sW\in L^2_sL^2_{\rm loc,y}) on each bounded spatial set because (F\in L^2_sL^2_y) and (W,\nabla W\in L^\infty_sL^2_{\rm loc}). Space-time mollification therefore proves (1) distributionally on compact sets, including a neighborhood of (z=0). The right side of (1) is globally (L^1_sL^2_z) by (3). Define its Bochner integral from (s_0), add (V(s_0)), and compare with (V) on each compact spatial set: their difference has zero time derivative and zero initial trace, hence vanishes. Exhausting (mathbb R^3) proves (V\in W^{1,1}([s_0,s_0+P];L^2)) and (4). The trace at (s_0) must be the representative supplied by the weak-profile definition; this is an explicit hypothesis to check.

Since (\|V(s)\|_2=R(s)^{-1/2}\|W(s)\|_2), (4) yields a finite (L^2) bound for (W) on one full similarity period. Twisted periodicity preserves the spatial (L^2) norm, so
[
\boxed{\sup_{s\in\mathbb R}\|W(s)\|_2<\infty.}
	ag{5}
]

## 4. Consequence for the physical solution

Interpolation with the uniform (L^6) bound gives
[
\sup_s\|W(s)\|_3
\le
\left(\sup_s\|W(s)\|_2\right)^{1/2}
\left(\sup_s\|W(s)\|_6\right)^{1/2}<\infty.
]
The physical self-similar scaling is critical for (L^3):
[
\|u(t)\|_3=\|W(-\log(T-t))\|_3.
]
Also
[
\|u(t)\|_2^2=(T-t)^{1/2}\|W(s)\|_2^2,
\qquad
\|\nabla u(t)\|_2^2=(T-t)^{-1/2}\|\nabla W(s)\|_2^2.
]
Thus the physical field has bounded energy and finite (L^2_t\dot H^1_x) norm up to (T). Since (W(s_0)\in H^1), the remaining bridge is to verify that the mild physical realization from `OrbitPhysical` is the finite-energy suitable solution with that initial datum. If so, the ESS endpoint theorem and the bounded (L^\infty_tL^3_x) norm imply regularity through (T), contradicting nonzero DSS recurrence.

## 5. What this replaces

The previous Bogovskii/solenoidal cutoff energy route is not needed for propagation from one (L^2) slice. It remains a possible independent energy proof, but it introduced unnecessary pressure/cutoff work. The characteristic pullback already supplies a global (L^2) time derivative once the forcing estimate (2) is available.

## 6. Exact remaining obligations

1. Verify the weak-profile representative has the required (L^2) trace at (s_0).
2. Formalize the local weak chain rule on compact sets including the origin.
3. Verify full orthogonal covariance and period invariance of (F), including the Leray projection.
4. Establish the suitable finite-energy solution class and uniqueness/matching for the physical mild realization.
5. Apply ESS and close the contradiction with the exact DSS twist.

This substantially narrows the zero-tail gap, but does not yet constitute a complete proof or a verified numerical blow-up construction.