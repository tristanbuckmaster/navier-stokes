# General orthogonal-isometry Floquet defect

**Date:** 2026-12-07  
**Status:** exact finite-dimensional conditional lemma; no profile existence or blow-up claim.  
**Formal motivation:** `lean/Breakdown/Base/Framework.lean` defines `IsOrbit` by (w(s+P)=\rho(w(s))); `lean/Breakdown/Base/Realization.lean` takes the spatial map (R) from `Space ≃ₗᵢ[ℝ] Space), without an explicit determinant-(+1) field.

## 1. General fixed/moving-subspace statement

Let (R\in O(3)), (F=\ker(R-I)), and (E=F^\perp). Orthogonality makes both subspaces invariant, and (R-I) is invertible on (E). Define
\[
\delta(R)=\min_{\lambda\in\operatorname{spec}_{\mathbb C}(R),\,\lambda\ne1}|\lambda-1|,
\quad
\Delta(R)=\max_{\lambda\in\operatorname{spec}_{\mathbb C}(R),\,\lambda\ne1}|\lambda-1|.
\]
When (E\ne\{0\}), both constants are positive and finite. For (f=f_F+f_E),
\[
\boxed{\delta(R)|f_E|\le |(R-I)f|\le\Delta(R)|f_E|.}
\tag{1}
\]
Therefore, for fixed nonidentity (R), a boundary term
\[
\mathcal F_r=C r^3(R-I)f(r),\qquad C>0,
\]
vanishes exactly when (r^3|P_Ef(r)|\to0). The fixed-space component is invisible. If (R=I), the defect vanishes identically.

## 2. Explicit classification of (O(3))

Every (R\in O(3)) falls into one of two cases.

**Proper case, (det R=+1).** There is a unit (+1) eigenaxis (n); on (n^\perp), (R) is a planar rotation by (	heta). Thus
\[
|(R-I)f|^2=4\sin^2(\theta/2)|f_\perp|^2.
\tag{2}
\]

**Improper case, (det R=-1).** There is a unit (-1) eigenvector (n). Its orthogonal plane is invariant and the restriction there is a planar rotation by (	heta). Writing (f=a n+f_\perp),
\[
\boxed{|(R-I)f|^2=4a^2+4\sin^2(\theta/2)|f_\perp|^2.}
\tag{3}
\]
This includes:
- a plane reflection ((	heta=0)): only the normal component moves;
- central inversion ((R=-I,	heta=\pi)): every component moves with factor (2);
- an improper rotoreflection: both the (-1) axis and transverse plane contribute.

The existence of a (-1) eigenvector in the improper case follows from the real cubic characteristic polynomial and (det R=-1). Its orthogonal complement is invariant because (R^Tn=-n); the restriction has determinant (+1), hence is a planar rotation.

## 3. Singular-value interpretation

The singular values of (R-I) are:
- proper: (0,2|\sin(\theta/2)|,2|\sin(\theta/2)|);
- improper: (2,2|\sin(\theta/2)|,2|\sin(\theta/2)|).

In the improper case the (-1)-eigencomponent cannot be hidden by transverse tail decay or phase averaging. The exact moving-subspace criterion (1) remains the clean formulation, including degenerate endpoint cases.

## 4. Exact-rational regression

`check_dss_general_orthogonal_floquet_20261207.py` now tests conjugated rational proper and improper isometries, not only coordinate-axis examples. It verifies (R^TR=I), (det R=\pm1), the distinguished eigenaxis, and formulas (2)–(3) for 4,000 rational matrix/vector cases plus reflection and inversion endpoints.

The checker uses `Fraction` arithmetic and explicit runtime checks rather than Python `assert`, so validation remains active under `python -O` and `python -OO`.

## 5. Navier–Stokes proof obligation

Before applying an (SO(3))-only tail criterion to the formal DSS theorem, either prove that the instantiated spatial isometry is orientation-preserving or use (1)–(3). The actual certificate's symmetry generators and the theorem-to-paper correspondence must determine which case occurs.

This is an audit of the symmetry operator only. It does not show that the candidate profile has a degree-one tail, that its pressure/source terms satisfy the averaged identity, or that a profile exists.
