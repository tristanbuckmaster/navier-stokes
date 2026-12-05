# Explicit Sobolev strain threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** exact conditional necessary estimate; not a profile-existence or blow-up theorem.  
**Target:** smooth, unforced, divergence-free 3D Navier–Stokes similarity profiles on \(\mathbb R^3\).

## 1. Profile class and tail applicability

Let
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume \(W\) is smooth and periodic up to an orthogonal isometry:
\[
W(s+P,y)=R\,W(s,R^{-1}y).
\]
The profile bounds recorded in the lean/README.md are
\[
|\nabla^j W(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
They imply \(\nabla W,\nabla^2W\in L^2(\mathbb R^3)\) uniformly in \(s\), although \(W\) itself need not be in \(L^2\). Also \(S=O(|y|^{-2})\), \(\nabla S=O(|y|^{-3})\), and the cubic densities below are \(O(|y|^{-6})\).

These tails make the boundary fluxes in the vorticity transport and curl integrations \(O(R^{-3})\), and those in the strain norm identities \(O(R^{-1})\) or smaller. Thus the integrations by parts used below are justified by cutoff and \(R\to\infty\). The pressure is normalized to tend to zero; the pressure-gradient bound gives \(q=O(|y|^{-2})\), so the pressure cutoff flux also vanishes.

For completeness, the gradient-enstrophy identity is obtained with a radial cutoff \(\chi_R(y)=\chi(y/R)\), where \(\chi=1\) on \(B_1\), vanishes outside \(B_2\), and \(|\nabla\chi_R|\lesssim R^{-1}\). Pair the profile equation with \(-\chi_R\Delta W\). The time term is
\[
\int \chi_R\,\partial_sW\cdot(-\Delta W)
=\tfrac12\partial_s\int\chi_R|\nabla W|^2+O(R^{-1}),
\]
because the profile equation gives \(\partial_sW=O(R^{-1})\) on the annulus. The viscosity term converges to \(\nu\|\Delta W\|_2^2\). Integration by parts in the transport term gives \(N(s)+O(R^{-3})\). The dilation and amplitude terms combine to \(\tfrac14\|\nabla W\|_2^2+O(R^{-1})\). The pressure term is
\[
\int\chi_R\nabla q\cdot(-\Delta W)
=\int q\,\nabla\chi_R\cdot\Delta W=O(R^{-3}),
\]
using \(\nabla\cdot\Delta W=0\). All errors are uniform in \(s\). Since \(\chi_R\) is radial, the cutoff gradient norm is periodic under the profile's orthogonal return map. Passing to \(R\to\infty\) gives the identity in distributions in \(s\), hence pointwise by smoothness:
\[
\tfrac12G'(s)+\nu D(s)+N(s)+\tfrac14G(s)=0.
\]

## 2. Betchov identity for the profile

Set \(A=\nabla W\), \(S=(A+A^{\mathsf T})/2\), and \(\omega=\nabla\times W\). Define
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy
=\int_{\mathbb R^3}\operatorname{tr}(A^{\mathsf T}A^2)\,dy.
\]
The pointwise matrix decomposition \(A=S+\frac12(A-A^{\mathsf T})\), together with
\[
\Big(\tfrac12(A-A^{\mathsf T})\Big)^2
=\tfrac14(\omega\otimes\omega-|\omega|^2I),
\]
and \(\operatorname{tr}S=0\), gives
\[
\operatorname{tr}(A^{\mathsf T}A^2)
=\operatorname{tr}(S^3)-\tfrac14\,\omega\cdot S\omega.
\]
Independently, \(-\Delta W=\nabla\times\omega\) and
\[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W
\]
give, after curl integration by parts and incompressible transport cancellation,
\[
N(s)=-\int_{\mathbb R^3}\omega\cdot S\omega\,dy.
\]
Combining the two representations yields the Betchov identity
\[
\boxed{\displaystyle
N(s)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.}
\]
## 3. Sharp pointwise cubic bound for trace-free strain

For a symmetric trace-free \(3\times3\) matrix \(S\), write its eigenvalues as \(a,b,-a-b\). Then
\[
|S|^2=2(a^2+ab+b^2),\qquad
\operatorname{tr}(S^3)=-3ab(a+b),
\]
and the exact factorization
\[
|S|^6-6\big(\operatorname{tr}(S^3)\big)^2
=2(a-b)^2(2a+b)^2(a+2b)^2\ge0
\]
proves
\[
|\operatorname{tr}(S^3)|\le \frac1{\sqrt6}|S|^3.
\]
The matrix-level constant is sharp when two eigenvalues coincide. The Betchov identity therefore gives
\[
|N(s)|\le \frac4{3\sqrt6}\|S(s)\|_3^3.
\]

## 4. Make the interpolation constant explicit

The sharp scalar Sobolev inequality in \(\mathbb R^3\) is
\[
\|f\|_6\le C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}
\]
(Aubin–Talenti). Its extremizer \(f(y)=(1+|y|^2)^{-1/2}\) has \(\int f^6=\pi^2/4\) and \(\int|\nabla f|^2=3\pi^2/4\), giving \(C_S^6=16/(27\pi^4)\); the inequality for all scalar functions is the Aubin–Talenti theorem. For a matrix field \(S\), apply the scalar inequality to \(|S|\) and use Kato's inequality \(|\nabla|S||\le|\nabla S|\). Interpolation gives
\[
\|S\|_3^3
\le \|S\|_2^{3/2}\|S\|_6^{3/2}
\le C_S^{3/2}\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\]
For divergence-free decaying \(W\), integration by parts (or the Fourier symbol) gives
\[
\|S\|_2^2=\tfrac12\|\nabla W\|_2^2,\qquad
\|\nabla S\|_2^2=\tfrac12\|\Delta W\|_2^2.
\]
Writing \(X=\|\nabla W\|_2\), \(Y=\|\Delta W\|_2\), it follows that
\[
\boxed{\displaystyle
|N(s)|\le C_0 X(s)^{3/2}Y(s)^{3/2},\qquad
C_0=\frac{C_S^{3/2}}{3\sqrt3}
=\frac{2}{3^{9/4}\pi}.}
\]
This is an explicit valid constant for the strain-field class. It is not claimed to be optimal under the additional symmetric-gradient compatibility constraint.
## 5. Quantitative peak-amplitude obstruction

