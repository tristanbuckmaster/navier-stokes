# Sharp symmetric/skew reduction for the real-order strain-excess hierarchy

**Date:** 2026-12-05
**Status:** pointwise algebraic improvement to a conditional necessary profile inequality; not a profile construction or blow-up theorem.
**Parent:** `MASTER_PROMPT.md` baseline, with the unforced 3D problem as the target.
**Related:** `REAL_ORDER_STRAIN_EXCESS_MOMENT_HIERARCHY.md`.

## 1. Setup

Let (W) be a smooth divergence-free three-dimensional similarity-periodic profile for which the averaged vorticity identity and the Sobolev/Plancherel assumptions in the related note hold. Write
[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
K=\tfrac12(\nabla W-\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,
\quad \lambda=\lambda_{\max}(S).
]
Set (s=|S|_F^2), (k=|K|_F^2=|\Omega|^2/2), and (t=s+k=|\nabla W|_F^2).

## 2. Optimized pointwise inequality

Since (S) is trace-free,
[
(\lambda)_+^2\le\tfrac23s.
]
For any real (q>0), put (a=(q+1)/2). Then
[
(\lambda-\tfrac14)_+^{q+1}|\Omega|^2
\le 2(\tfrac23)^a s^a k
=2(\tfrac23)^a t^{a+1}x^a(1-x),
\qquad x=s/t\in[0,1].
]
The maximum of (x^a(1-x)) occurs at (x=a/(a+1)=(q+1)/(q+3)), with maximum
[
\left(\frac{q+1}{q+3}\right)^a\frac{2}{q+3}.
]
Consequently
[
\boxed{
(\lambda-\tfrac14)_+^{q+1}|\Omega|^2
\le C_q |\nabla W|_F^{q+3},
\quad
C_q=\frac4{q+3}
\left(\frac{2(q+1)}{3(q+3)}\right)^{(q+1)/2}.
}
\tag{1}
]
This strictly sharpens the elementary pointwise factor (2(2/3)^{(q+1)/2}) used in the general-order note, by using the orthogonal symmetric/skew decomposition and optimizing their relative magnitudes. Equality in the scalar optimization requires (s:k=(q+1):2), as well as saturation of the trace-free eigenvalue estimate.

## 3. Improved Sobolev closure

The threshold integration in the related real-order hierarchy gives, for (q>0),
[
\overline{\int(\lambda-\tfrac14)_+^{q+1}|\Omega|^2}
\ge\frac{(\nu A)^{q+1}}{B^q}.
]
For (0<q\le3), interpolate (L^{q+3}) between (L^2) and (L^6), and use the same sharp Sobolev constant (C_S=2^{2/3}/(\sqrt3\pi^{2/3})) as in the parent note. This gives
[
\overline{\int|\nabla W|^{q+3}}
\le C_S^{3(q+1)/2}
X_*^{(3-q)/2}Y_*^{3(q+1)/2}.
]
Combining with (1):
[
\boxed{
\frac{(\nu A)^{q+1}}{B^q}
\le C_q C_S^{3(q+1)/2}
X_*^{(3-q)/2}Y_*^{3(q+1)/2},
\quad0<q\le3.
}
\tag{2}
]
This improves the constant in the corresponding real-order closure without changing its hypotheses or exponents.

## 4. Useful exact special cases

- (q=1): (C_1=1/3), recovering the sharper quadratic symmetric/skew estimate already recorded in `SOBOLEV_STRAIN_MOMENT_CLOSURE.md`.
- (q=2): (C_2=\frac45(\frac25)^{3/2}), improving the crude cubic pointwise coefficient.
- (q=3): (C_3=\frac{32}{243}), and the (X_*) exponent vanishes:
[
\frac{(\nu A)^4}{B^3}
\le\frac{32}{243}C_S^6Y_*^6
=\frac{512}{6561\pi^4}Y_*^6.
]
The last equality uses (C_S^6=16/(27\pi^4)).

## 5. Scope

The result is a pointwise algebraic sharpening plus a conditional Sobolev consequence. It does not show that a candidate profile exists, does not verify the external numerical certificate, and does not prove finite-time blow-up. A valid application still requires the exact profile hypotheses, averaged enstrophy identity, decay/cutoff justifications, and finite (X_*,Y_*,A,B) quantities.
