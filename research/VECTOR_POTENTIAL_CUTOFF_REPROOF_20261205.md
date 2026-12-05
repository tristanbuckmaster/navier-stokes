# Independent re-derivation of the vector-potential cutoff

**Date:** 2026-12-05
**Source:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, revision ad53419, Section 5.1, equations (5.1)–(5.2).
**Status:** independent derivation of the whole-space localization estimate, conditional on the assumed recurrent profile.
**Scope:** verifies the solenoidal cutoff and its homogeneous (H^1) error; does not verify the profile certificate or the main blow-up claim.

## 1. Assumptions and notation

Let (u^*(t,x)) be a smooth divergence-free reference solution on
(0\leq t<1), with
[
|u^*(t,x)|\leq \frac{C_0}{|x|+a},
\qquad
|\nabla u^*(t,x)|\leq \frac{C_1}{(|x|+a)^2},
\qquad a=\sqrt{1-t}.
]
These are the Eulerian bounds obtained from the profile bounds
(|W(s,y)|\lesssim(1+|y|)^{-1}) and
(|\nabla W(s,y)|\lesssim(1+|y|)^{-2}).

All constants below may depend on (C_0,C_1) and the fixed cutoff,
but not on (t\in[0,1)) or on the cutoff radius (R>0).
Write (\rho=|x|).

## 2. Vector potential and exact solenoidality

Define
[
A(t,x)=\int_0^1 \sigma\,u^*(t,\sigma x)\times x\,d\sigma.
\tag{1}
]
For a divergence-free field (u), the vector identity
[
\nabla_x\times\bigl[\sigma u(t,\sigma x)\times x\bigr]
=\partial_\sigma\bigl[\sigma^2u(t,\sigma x)\bigr]
\tag{2}
]
holds. Integrating (2) from (0) to (1) gives
[
\nabla\times A(t,x)=u^*(t,x),
\tag{3}
]
since (\sigma^2u^*(t,\sigma x)\to0) as \(\sigma\downarrow0\).
Thus (A) is a genuine vector potential, not merely a formal
antiderivative.

Choose (\eta\in C_c^\infty(\mathbb R^3)) with
\(\eta=1\) on (B_{1/2}\) and \(\eta=0\) outside (B_1\), and put
\(\eta_R(x)=\eta(x/R)\). Set
[
\bar u(t,x)=\nabla\times(\eta_R(x)A(t,x)).
\tag{4}
]
Then (\nabla\cdot\bar u=0) identically,
\(\bar u=u^*\) on (B_{R/2}), and \(\bar u=0\) outside (B_R).
For each (t<1), \(\bar u(t)\) is smooth and compactly supported.

## 3. Uniform bounds for the potential

For (0\leq\sigma\leq1), (\rho\geq0), and (a>0),
[
\frac{\sigma}{\sigma\rho+a}\leq\frac1{\rho+a},
\qquad
\frac{\sigma^2}{(\sigma\rho+a)^2}
\leq\frac1{(\rho+a)^2}.
\tag{5}
]
The first inequality follows from \(\sigma a\leq a\); the second is
its square. Therefore
[
|A(t,x)|
\leq C_0\rho\int_0^1\frac{\sigma}{\sigma\rho+a}\,d\sigma
\leq C_0\frac{\rho}{\rho+a}
\leq C_0.
\tag{6}
]

Differentiating (1) under the integral gives, for each coordinate (j),
[
\partial_j A
=\int_0^1\left[
\sigma^2(\partial_j u^*)(t,\sigma x)\times x
+\sigma u^*(t,\sigma x)\times e_j
\right]d\sigma.
\tag{7}
]
Using (5),
[
|\nabla A(t,x)|
\leq C_0\int_0^1\frac{\sigma}{\sigma\rho+a}\,d\sigma
+C_1\rho\int_0^1\frac{\sigma^2}{(\sigma\rho+a)^2}\,d\sigma
\leq\frac{C_0+C_1}{\rho+a}.
\tag{8}
]
These estimates are uniform as (t\uparrow1); no lower bound on (a)
is needed.

## 4. Homogeneous (H^1) error of the cutoff

Expanding the curl in (4) gives
[
\bar u-u^*
=(\eta_R-1)u^*+\nabla\eta_R\times A.
\tag{9}
]
On the transition annulus (R/2\leq\rho\leq R), (6)–(8), the
profile bounds, and the fixed cutoff derivative bounds imply
[
|u^*|+|\nabla\eta_R||A|\lesssim R^{-1},
\qquad
|\nabla u^*|+|\nabla^2\eta_R||A|
+|\nabla\eta_R||\nabla A|\lesssim R^{-2}.
\tag{10}
]
Consequently,
[
|\bar u-u^*|\lesssim R^{-1},
\qquad
|\nabla(\bar u-u^*)|\lesssim R^{-2}
\quad (R/2\leq\rho\leq R).
\tag{11}
]
The error vanishes on (B_{R/2}). Outside (B_R), it equals
\(-u^*\), so \(|\nabla(\bar u-u^*)|\lesssim\rho^{-2}\).
Since the annulus has volume (O(R^3)),
[
\begin{aligned}
\|\nabla(\bar u-u^*)\|_2^2
&\lesssim R^{-4}|B_R\setminus B_{R/2}|
+\int_{|x|\geq R}|x|^{-4}\,dx\\
&\lesssim R^{-1}+\int_R^\infty\rho^{-2}\,d\rho
\lesssim R^{-1}.
\end{aligned}
\]
Thus
[
\boxed{\|\bar u(t)-u^*(t)\|_{\dot H^1}
\leq C R^{-1/2}.}
\tag{12}
]

