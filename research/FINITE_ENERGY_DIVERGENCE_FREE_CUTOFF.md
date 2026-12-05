# Finite-energy divergence-free cutoff of a borderline DSS profile

**Date:** 2026-12-05

**Status:** conditional cutoff lemma with explicit rates; not a blow-up or stability theorem
**Target:** the profile-to-finite-energy-data step in the unforced DSS construction.

## 1. Problem

Suppose a smooth divergence-free profile on R³ satisfies
\[
|W(y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(y)|\le C_1(1+|y|)^{-2}.
\tag{1}
\]
The gradient is square-integrable, but the upper bound on W alone does not
decide whether W belongs to L². A two-sided nonzero 1/|y| tail would fail
to be in L². In either case, a finite-radius cutoff should produce
finite-energy data while remaining close in the homogeneous Sobolev norm
used by the profile stability argument.

The naive cutoff \(\chi_R W\) is not divergence-free:
\[
\nabla\cdot(\chi_R W)=\nabla\chi_R\cdot W.
\]
The missing step is an exact divergence correction, not merely a small
divergence error.

## 2. Naive cutoff estimate

Fix \(\chi\in C_c^\infty(B_2)\), with \(\chi=1\) on B₁, and set
\(\chi_R(y)=\chi(y/R)\). Let \(U_R=\chi_R W\). Then
\[
\nabla(U_R-W)=(\chi_R-1)\nabla W+W\otimes\nabla\chi_R.
\]
For R≥1, the tail and annular terms satisfy
\[
\begin{aligned}
\|(1-\chi_R)\nabla W\|_2^2
&\le C C_1^2\int_R^\infty r^2(1+r)^{-4}\,dr
\le C C_1^2 R^{-1},\\
\|W\otimes\nabla\chi_R\|_2^2
&\le C C_0^2 R^{-2}
\int_R^{2R}r^2(1+r)^{-2}\,dr
\le C C_0^2 R^{-1}.
\end{aligned}
\]
Thus
\[
\|\nabla(U_R-W)\|_2\le C(C_0+C_1)R^{-1/2}.
\tag{2}
\]
The constants depend on the fixed cutoff, not on R.

## 3. Exact divergence correction

The divergence defect
\[
g_R=\nabla\chi_R\cdot W
\]
is smooth and supported in the annulus \(A_R=\{R<|y|<2R\}\).
It has zero mean:
\[
\int_{B_{3R}}g_R\,dy
=\int_{\mathbb R^3}\nabla\cdot(\chi_R W)\,dy=0,
\]
because \(\chi_R W\) is compactly supported.

Use a Bogovskii right inverse on the ball \(B_{3R}\):
\[
V_R=\mathcal B_{B_{3R}}g_R\in H_0^1(B_{3R};\mathbb R^3),\qquad
\nabla\cdot V_R=g_R,
\]
with the scale-invariant estimate
\[
\|\nabla V_R\|_2\le C_B\|g_R\|_2.
\tag{3}
\]
Since \(|\nabla\chi_R|\le C_\chi/R\) and
\(|W|\le C C_0/R\) on \(A_R\),
\[
\|g_R\|_2^2\le C C_0^2 R^{-1},
\qquad
\|\nabla V_R\|_2\le C C_0 R^{-1/2}.
\tag{4}
\]
The constant \(C_B\) is independent of R: \(B_{3R}\) is a dilation of
the fixed ball \(B_3\), and both sides of (3) scale by \(R^{-1/2}\).

Set
\[
W_R=U_R-V_R.
\]
Then \(W_R\in H_0^1(B_{3R})\), is compactly supported after zero
extension, and is exactly divergence-free in distributions. Combining
(2) and (4),
\[
\boxed{\|\nabla(W_R-W)\|_2\le C(C_0+C_1)R^{-1/2}.}
\tag{5}
\]
## 4. Finite kinetic energy and smooth data

For every finite R,
\[
\|U_R\|_2^2
\le C C_0^2\int_0^{2R}r^2(1+r)^{-2}\,dr
\le C C_0^2 R.
\]
Poincare on \(B_{3R}\) and (4) give
\[
\|V_R\|_2\le C R\|\nabla V_R\|_2
\le C C_0 R^{1/2}.
\]
Consequently
\[
\boxed{\|W_R\|_2^2\le C C_0^2 R<\infty.}
\tag{6}
\]
Thus the cutoff data have finite kinetic energy for each finite R, even
when the uncut profile is not in L². The energy upper bound grows at most
linearly with the cutoff radius; no uniform-in-R energy bound is claimed.

The zero extension of \(W_R\) is in \(H^1(\mathbb R^3)\), compactly
supported, and distributionally divergence-free. Let \(\rho_\epsilon\)
be a standard mollifier and set
\[
W_R^\epsilon=\rho_\epsilon*W_R.
\]
Convolution preserves divergence, gives
\(W_R^\epsilon\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), and
\(W_R^\epsilon\to W_R\) in H¹ as \(\epsilon\downarrow0\). For any
\(\delta>0\), choose \(\epsilon\) so that
\[
\|\nabla(W_R^\epsilon-W_R)\|_2<\delta.
\]
Then
\[
\|\nabla(W_R^\epsilon-W)\|_2
\le C(C_0+C_1)R^{-1/2}+\delta.
\tag{7}
\]
This gives smooth compactly supported divergence-free approximants in
\(\dot H^1\).

## 5. Consequence for a stability threshold

If a profile stability theorem accepts perturbations of size
\(\varepsilon_*>0\) in \(\dot H^1\), the cutoff part of the error can be
made smaller than \(\varepsilon_*/2\) by choosing
\[
R\ge \left(\frac{2C(C_0+C_1)}{\varepsilon_*}\right)^2,
\]
and then choosing \(\delta<\varepsilon_*/2\) in the mollification step.

This only establishes the cutoff approximation. It does **not** handle
finite-codimensional unstable modes, parameter modulation, nonlinear
stability, or the subsequent Navier–Stokes evolution. If the stability
theorem requires an adjustment in an unstable subspace, that adjustment
must be performed separately using admissible divergence-free
directions; it cannot be inferred from (5).

## 6. Conditional torus rescaling audit

Suppose a solution \(v(s,z)\) has already been constructed on the
period-L torus \(\mathbb T_L^3\), with blow-up time \(T_v\). Define
\[
u(t,x)=L\,v(L^2t,Lx),\qquad x\in\mathbb T_1^3.
\]
Navier–Stokes scaling gives a solution on the unit torus with
\(T_u=T_v/L^2\). Its gradient norm obeys
\[
\|\nabla_xu(t)\|_{L^2(\mathbb T_1^3)}
=L^{1/2}\|\nabla_zv(L^2t)\|_{L^2(\mathbb T_L^3)}.
\]
If
\(\|\nabla v(s)\|_2\asymp(T_v-s)^{-1/4}\), then
\[
L^{1/2}(T_v-L^2t)^{-1/4}
=L^{1/2}\big(L^2(T_u-t)\big)^{-1/4}
=(T_u-t)^{-1/4}.
\]
The \(\dot H^1\) blow-up exponent and its comparison constants are
therefore preserved by this rescaling.

This is only the scaling step **after** a periodic solution with the
claimed blow-up has been obtained. Periodizing whole-space initial data
does not by itself make the resulting torus solution identical to the
whole-space solution: the required localization/periodization stability
argument remains a separate theorem.

## 7. Scope and next audit

The lemma supplies an explicit finite-energy, exactly divergence-free
approximation with \(\dot H^1\) error \(O(R^{-1/2})\). It is a useful
bridge between a borderline-tail profile and compactly supported data,
but it does not prove that the profile exists or that the stability
mechanism succeeds.

Next verify the precise hypotheses and norm of the Bogovskii/stability
operators used in the paper, then check whether the finite-codimensional
parameter correction preserves the compact-support and divergence-free
properties.

**Classification:** conditional functional-analytic cutoff lemma and
exact scaling identity; not a proof of finite-time blow-up.

## 8. Analytic input

The only non-elementary ingredient is the standard Bogovskii right inverse on a ball: for a bounded star-shaped domain B, there is a bounded linear map from L²₀(B) to H¹₀(B; R³) satisfying div B g = g and ||grad B g||₂ ≤ C_B ||g||₂. The scale-invariant form used above follows by dilation. A reference is R. G. Durán, “An elementary proof of the continuity from L²₀(Ω) to H¹₀(Ω)ⁿ of Bogovskii’s right inverse of divergence,” Revista de la Unión Matemática Argentina 53 (2012), 59–78.

## Finite-codimensional stability correction

The cutoff can be moved onto a linear stable slice, or a local finite-codimensional stable manifold, without losing compact support if the finite-dimensional complement is spanned by smooth compactly supported divergence-free fields. The quantitative correction and its (O(\varepsilon^{-2})) energy cost are recorded in `FINITE_CODIMENSIONAL_CUTOFF_STABLE_SLICE.md`. This remains conditional on the actual stability theorem having the required transversality and support properties.