# General orthogonal-isometry Floquet defect

**Date:** 2026-12-07  
**Status:** exact finite-dimensional conditional lemma; no profile existence or blow-up claim.  
**Motivation:** the Lean profile hypothesis uses a linear isometry (R\in O(3)), not explicitly (R\in SO(3)). See `lean/Challenge.lean`, definitions `PeriodicSimilarityProfileExists` and `WeakPeriodicSimilarityProfileExists`.

## 1. General statement

Let (R\in O(3)), let (F=\ker(R-I)) be its fixed subspace, and let (E=F^\perp). Write (f=f_F+f_E) with the orthogonal projections onto these spaces. Since (R) is orthogonal, (E) is invariant under (R), and (R-I) is invertible on (E). Define
[
\delta(R)=\min\{ |\lambda-1|:\lambda\in\operatorname{spec}_{\mathbb C}(R),\ \lambda\ne1\}>0
]
when (E\ne\{0\}). Also let (\Delta(R)=\max\{|\lambda-1|:\lambda\in\operatorname{spec}_{\mathbb C}(R),\lambda\ne1\}\). Then
[
\delta(R)|f_E|\le |(R-I)f|\le \Delta(R)|f_E|.
]
Thus for a fixed nonidentity isometry, a Floquet boundary term
[
\mathcal F_r=C r^3(R-I)f(r),\qquad C>0,
]
vanishes if and only if
[
r^3|f_E(r)|\longrightarrow0.
]
The fixed-space component (f_F) is invisible to this boundary defect. If (R=I), the defect is identically zero.

For a varying family (R_r), the exact criterion remains (r^3|(R_r-I)f(r)|\to0). A useful sufficient condition is (r^3\delta(R_r)|P_{E_r}f(r)|\to0); it is also necessary up to the upper spectral gap when the ratio (\Delta(R_r)/\delta(R_r)) is uniformly bounded.

## 2. Three-dimensional classification

Every real orthogonal (3\times3) matrix has eigenvalues on the unit circle. The spectrum consists of real eigenvalues (+1) or (-1), together with a conjugate pair (e^{\pm i\theta}) when nonreal eigenvalues occur.

- Proper rotations have spectrum (1,e^{i\theta},e^{-i\theta}) (including limiting special cases). The moving-plane gap is (2|\sin(\theta/2)|), recovering the rotating-DSS criterion.
- A plane reflection has spectrum (1,1,-1); the one-dimensional moving subspace has gap (2).
- The map (-I) has spectrum (-1,-1,-1); the entire space is moving and the gap is (2).
- An improper rotation/reflection can have spectrum (-1,e^{i\theta},e^{-i\theta}); the moving gap is the minimum of (2) and (2|\sin(\theta/2)|).

The distinction matters because the formal profile hypothesis permits all linear isometries. Restricting a general formal isometry to (SO(3)) without an explicit orientation-preserving hypothesis would omit reflection cases.

## 3. Proof

Orthogonality gives (R^*R=I), so (R) is normal over the complexification and admits an orthonormal eigenbasis. On the eigenspace with eigenvalue (lambda\ne1), (R-I) acts by multiplication by (lambda-1), whose modulus lies between (delta(R)) and (Delta(R)). On the eigenvalue-one subspace it vanishes. Summing squared component norms proves both inequalities. The fixed-(R) equivalence follows because both constants are strictly positive and finite.

## 4. Implications for the Navier–Stokes audit

1. Read the actual isometry hypothesis before using an (SO(3))-only Floquet formula.
2. Determine the fixed subspace and moving subspace of the certificate's isometry.
3. Estimate the moving component of the degree-one coefficient, not the full vector indiscriminately.
4. If the isometry is a reflection, use its gap (2) on the anti-invariant component; do not invent a rotation angle.
5. If the theorem later upgrades the isometry to the identity, the Floquet defect disappears, but that upgrade must be tied to the exact theorem and its hypotheses.

This lemma is an audit of the symmetry operator only. It does not establish that the candidate profile has a degree-one tail, that its pressure/source terms satisfy the averaged identity, or that a profile exists.
