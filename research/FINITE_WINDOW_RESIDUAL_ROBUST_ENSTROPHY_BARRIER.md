# Finite-window residual-robust enstrophy barrier

**Date:** 2026-12-05
**Status:** exact conditional inequality for approximate similarity profiles; not a profile-existence or blow-up theorem.
**Target:** smooth divergence-free fields in backward three-dimensional Navier–Stokes similarity variables.

## 1. Result

An approximate profile need not close exactly over a similarity period. Its profile-equation residual and its endpoint enstrophy mismatch can be charged to one dimensionless error budget. If that total defect is less than \(1/4\), the window-averaged enstrophy has a positive lower bound.

Let \(I=[s_0,s_1]\), \(L=s_1-s_0>0\), and let \(W(s,y)\) be smooth and divergence-free. A sufficient set of uniform-in-\(s\in I\) tail and time-regularity hypotheses is
\[
|W|\lesssim(1+|y|)^{-1},\quad
|\nabla W|+|\Omega|\lesssim(1+|y|)^{-2},\quad
|\nabla\Omega|\lesssim(1+|y|)^{-3},
\qquad
\Omega\in C^1(I;L^2(\mathbb R^3)).
\]
Assume also that the displayed residual curl is in \(L^2(I\times\mathbb R^3)\). These conditions justify the enstrophy pairings, the Betchov boundary limit, and the Sobolev estimate below; stronger decay is also allowed. Define its profile residual by
\[
\mathcal R=\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q,
\qquad \nu>0.
\]
The pressure normalization is immaterial because only \(\nabla\times\mathcal R\) is used.

