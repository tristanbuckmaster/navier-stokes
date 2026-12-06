# Backward-DSS vorticity enstrophy balance and residual-corrected strain bound

**Date:** 2026-12-06
**Status:** exact necessary identity under stated smoothness, decay and relative-periodicity assumptions. This is a profile audit condition, not a profile-existence theorem or a blow-up proof.

## Profile equation and residual

Consider the backward similarity-profile equation in three dimensions:
[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
]
The profile may be periodic up to a fixed spatial rotation after a period (P>0):
[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in SO(3).
]
Define
[
\omega=\nabla\times W,\qquad
S_W=\frac12(\nabla W+(\nabla W)^T).
]
For an approximate profile, define its pressure-free vorticity residual
[
\mathcal E(W)=\nabla\times\left(
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W
\right).
]
The pressure is absent because its curl is zero. An exact profile has (\mathcal E(W)=0).

Assume (W) is smooth, divergence-free and relative-periodic, with enough spatial decay to justify the integrations by parts below. A sufficient working class is (\omega\in L^2_sH^1_y), bounded (\nabla W), and decay such as (W=O(|y|^{-1})), (\omega=O(|y|^{-2})), with the corresponding boundary fluxes vanishing. These hypotheses are consistent with the candidate profile's stated (W=O(|y|^{-1})), (\nabla W=O(|y|^{-2})) bounds, provided the required second-derivative decay is also verified.

## Vorticity equation

For divergence-free (W),
[
\nabla\times((y\cdot\nabla)W)
=\omega+(y\cdot\nabla)\omega,
]
and
[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W.
]
Taking the curl of the profile equation therefore gives
[
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
-\Delta\omega+(W\cdot\nabla)\omega
-(\omega\cdot\nabla)W=\mathcal E(W).
]

## Enstrophy identity

Take the (L^2(\mathbb R^3)) inner product with \(\omega\). The terms are:

[
\int \omega\cdot\partial_s\omega
=\frac12\frac{d}{ds}\|\omega\|_2^2,
]
[
\int \omega\cdot\left(\omega+\frac12(y\cdot\nabla)\omega\right)
=\|\omega\|_2^2+\frac14\int y\cdot\nabla|\omega|^2
=\left(1-\frac34\right)\|\omega\|_2^2
=\frac14\|\omega\|_2^2,
]
[
-\int \omega\cdot\Delta\omega=\|\nabla\omega\|_2^2,
\qquad
\int \omega\cdot(W\cdot\nabla)\omega=0.
]
Finally,
[
\omega\cdot((\omega\cdot\nabla)W)
=\omega^T S_W\omega,
]
because the antisymmetric part of \(\nabla W\) vanishes when contracted against \(\omega\otimes\omega\).

Consequently, the exact differential identity is
[
\boxed{
\frac12\frac{d}{ds}\|\omega\|_2^2
+\frac14\|\omega\|_2^2
+\|\nabla\omega\|_2^2
=\int_{\mathbb R^3}\omega^T S_W\omega\,dy
+\int_{\mathbb R^3}\omega\cdot\mathcal E(W)\,dy.
}
]

Relative periodicity is sufficient for the period integration: rotations preserve \(\|\omega(s)\|_2\), so \(\|\omega(s+P)\|_2^2=\|\omega(s)\|_2^2\). Integrating over one period yields
[
\boxed{
\frac14\|\omega\|_{L^2([0,P]\times\mathbb R^3)}^2
+\|\nabla\omega\|_{L^2([0,P]\times\mathbb R^3)}^2
=
\int_0^P\!\int\omega^T S_W\omega
+\int_0^P\!\int\omega\cdot\mathcal E(W).
}
]
For a divergence-free decaying field, the Fourier identities \(\|\omega\|_2=\|\nabla W\|_2\) and \(\|\nabla\omega\|_2=\|\Delta W\|_2\) also hold. Hence the exact-profile identity can be evaluated in velocity variables as \(\frac14\|\nabla W\|_{L^2_{s,y}}^2+\|\Delta W\|_{L^2_{s,y}}^2=\int_0^P\!\int\omega^T S_W\omega\).

For an exact profile, the residual term vanishes. Thus the vorticity-weighted mean strain is not free:
[
\frac{\int_0^P\!\int\omega^T S_W\omega}
{\int_0^P\!\int|\omega|^2}
=
\frac14+
\frac{\int_0^P\!\int|\nabla\omega|^2}
{\int_0^P\!\int|\omega|^2}.
]
A nonzero decaying profile has \(\omega\not\equiv0\), and the second quotient is strictly positive.

## Necessary maximum-strain bound

Let
[
M=\operatorname*{ess,sup}_{s,y}\lambda_{\max}(S_W(s,y)),
\quad
A=\|\omega\|_{L^2([0,P]\times\mathbb R^3)},
\quad
B=\|\nabla\omega\|_{L^2([0,P]\times\mathbb R^3)},
\quad
C=\|\mathcal E(W)\|_{L^2([0,P]\times\mathbb R^3)}.
]
Since \(\omega^TS_W\omega\le M|\omega|^2\) and
\(\left|\int\omega\cdot\mathcal E(W)\right|\le AC\), the period identity implies
[
\boxed{M\ge\frac14+\frac{B^2}{A^2}-\frac{C}{A}.}
]
For an exact nonzero profile, (C=0), so (M>1/4). This is a necessary strain-amplification condition. It is not sufficient for profile existence or blow-up.

If the certificate supplies an (H^1) bound for a pressure-free vector residual \(R\) with \(\mathcal E(W)=\nabla\times R\), then
\(C\le\|\nabla R\|_{L^2}\) (for decaying fields). The inequality can therefore be evaluated using certified bounds on \(A\), \(B\), the residual derivative and the maximum strain.

## How to use this in the certificate audit

1. Reconstruct \(\omega\) and \(S_W\) from the approximate profile.
2. Obtain rigorous enclosures for \(A\), \(B\), and \(C\).
3. Obtain a rigorous upper bound for \(M\), or directly enclose the integrated stretching term.
4. Check the residual-corrected inequality with outward-rounded arithmetic.
5. Independently check the period enstrophy identity itself as a consistency equation.

A violation would falsify the proposed approximate profile/certificate data or one of the claimed error bounds. Passing the check is only a necessary consistency result; it does not establish the exact profile.

## Scope

The identity is independent of the C19 symmetry and of the choice of pressure gauge. It uses the original unforced DSS profile equation. It does not use the forced construction, Euler, a reduced model, or weak-solution nonuniqueness. The polynomial regression below checks the local curl and strain algebra exactly; the spatial integration-by-parts and decay requirements remain analytical hypotheses stated above.