## 5. Finite kinetic energy of the cutoff datum

On (B_{R/2}), \(\bar u=u^*\), and
[
\int_{B_{R/2}}|u^*|^2dx
\lesssim\int_0^{R/2}\frac{\rho^2}{(\rho+a)^2}\,d\rho
\leq R/2.
\tag{13}
]
On the transition annulus, (6), (9), and
\(|\nabla\eta_R|\lesssim R^{-1}\) give
\(|\bar u|\lesssim R^{-1}\), hence an (O(R)) contribution to
the squared (L^2) norm. Outside (B_R), \(\bar u=0\). Therefore
[
\boxed{\|\bar u(t)\|_2\leq C R^{1/2}.}
\tag{14}
]
The growth in (14) is harmless: the perturbative smallness required
for the whole-space stability argument is in \(\dot H^1\), as in
(12), not in \(L^2\). Compact support gives finite kinetic energy
for each fixed (R).

## 6. How the estimate enters the blow-up construction

At similarity time zero, \(u^*(0,\cdot)=W(0,\cdot)\) when the
blow-up time is normalized to one. Choose (R) so large that
\(C R^{-1/2}\leq\varepsilon_0\), where \(\varepsilon_0\) is the
smallness threshold in Proposition 2.1. Then
\(w_0=\bar u(0)\) is smooth, compactly supported and divergence-free,
and (12) places it in the required \(\dot H^1\)-neighborhood of
\(W(0)\).

The finite-codimensional stability argument supplies a correction
\(\gamma\) in a fixed finite-dimensional space (E) of smooth,
compactly supported, divergence-free fields. The datum
\(u_0=w_0+\gamma\) is therefore again smooth, compactly supported
and divergence-free. The nonlinear perturbation argument then evolves
an exact unforced solution near the reference solution (u^*\).
The cutoff is applied only to the initial datum in the whole-space
argument; it is not a time-dependent approximate solution and creates
no forcing term in the PDE.

This distinction matters. On the torus, the paper periodizes a
time-dependent cutoff of the reference field. Its equation residual
and the transfer of the linear inverse require the separate estimates
in Section 6 (including the (O(L^{-1/2})) weighted-gradient errors).
The whole-space estimate (12) alone does not prove the periodic result.

## 7. Relation to the alternative Bogovskii cutoff estimate

A separate research note considered multiplying (W) by a scalar
cutoff and correcting the resulting divergence defect with a
Bogovskii right inverse on an annulus. That is a possible kinematic
route, provided the annular mean-zero condition and the scaled
right-inverse bounds are verified. It is not the localization used in
Section 5.1 of the paper.

The vector-potential construction above is more direct for this
particular profile: it preserves incompressibility identically by
taking a curl and gives the exact homogeneous-(H^1) error needed by
Proposition 2.1. It also clarifies why the (L^2) norm of the cutoff
datum is allowed to grow like (R^{1/2}): the contraction is posed in
the homogeneous (H^1)/Sobolev space, not in a small-(L^2) ball.

## 8. What is verified and what remains open

This derivation independently checks the following conditional step:
[
\text{smooth recurrent profile with (1.3)}
\Longrightarrow
\text{smooth compactly supported solenoidal }w_0
\text{ with }
\|w_0-W(0)\|_{\dot H^1}\leq\varepsilon_0.
]
It verifies the vector-potential identity, the uniform potential
bounds, the cutoff support/divergence properties, and the two estimates
in (5.2), under the stated pointwise profile bounds.

It does **not** establish that the recurrent profile exists. In
particular, it does not supply the missing numerical certificate,
verify the Appendix B inequalities, rebuild the patched Lean package,
or validate the paper-to-Lean statement correspondence. It also does
not replace the torus residual analysis in Section 6. The main
unforced blow-up claim therefore remains a claim under independent
verification, not a theorem independently established by this note.

## References

- Alpöge and Buckmaster, *Finite-time blow-up for the Navier–Stokes
  equations*, 20 November 2026 revision, repository
  `tristanbuckmaster/navier-stokes`, Section 5.1, equations (5.1)–(5.2);
  Proposition 2.1 and Section 6 for the separate torus argument.
- Repository: https://github.com/tristanbuckmaster/navier-stokes
- The profile assumptions are equations (1.2)–(1.3); the physical
  bounds used here follow from equation (1.4).

## 9. Exact-rational regression

The pointwise inequalities used above admit explicit nonnegative gaps:
\[
\frac1{\rho+a}-\frac{\sigma}{\sigma\rho+a}
=\frac{a(1-\sigma)}{(\rho+a)(\sigma\rho+a)}\geq0,
\]
\[
\frac1{(\rho+a)^2}-\frac{\sigma^2}{(\sigma\rho+a)^2}
=\frac{a(1-\sigma)(2\sigma\rho+a(1+\sigma))}
{(\sigma\rho+a)^2(\rho+a)^2}\geq0,
\]
and
\[
\frac1{\rho+a}-\frac{\rho}{(\rho+a)^2}
=\frac{a}{(\rho+a)^2}\geq0.
\]
These factorizations prove the required comparisons for every
\(\rho\geq0\), \(a>0\), and \(0\leq\sigma\leq1\).
The companion script checks the identities using exact
\`fractions.Fraction\` arithmetic on a finite rational grid:
\`python3 -B research/check_vector_potential_cutoff_bounds.py\`.

Validation on this checkout: **PASS**, 84,318 exact-rational identity
checks. The finite grid is a regression check, not the proof; the
factorizations above establish the inequalities on the full continuous
parameter range.