Set
\[
\Omega=\nabla\times W,\quad
X(s)=\|\nabla W(s)\|_2=\|\Omega(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2=\|\nabla\Omega(s)\|_2,
\]
and
\[
G(s)=X(s)^2,\qquad
N(W(s))=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
The equalities between the velocity and vorticity norms hold for divergence-free fields with the stated decay.

Define the window RMS quantities and the two defect norms by
\[
X_I=\left(\frac1L\int_I X(s)^2\,ds\right)^{1/2},
\quad
Y_I=\left(\frac1L\int_I Y(s)^2\,ds\right)^{1/2},
\]
\[
A_I=\|\Omega\|_{L^2(I\times\mathbb R^3)}=\sqrt L\,X_I,
\qquad
C_I=\|\nabla\times\mathcal R\|_{L^2(I\times\mathbb R^3)}.
\]
For \(A_I>0\), set
\[
\eta_I=
\frac{C_I}{A_I}
+\frac{|G(s_1)-G(s_0)|}{2A_I^2}.
\tag{1}
\]

**Theorem.** If \(\eta_I<1/4\), then
\[
\boxed{
X_I\ge 3\sqrt6\,\pi\,\nu^{3/4}
\left(1-4\eta_I\right)^{1/4}.
}
\tag{2}
\]
Equivalently,
\[
\boxed{
\frac1L\int_I\|\nabla W(s)\|_2^2\,ds
\ge
54\pi^2\nu^{3/2}\sqrt{1-4\eta_I}.
}
\tag{3}
\]
No exact periodicity is assumed. The second term in (1) measures the failure of the window endpoints to close in enstrophy; it vanishes for a profile periodic up to an orthogonal isometry.

## 2. Residual enstrophy identity

Curling the residual equation gives
\[
\partial_s\Omega+\Omega+\frac12(y\cdot\nabla)\Omega
+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
-\nu\Delta\Omega=\nabla\times\mathcal R.
\]
Pair with \(\Omega\) in space. The transport term vanishes. The zero-order and dilation terms combine to \(G/4\), since
\[
\int (y\cdot\nabla\Omega)\cdot\Omega\,dy
=-\frac32\|\Omega\|_2^2.
\]
The diffusion term is \(\nu Y^2\). Writing the vortex-stretching integral as \(-N(W)\) yields the pointwise identity
\[
\boxed{
\frac12G'(s)+\nu Y(s)^2+N(W(s))+\frac14G(s)
=\langle\nabla\times\mathcal R(s),\Omega(s)\rangle.
}
\tag{4}
\]
This is the residual-aware identity; in particular, its residual term has a **positive** sign on the right-hand side. The equivalent velocity pairing is
\(\langle\nabla\times\mathcal R,\Omega\rangle
=\langle\mathcal R,-\Delta W\rangle\), when the integrations by parts are justified.

## 3. Cubic strain estimate

Let \(S=\tfrac12(\nabla W+\nabla W^{\mathsf T})\) and \(K=\tfrac12(\nabla W-\nabla W^{\mathsf T})\). The integrated Betchov identity follows from the null-Lagrangian identity
\[
\int_{\mathbb R^3}\operatorname{tr}((\nabla W)^3)\,dy
=3\int_{\mathbb R^3}\det(\nabla W)\,dy=0.
\]
Indeed, the Piola identity writes \(3\det(\nabla W)\) as the divergence of \(W\) contracted with the cofactor of \(\nabla W\); the boundary flux vanishes under the stated decay. Since \(\operatorname{tr}S=0\),
\[
\operatorname{tr}((S+K)^3)
=\operatorname{tr}(S^3)+3\operatorname{tr}(SK^2),
\qquad
K^2=\frac14(\Omega\otimes\Omega-|\Omega|^2I).
\]
Also, integration by parts and \(\nabla\cdot W=0\) give
\[
N(W)=\int_{\mathbb R^3}(W\cdot\nabla)W\cdot(-\Delta W)\,dy
=-\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy.
\]
The first equality follows by differentiating the advective term; its remaining transport contribution is the integral of \(W\cdot\nabla|\nabla W|^2/2\), which vanishes. The second follows by pairing the curl identity for \((W\cdot\nabla)W\) with \(\Omega\); the vorticity transport term also vanishes. Therefore
\[
\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy
=-\frac34\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy,
\qquad
N(W)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.
\]
For every symmetric trace-free \(3\times3\) matrix,
\[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3.
\]
Using the sharp scalar Sobolev constant
\[
\|f\|_6\le C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
Kato's inequality and interpolation give
\[
|N(W)|\le\frac4{3\sqrt6}\|S\|_3^3
\le\frac4{3\sqrt6}C_S^{3/2}
\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\]
The divergence-free Fourier identities
\[
\|S\|_2^2=\frac12X^2,\qquad
\|\nabla S\|_2^2=\frac12Y^2
\]
therefore yield
\[
\boxed{
|N(W(s))|\le C_{\rm str}X(s)^{3/2}Y(s)^{3/2},
\qquad C_{\rm str}=\frac{2}{3^{9/4}\pi}.
}
\tag{5}
\]
The matrix coefficient is sharp pointwise. The combined Sobolev/compatibility constant is an explicit bound, not claimed optimal.

## 4. Proof of the finite-window theorem

Average (4) over \(I\). The time derivative contributes the endpoint defect:
\[
\nu Y_I^2+\overline N+\frac14X_I^2
=
\overline{\langle\nabla\times\mathcal R,\Omega\rangle}
-\frac{G(s_1)-G(s_0)}{2L},
\]
where the bar denotes \(L^{-1}\int_I(\cdot)\,ds\).

Cauchy–Schwarz and \(A_I=\sqrt L\,X_I\) imply
\[
\left|\overline{\langle\nabla\times\mathcal R,\Omega\rangle}\right|
\le\frac{C_IA_I}{L}
=\frac{C_I}{A_I}X_I^2.
\]
The endpoint term satisfies
\[
\frac{|G(s_1)-G(s_0)|}{2L}
=\frac{|G(s_1)-G(s_0)|}{2A_I^2}X_I^2.
\]
Consequently, with \(c_I=1/4-\eta_I>0\),
\[
\nu Y_I^2+c_I X_I^2
\le-\overline N
\le|\overline N|.
\tag{6}
\]
By (5) and Hölder in similarity time,
\[
|\overline N|
\le C_{\rm str}\overline{X^{3/2}Y^{3/2}}
\le C_{\rm str}X_I^{3/2}Y_I^{3/2}.
\]
For a nontrivial window, \(X_I,Y_I>0\). Put \(r=Y_I/X_I\). Dividing (6) by \(X_I^2\) gives
\[
X_I\ge C_{\rm str}^{-1}
\left(\nu r^{1/2}+c_Ir^{-3/2}\right).
\]
Set \(z=\sqrt r\). Weighted AM–GM gives, for every \(z>0\),
\[
\nu z+\frac{c_I}{z^3}
=3\frac{\nu z}{3}+\frac{c_I}{z^3}
\ge4\left(\frac{\nu z}{3}\right)^{3/4}
\left(\frac{c_I}{z^3}\right)^{1/4}
=4\,3^{-3/4}\nu^{3/4}c_I^{1/4}.
\]
Therefore
\[
X_I\ge C_{\rm str}^{-1}
4\,3^{-3/4}\nu^{3/4}c_I^{1/4}
=3\sqrt6\,\pi\,\nu^{3/4}(4c_I)^{1/4},
\]
which is (2), because \(4c_I=1-4\eta_I\). Squaring proves (3).

## 5. Exact-profile and approximate-certificate cases

- **Exact periodic-up-to-isometry profile:** \(C_I=0\) and \(G(s_1)=G(s_0)\), so \(\eta_I=0\). The finite-window RMS bound becomes \(X_I\ge3\sqrt6\,\pi\,\nu^{3/4}\). For an exact profile, a separate pointwise differential-barrier argument can give the stronger \(\inf_sX(s)\) bound; (2) does not claim that pointwise conclusion.
- **Approximate profile with exact endpoint closure:** the only defect is \(C_I/A_I\).
- **Non-periodic finite window:** both the residual and endpoint enstrophy mismatch are charged in (1). No periodicity assumption is needed.
- **Defect threshold:** if \(\eta_I\ge1/4\), this argument supplies no positive lower bound. This is a limitation of the estimate, not evidence that a low-enstrophy profile exists.

For a computer-assisted certificate, it is enough to enclose \(A_I\) from below by \(A_->0\), \(C_I\) from above by \(C_+\), and the endpoint difference by \(D_+\). Then
\[
\eta_I\le\eta_+:=\frac{C_+}{A_-}+\frac{D_+}{2A_-^2}.
\]
If the outward-rounded upper bound satisfies \(\eta_+<1/4\), the rigorous consequence is
\[
X_I\ge3\sqrt6\,\pi\,\nu^{3/4}(1-4\eta_+)^{1/4}.
\]
This gives a directly usable residual/closure tolerance budget for finite-box profile verification.

## 6. Reproduction

Run the dependency-free exact-rational regression:

```sh
python3 -B research/check_finite_window_residual_robust_enstrophy_barrier.py
```

It checks the scalar AM–GM optimizer, equality cases, residual/endpoint normalization, rational Cauchy/Hölder samples, and the Sobolev-to-enstrophy constant algebra. Passing is an algebraic regression check, not a numerical profile certificate.

## 7. Scope and next step

This is a necessary condition on a smooth approximate profile with controlled curl residual and enstrophy endpoint defect. It does not construct a profile, prove that a residual-small candidate is close to an exact profile, establish a stable manifold, or prove finite-time blow-up for Navier–Stokes data.

The next useful certificate step is to compute outward-rounded bounds for \(A_I\), \(C_I\), and \(|G(s_1)-G(s_0)|\) from the same discretized profile and verify the strict \(\eta_+<1/4\) gate. The residual must be differentiated before its \(L^2\) norm is bounded; an \(L^2\) bound on \(\mathcal R\) alone does not control \(C_I\).

Related repository results:
- VORTICITY_PROFILE_ENSTROPHY_BALANCE.md — exact profile vorticity identity.
- RESIDUAL_AWARE_DSS_VORTICITY_ENSTROPHY.md — residual identity and period-integrated diagnostic.
- PERIODIC_PROFILE_ENSTROPHY_BALANCE.md — periodic profile interpretation.

**Classification:** exact conditional inequality; finite-window a posteriori diagnostic; not a blow-up theorem.
