# Strain-form sharpening of the periodic-profile stretching bound

**Date:** 2026-12-05  
**Status:** conditional analytic sharpening; depends on the same smoothness, periodicity and spatial-decay hypotheses as the profile enstrophy identity. Not a blow-up theorem.

## 1. Betchov identity

Let (A=
abla W), (S=(A+A^T)/2), and (Omega=(A-A^T)/2). Let
(omega=\nabla\times W). For divergence-free fields, (S) is symmetric
and trace-free, and
[
\Omega^2=\frac14(\omega\otimes\omega-|\omega|^2 I).
]
The nonlinear term in the gradient-enstrophy identity is
[
N(W)=\int A_{ij}A_{ik}A_{kj}\,dy
=\int\operatorname{tr}(A^T A^2)\,dy.
]
Expanding (A=S+\Omega), using symmetry/skew-symmetry and
\(\operatorname{tr}S=0\), gives
[
\operatorname{tr}(A^T A^2)
=\operatorname{tr}(S^3)-\frac14\omega\cdot S\omega.
]
The vorticity formulation gives independently
\(N(W)=-\int\omega\cdot S\omega\,dy\). Equating the two
representations yields the Betchov identity
[
\boxed{\int\operatorname{tr}(S^3)\,dy
=-\frac34\int\omega\cdot S\omega\,dy,\qquad
N(W)=\frac43\int\operatorname{tr}(S^3)\,dy.}
]
All equalities require the relevant integrals and boundary terms to be
justified; they are not pointwise identities after integration.

## 2. Sharp pointwise cubic bound for symmetric trace-free strain

If the eigenvalues of (S) are (\lambda_1,\lambda_2,\lambda_3), then
their sum is zero. The constrained inequality
[
|\lambda_1^3+\lambda_2^3+\lambda_3^3|
\leq \frac1{\sqrt6}
(\lambda_1^2+\lambda_2^2+\lambda_3^2)^{3/2}
]
follows by maximizing the cubic subject to zero sum and fixed sum of
squares. Equality occurs when two eigenvalues coincide, for example
\((2a,-a,-a)\). Consequently,
[
|N(W)|\leq \frac4{3\sqrt6}\|S\|_3^3.
]

## 3. Exact strain norm relations and interpolation

For divergence-free (W) with sufficient decay, integration by parts (or
Fourier transform) gives
[
\|S\|_2^2=\frac12\|\nabla W\|_2^2,\qquad
\|\nabla S\|_2^2=\frac12\|\Delta W\|_2^2.
]
Apply the scalar Gagliardo–Nirenberg inequality to (|S|), using
\(|\nabla|S||\leq|\nabla S|\):
[
\|S\|_3\leq C_{GN}\|S\|_2^{1/2}\|\nabla S\|_2^{1/2}
=\frac{C_{GN}}{\sqrt2}
\|\nabla W\|_2^{1/2}\|\Delta W\|_2^{1/2}.
]
Combining the estimates,
[
\boxed{|N(W)|\leq
\frac{C_{GN}^3}{3\sqrt3}
\|\nabla W\|_2^{3/2}\|\Delta W\|_2^{3/2}.}
]
This improves the generic tensor estimate by the exact factor
\(3\sqrt3\), with the same scalar (C_{GN}) convention.

## 4. Improved necessary amplitude threshold

At a maximum of (X(s)=\|\nabla W(s)\|_2) over one period, the enstrophy
identity and the sharpened estimate imply
[
\nu Y_*^2+\frac14X_*^2
\leq \frac{C_{GN}^3}{3\sqrt3}X_*^{3/2}Y_*^{3/2},
\qquad Y_* = \|\Delta W(s_*)\|_2.
]
Minimizing in (r=Y_*/X_*>0), as in the preceding threshold note, gives
[
\boxed{\max_s\|\nabla W(s)\|_2
\geq \frac{3\sqrt3}{C_{GN}^3}
\left(\frac{4\nu}{3}\right)^{3/4}.}
]
This is (3\sqrt3) times the earlier threshold. It is a necessary
condition, not a contradiction or an existence result. An explicit admissible scalar constant is supplied by EXPLICIT_SHARP_SOBOLEV_STRAIN_THRESHOLD.md. It yields the necessary threshold max_s ||grad W(s)||_2 >= 3 sqrt(6) pi nu^(3/4); this is not claimed optimal under the strain compatibility constraints.

## 5. Verification and scope

`check_strain_stretching_bound.py` checks the trace-free matrix inequality
exactly on rational test matrices (including its equality case), verifies
the coefficient arithmetic, and numerically checks the integrated Betchov
identity on a manufactured smooth periodic divergence-free Fourier field.

The periodic Fourier experiment is a regression diagnostic, not a proof of
the integration-by-parts identities. The analytic derivation above is the
proof obligation. The explicit Sobolev constant reduction is checked separately
by check_explicit_sharp_sobolev_threshold.py using exact rational exponents. Smoothness, periodicity in similarity time, spatial decay,
and all integrability assumptions remain hypotheses. The result does not
establish that the Alpöge–Buckmaster profile satisfies these hypotheses.
