# NS-07-S34 — Annular Laplacian norm and the pressure logarithm barrier

**Date:** 2026-12-07  
**Parent:** NS-07  
**Evidence level:** R1 exact rescaling / R1 functional obstruction / R2 rational regression  
**Related review targets:** NS-07-S30 (#1442), S31 (#1443), S32 (#1446), S33 (#1448)

## Objective

Close the implication gap between the characteristic-ray tail condition in S32 and the annular moving-frame norm required by S33. Also separate the weaker Case-A estimate from the stronger Case-B estimate, including the pressure contribution.

This note does not assume that a candidate profile satisfies the new hypotheses.

## 1. Exact annular scaling

Let
\[
A_R=\{x:R<|x|<2R\},\qquad A_1=\{z:1<|z|<2\},
\]
and define the moving-frame field
\[
V_R(z)=R W(Rz).
\]
Then
\[
\Delta_z V_R(z)=R^3(\Delta_x W)(Rz).
\]
Changing variables \(x=Rz\) gives the exact identity
\[
\boxed{
\|\Delta_z V_R\|_{L^2(A_1)}
=R^{3/2}\|\Delta W\|_{L^2(A_R)}.
}
\tag{1}
\]

Consequently, the S33 hypotheses have the following direct physical-space meanings:

- **Case A:** \(\|\Delta_z V_R\|_2\le C R\) is equivalent to
  \[
  \boxed{\|\Delta W\|_{L^2(A_R)}\le C R^{-1/2}.}
  \tag{2}
  \]
- **Case B:** \(\|\Delta_z V_R\|_2\le C\) is equivalent to
  \[
  \boxed{\|\Delta W\|_{L^2(A_R)}\le C R^{-3/2}.}
  \tag{3}
  \]

For \(|W|\le C_0 r^{-1}\) and \(|\nabla W|\le C_1r^{-2}\), the rescaled nonlinear term obeys
\[
\|(V_R\cdot\nabla_z)V_R\|_{L^2(A_1)}=O(R^{-3}).
\]
Thus it is not the limiting term in either case.

A pointwise bound \(|\Delta W|\le C r^{-2}\) implies (2); the stronger pointwise bound \(|\Delta W|\le C r^{-3}\) implies (3). These are sufficient conditions, not necessary ones.

## 2. The S32 raywise L1 condition does not imply the S33 annular L2 condition

The characteristic estimate
\[
\sup_{\sigma,\omega}\int_r^\infty
|\Delta W(\sigma+2\log r',r'\omega)|\,dr'
\le C/r
\tag{4}
\]
is a raywise radial L1 bound. It does not, by itself, control the angular-spatial L2 norm on an annulus.

To see the functional obstruction, fix a smooth nonnegative \(\varphi\in C_c^\infty((0,1))\) with \(\int_0^1\varphi=1\), a bounded smooth angular factor \(h\), and \(0<\delta<R/4\). Consider the model source
\[
f_{R,\delta}(r,\omega)
=\frac{1}{R\delta}\,
\varphi\!\left(\frac{r-R}{\delta}\right)h(\omega).
\]
Its radial integral on every ray is \(O(R^{-1})\), so it satisfies the scale of (4) on the shell. But
\[
\|f_{R,\delta}\|_{L^2(A_R)}
\asymp \delta^{-1/2}\|h\|_{L^2(S^2)}
\]
(up to constants depending only on \(\varphi\)). This can be arbitrarily large as \(\delta\downarrow0\), while the raywise L1 bound remains fixed.

This is an abstract source counterexample to the proposed norm implication. It is **not** claimed to be the Laplacian of a Navier–Stokes profile, nor a counterexample to the PDE. It shows that the characteristic estimate must be supplemented by a genuine angular/radial regularity estimate or a direct annular L2 certificate.

A sufficient replacement is precisely (2), or directly the moving-frame condition
\[
\sup_{R\ge R_0}R^{-1}
\|\Delta_z V_R\|_{L^2(A_1)}<\infty.
\]
The stronger Case-B condition is (3).

## 3. Pressure prevents Case B under the currently recorded S31 bound

S31 records
\[
|\nabla q(x)|\lesssim (1+\log |x|)|x|^{-3}.
\]
With \(P_R(z)=R^2q(Rz)\), this yields
\[
|\nabla_zP_R(z)|=R^3|\nabla q(Rz)|
\lesssim 1+\log R
\qquad(z\in A_1).
\tag{5}
\]
Therefore the S31 estimate is compatible with Case A, since \(\log R=O(R)\), but it does **not** establish Case B's uniform \(O(1)\) bound for the full operator \(\mathcal G(V_R)\).

A sufficient route to remove this logarithm is a finite first absolute moment for the pressure Poisson source \(f=\partial_iW_j\partial_jW_i\):
\[
\int_{\mathbb R^3}(1+|x|)|f(x)|\,dx<\infty,
\qquad \int f=0,
\]
together with the stated decaying Newtonian normalization and the local regularity needed for the Taylor expansion. The zero-mass cancellation and finite first moment then give the log-free far-field estimates
\[
q(x)=O(|x|^{-2}),\qquad
\nabla q(x)=O(|x|^{-3}),
\]
so \(\nabla_zP_R\) is uniformly bounded on \(A_1\).

The existing pointwise source envelope \(f=O(r^{-4})\) alone does not provide this absolute first moment: its radial first-moment integral is logarithmically divergent. An alternative signed angular cancellation may suffice, but it must be proved for the actual profile and cannot be inferred from the absolute envelope.

## 4. Exact dependency table

| Desired conclusion | Sufficient additional profile evidence |
|---|---|
| S33 Case A, \(\|\mathcal G(V_R)\|_2=O(R)\) | Annular \(\|\Delta W\|_2=O(R^{-1/2})\), plus S31 pressure and first-derivative bounds |
| S33 Case B, \(\|\mathcal G(V_R)\|_2=O(1)\) | Annular \(\|\Delta W\|_2=O(R^{-3/2})\), plus log-free pressure gradient \(\nabla q=O(r^{-3})\) |
| S32 characteristic tail | Raywise radial L1 tail for \(\Delta W\); insufficient alone for either annular L2 conclusion |
| Actual blow-up | Still requires profile existence, matching, nonlinear stability, smooth finite-energy initial data, and finite-time breakdown |

## 5. Research consequence

The immediate certificate request should be split into two independently checkable pieces:

1. **Laplacian:** extract a direct annular L2 bound for \(\Delta W\) from the actual certificate, or prove a weighted C2 estimate strong enough for (2). Do not use (4) as a substitute.
2. **Pressure:** retain the S31 logarithmic bound for Case A. Pursue Case B only if a finite first moment or an explicit signed angular-moment cancellation is established.

This identifies the exact missing data without overstating what the existing characteristic and scaling arguments prove.

## Scope

All identities above are exact rescalings or functional estimates. The spike example only disproves an inference from raywise L1 to annular L2 in the absence of additional PDE structure. No candidate profile is certified, no nonlinear trajectory is constructed, and no blow-up theorem is claimed.
