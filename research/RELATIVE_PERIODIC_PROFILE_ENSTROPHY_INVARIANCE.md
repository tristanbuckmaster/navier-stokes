# Relative-periodic invariance of self-similar profile balances

**Date:** 2026-12-05
**Status:** conditional analytic extension of the periodic-profile identities; not a profile-existence or blow-up theorem.
**Target:** smooth unforced 3D incompressible Navier–Stokes profiles on \(\mathbb R^3\).

## 1. Relative periodicity is the natural recurrence

Let \(W(s,y)\) solve the backward self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
A discretely self-similar profile need not satisfy \(W(s+S,y)=W(s,y)\). The recurrence in the theorem's profile hypothesis is
\[
\boxed{W(s+S,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad S>0,}
\]
where \(Q\) is a fixed orthogonal isometry. It may be a proper rotation or an orientation-reversing reflection. This is relative periodicity: the profile returns after one similarity-time period modulo an orthogonal spatial symmetry. This is precisely the symmetry allowed by PeriodicSimilarityProfileExists in lean/README.md and by lean/NOTICE, which explicitly permits orientation-reversing isometries.

Assume the profile is smooth and has enough spatial decay, uniformly on a period, for the integrations by parts and changes of variables below. These are hypotheses of this note, not properties established here for any particular numerical profile.

## 2. Covariance of vorticity, strain and derivatives

Set
\[
A=\nabla W,\qquad
S_W=\tfrac12(A+A^T),\qquad
\Omega=\nabla\times W.
\]
Differentiating the recurrence gives
\[
A(s+S,y)=Q A(s,Q^Ty)Q^T,
\qquad
S_W(s+S,y)=Q S_W(s,Q^Ty)Q^T.
\]
For \(Q\in O(3)\), curl transforms as an axial vector:
\[
\Omega(s+S,y)=\det(Q)\,Q\Omega(s,Q^Ty).
\]
The determinant is the pseudovector sign under reflections. It is essential in the vector identity, but it disappears from quadratic enstrophy and stretching expressions because \(\det(Q)^2=1\). Similarly,
\[
\nabla\Omega(s+S,y)
=\det(Q)\,Q[\nabla\Omega(s,Q^Ty)]Q^T,
\qquad
\Delta W(s+S,y)=Q\Delta W(s,Q^Ty).
\]
The convective derivative transforms as
\[
((W\cdot\nabla)W)(s+S,y)
=Q((W\cdot\nabla)W)(s,Q^Ty).
\]
These identities follow from the chain rule and orthogonality of \(Q\).

The profile operator itself is \(O(3)\)-equivariant. If
\[
W_Q(s,y)=QW(s,Q^Ty),\qquad q_Q(s,y)=q(s,Q^Ty),
\]
then the time derivative, Laplacian, nonlinear transport, similarity drift
and pressure gradient of \((W_Q,q_Q)\) are respectively \(Q\) times the
corresponding terms for \((W,q)\) evaluated at \((s,Q^Ty)\). Also
\(\nabla\cdot W_Q=(\nabla\cdot W)(s,Q^Ty)\). Thus \((W_Q,q_Q)\) solves
the same profile equation whenever \((W,q)\) does. The recurrence is a
relative orbit under a symmetry of the autonomous profile equation, not an
additional forcing term.
## 3. Scalar functionals are genuinely periodic

Lebesgue measure is invariant under \(y=Qz\), and orthogonal matrices preserve Euclidean and Frobenius norms. Consequently, each of the following scalar quantities is \(S\)-periodic:
\[
G(s)=\|\Omega(s)\|_2^2,
\qquad D(s)=\|\nabla\Omega(s)\|_2^2,
\]
\[
X(s)^2=\|\nabla W(s)\|_2^2,
\qquad H(s)=\|\Delta W(s)\|_2^2,
\]
\[
T(s)=\int_{\mathbb R^3}\Omega\cdot S_W\Omega\,dy,
\qquad
N(s)=\int_{\mathbb R^3}(W\cdot\nabla)W\cdot(-\Delta W)\,dy.
\]
For example,
\[
G(s+S)=\int|\det(Q)Q\Omega(s,Q^Ty)|^2dy
=\int|\Omega(s,z)|^2dz=G(s).
\]
For the stretching functional, both vorticity factors contribute the same determinant sign:
\[
T(s+S)=\int(\det Q\,Q\Omega)\cdot(QS_WQ^T)(\det Q\,Q\Omega)\,dy=T(s).
\]
The same change of variables proves the other assertions. In particular, \(G(s+S)=G(s)\), even though \(W(s+S,\cdot)\) need not equal \(W(s,\cdot)\).

For divergence-free fields with the stated decay,
\[
\|\Omega\|_2^2=\|\nabla W\|_2^2,
\qquad
\|\nabla\Omega\|_2^2=\|\Delta W\|_2^2.
\]
The relative-periodic recurrence therefore supplies exactly the endpoint closure needed by the enstrophy argument.

## 4. Period-averaged vorticity identity

The vorticity-form profile equation and its enstrophy pairing give
\[
\frac12G'(s)+\nu D(s)-T(s)+\frac14G(s)=0.
\]
Integrate from any \(s_0\) to \(s_0+S\). Since \(G(s_0+S)=G(s_0)\), the endpoint term vanishes and
\[
\boxed{
\frac1S\int_{s_0}^{s_0+S}T(s)\,ds
=
\nu\frac1S\int_{s_0}^{s_0+S}D(s)\,ds
+\frac14\frac1S\int_{s_0}^{s_0+S}G(s)\,ds.}
\]
Equivalently,
\[
\boxed{\overline{\int\Omega\cdot S_W\Omega}
=\nu\,\overline{\|\nabla\Omega\|_2^2}
+\frac14\,\overline{\|\Omega\|_2^2}.}
\]
Thus the positive mean vortex-stretching requirement remains valid for relative-periodic profiles. No assumption that the vector field itself is periodic is needed.
## 5. Consequence for maximum-amplitude and strain bounds

Because \(X(s)^2=\|\nabla W(s)\|_2^2\) is continuous and \(S\)-periodic, it attains a maximum on every similarity-time period. Therefore any argument that uses only:

1. the pointwise-in-\(s\) profile enstrophy identity;
2. periodic closure of \(X(s)^2\) or \(G(s)\);
3. spatial inequalities at a maximizing time;

continues to hold under the relative-periodic recurrence above.

In particular, the maximum-enstrophy argument and any strain-form stretching estimates derived from this identity do not require literal periodicity of \(W\). Their temporal hypothesis can be weakened to relative periodicity under a fixed orthogonal isometry, including orientation-reversing symmetries. Their other assumptions, including smoothness, spatial decay, integrability and the chosen Gagliardo–Nirenberg constant, remain unchanged.

This is useful for the proposed discretely self-similar construction: it removes a mismatch between a rotation-modulo recurrence and estimates previously stated for strictly periodic profiles.

## 6. Exact Fourier regression

The companion script check_relative_periodic_profile_invariance.py uses finite Fourier series with Gaussian-rational coefficients. It checks exactly, without floating-point quadrature:

- divergence-free structure of a manufactured three-component periodic field;
- equality of the gradient and vorticity stretching contractions;
- the integrated Betchov identity;
- the two quadratic curl/gradient norm identities;
- covariance of curl and strain under two proper quarter-turn rotations and one orientation-reversing reflection, including the determinant sign in the curl transformation;
- invariance of the scalar enstrophy, dissipation and stretching integrals under all three orthogonal maps.

For the chosen field
\[
W=(\sin y,\ \sin x,\ \sin y+\sin(x+y)),
\]
the normalized torus averages are
\[
\langle\Omega_i\Omega_j\partial_jW_i\rangle=-\frac14,
\qquad
\langle(W\cdot\nabla)W\cdot(-\Delta W)\rangle=\frac14,
\]
\[
\langle\operatorname{tr}(S_W^3)\rangle=\frac3{16},
\qquad
\langle|\Omega|^2\rangle=\langle|\nabla W|^2\rangle=\frac52,
\]
\[
\langle|\nabla\Omega|^2\rangle
=\langle|\Delta W|^2\rangle=\frac72.
\]
These exact values provide a nonzero-stretching sign check as well as a rotation-covariance regression.

The Fourier test is an algebraic regression on the torus. It is not a PDE solution, does not prove the spatial-decay hypotheses on \(\mathbb R^3\), and does not replace an interval-arithmetic certificate.

## 7. Scope and remaining proof obligations

This extension proves that relative periodicity is sufficient for the scalar period closure used by the existing enstrophy and maximum-amplitude arguments. It does not:

- establish existence of a relative-periodic profile;
- verify the Alpöge–Buckmaster numerical certificate;
- establish the profile's smoothness or spatial decay;
- prove nonlinear stability or localization to smooth finite-energy initial data;
- establish finite-time blowup for Navier–Stokes.

The theorem's formal profile hypothesis already permits a fixed linear isometry, including reflections. The remaining mathematical dependency is to verify that the candidate profile satisfies the required spatial estimates and that its integrations by parts (or corresponding cutoff limits) are justified.