The gradient-enstrophy identity is
\[
\tfrac12G'(s)+\nu D(s)+N(s)+\tfrac14G(s)=0,
\quad G=X^2,\quad D=Y^2.
\]
Because \(W\) is periodic up to an orthogonal isometry, \(X(s)\) and \(G(s)\) are periodic. Choose \(s_*\) where \(X\) is maximal. Then \(G'(s_*)=0\), and
\[
\nu Y_*^2+\tfrac14X_*^2
=-N(s_*)\le |N(s_*)|
\le C_0X_*^{3/2}Y_*^{3/2}.
\]
Here \(X_*>0\) for a nonzero decaying profile. Also \(Y_*>0\): if \(\Delta W(s_*)=0\), decay makes \(W(s_*,\cdot)\) a zero harmonic field, contradicting \(X_*>0\). Set \(r=Y_*/X_*\). Rearranging,
\[
X_*\ge C_0^{-1}
\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]
With \(x=\nu r^2>0\), the bracket is
\[
\nu^{3/4}\left(x^{1/4}+\tfrac14x^{-3/4}\right)
=\nu^{3/4}x^{-3/4}(x+\tfrac14).
\]
Weighted AM–GM gives
\[
x+\tfrac14=\tfrac34\left(\tfrac{4x}{3}\right)+\tfrac14
\ge \left(\tfrac{4x}{3}\right)^{3/4},
\]
with equality at \(x=3/4\). Hence
\[
\boxed{\displaystyle
\max_s\|\nabla W(s)\|_2
\ge \frac{(4\nu/3)^{3/4}}{C_0}
=3\sqrt6\,\pi\,\nu^{3/4}.}
\]
Equivalently,
\[
\boxed{\displaystyle
\max_s\|\nabla W(s)\|_2^2\ge54\pi^2\nu^{3/2}.}
\]
For the paper's normalization \(\nu=1\), every nonzero smooth periodic profile in this class must reach \(\|\nabla W\|_2\ge3\sqrt6\pi\) at some similarity time.

## 6. A frequency-ratio diagnostic

At the maximizing time, define
\[
x=\nu\left(\frac{Y_*}{X_*}\right)^2,\qquad
K=C_0X_*\nu^{-3/4}.
\]
The same inequality requires
\[
x+\tfrac14\le Kx^{3/4}.
\]
Thus \(K\ge(4/3)^{3/4}\), and, for a fixed certified \(K\), the admissible \(x\)-values lie between the positive roots (when distinct) of
\[
t^4-Kt^3+\tfrac14=0,\qquad t=x^{1/4}.
\]
This constrains the ratio \(\|\Delta W(s_*)\|_2/\|\nabla W(s_*)\|_2\) at peak gradient enstrophy. A validated profile computation can check the inequality directly without numerically estimating quartic roots.
## 7. Scope, caveats and next mathematical question

- This is a necessary condition on the smooth profile asserted by Theorem 1.1 under the decay bounds stated in lean/README.md; it does not construct a profile.
- It does not independently verify the missing Appendix B interval certificate, the fixed-point argument, or the matching to smooth finite-energy initial data.
- The Aubin–Talenti constant is sharp for scalar Sobolev, but its use through Kato for matrix-valued symmetric gradients need not be optimal. The number \(3\sqrt6\pi\) is an explicit valid threshold, not a claim of optimality for Navier–Stokes profiles.
- Equality in all steps would require simultaneous equality in the strain cubic inequality, Kato, Sobolev interpolation and the one-variable minimization. The compatibility equations for \(S=\operatorname{sym}\nabla W\) may rule out such simultaneous equality. A sharper Korn–Sobolev inequality on trace-free symmetric gradients is a natural next target.
- The companion script checks finite-dimensional algebra and rational coefficient reductions only. It does not prove the Sobolev inequality, any PDE identity, or profile existence.

**References:** T. Aubin, *Problèmes isopérimétriques et espaces de Sobolev*, J. Differential Geometry 11 (1976), 573–598; G. Talenti, *Best constant in Sobolev inequality*, Ann. Mat. Pura Appl. 110 (1976), 353–372. See also this repository's lean/README.md, research/VORTICITY_PROFILE_ENSTROPHY_BALANCE.md, and research/VORTICITY_PROFILE_ENSTROPHY_BALANCE.md.
