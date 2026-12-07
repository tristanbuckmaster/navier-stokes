[Reading 70 lines from start (total: 70 lines, 0 remaining)]

# Harmonic-gradient elimination in the global characteristic (L^2) propagation

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_GLOBAL_L2_PROPAGATION_FROM_CHARACTERISTICS_20261207.md`  
**Status:** closes the solenoidal-test ambiguity in the integrated characteristic identity, subject to the stated trace and measurability conditions.

## 1. Why the weak formulation needs one extra argument

The weak profile equation is tested only against compactly supported divergence-free fields. Therefore it determines the transformed equation initially only modulo a gradient distribution. It is not enough to write (partial_sV=RF(s,Rz)) without explaining why a possible harmonic pressure-gradient component vanishes.

Let
[
g(s,z)=R(s)F(s,R(s)z).
]
The transformed weak equation says that (partial_sV-g) annihilates every compactly supported solenoidal test field. By the distributional de Rham lemma, it is a gradient distribution. Both (V) and (g) are divergence-free, so this gradient has zero divergence; its spatial components are harmonic distributions.

## 2. Integrate in time before eliminating the harmonic term

For almost every pair of good endpoints (s_1<s_2), integrate the transformed weak equation in time. The difference
[
H_{12}:=V(s_2)-V(s_1)-\int_{s_1}^{s_2}g(s)\,ds
]
is a divergence-free harmonic vector distribution.

The two terms have different global integrability, which is enough:
- (V(s_i)\in L^6(\mathbb R^3)), since
  [
  \|V(s_i)\|_6=R(s_i)^{1/2}\|W(s_i)\|_6<\infty.
  ]
  Hence (V(s_2)-V(s_1)\in L^6).
- (g\in L^1((s_1,s_2);L^2_z)), because
  [
  \|g(s)\|_2=R(s)^{-1/2}\|F(s)\|_2.
  ]
  Thus its time integral belongs to (L^2_z).

Therefore (H_{12}\in L^6+L^2). An entire harmonic distribution in (L^6+L^2) must vanish. Indeed, Weyl's lemma makes it a smooth harmonic function, and for any ball (B_R(x_0)),
[
|H_{12}(x_0)|
\le |B_R|^{-1/6}\|f\|_6+|B_R|^{-1/2}\|h\|_2
\longrightarrow0
\quad(R\to\infty),
]
where (H_{12}=f+h), (f\in L^6), (h\in L^2). Hence
[
\boxed{
V(s_2)-V(s_1)=\int_{s_1}^{s_2}g(s)\,ds
\quad\text{in }\mathcal D'(\mathbb R^3).
}
	ag{1}
]
This removes every harmonic-gradient ambiguity, not merely a constant vector.

## 3. Consequence for the Bochner argument

If (V(s_1)\in L^2), the right side of (1) is in (L^2), so (V(s_2)\in L^2), with
[
\|V(s_2)\|_2\le\|V(s_1)\|_2+
\int_{s_1}^{s_2}R(s)^{-1/2}\|F(s)\|_2\,ds.
]
This gives the previous period estimate and, by twisted periodicity, the global (L^2) bound for (W), at least for almost every similarity time. The continuous local (L^2) representative then supplies the canonical time trace.

## 4. Remaining hypotheses to pin down

1. The transformed weak formulation must permit time integration with interval indicators approximated by smooth time cutoffs.
2. Select (s_1,s_2) from the full-measure set on which the slice representatives, weak equation and period law agree.
3. The distributional de Rham lemma must be applied on all of (mathbb R^3), including the origin; local (L^2) regularity rules out an origin-supported defect.
4. Confirm (F) is the full solenoidal forcing and that its orthogonal twisted-period norm is invariant.

This integrated argument is preferable to assuming a global Bochner derivative before eliminating pressure. It makes the only possible defect explicit and rules it out by the (L^6+L^2) Liouville property.