# NS-07-S39 — Low-frequency obstruction to global similarity-time \(L^2\) coercivity

**Date:** 2026-12-07  
**Task:** NS-07-S39 (registered in `research/TASK_LEDGER.json`; PR pending)  
**Base:** 8b20f95b9c9a4f9a37e6c49d80c2e06f3dbe8c1a  
**Related work:** PR #1006 (unforced perturbation-energy identity and global \(L^2\) gap criterion), PR #1007 (S13/S15 source-budget transfer), PR #1033 (one-sided compressive-strain shadowing), PR #1493 (moving-window BKM barrier).  
**Evidence:** R1 analytic energy identity and low-frequency no-go; R2 exact-rational scaling regression.  
**Scope:** Identifies a full-space obstruction to the global \(L^2\) coercivity condition proposed in PR #1006, and states a forced gradient-retaining criterion that would close the S38 BKM tracking gap on a genuinely coercive restricted class. This is not a blow-up proof.

## 1. Similarity perturbation equation and exact forced identity

Use \(s=-\log(T-t)\), \(y=x/\sqrt{T-t}\), and \(u(t,x)=(T-t)^{-1/2}U(s,y)\). The rescaled unforced equation is
\[
\partial_s U+U\cdot\nabla U-\Delta U+\nabla P
+\tfrac12 y\cdot\nabla U+\tfrac12 U=0.
\]
For a divergence-free reference field \(W\), define its similarity residual
\[
R_W=\partial_s W+W\cdot\nabla W-\Delta W+\nabla P_W
+\tfrac12 y\cdot\nabla W+\tfrac12 W.
\]
If \(U\) is an exact solution and \(E=U-W\), subtraction gives
\[
\partial_s E+U\cdot\nabla E+E\cdot\nabla W-\Delta E
+\nabla(P-P_W)+\tfrac12 y\cdot\nabla E+\tfrac12 E=-R_W.
\]
Assume \(\nabla\cdot U=\nabla\cdot W=\nabla\cdot E=0\) and enough regularity/decay to justify the integrations by parts. With
\[
X(s)=\|E(s)\|_2^2,\qquad D(s)=\|\nabla E(s)\|_2^2,
\qquad S(W)=\tfrac12(\nabla W+\nabla W^\top),
\]
the exact identity is
\[
\boxed{
\tfrac12 X'(s)+D(s)+\int_{\mathbb R^3}E\cdot S(W)E\,dy
-\tfrac14X(s)=-\langle R_W(s),E(s)\rangle.
}
\tag{1}
\]
The \(-\tfrac14X\) term is the three-dimensional dilation contribution:
\(\tfrac12\int E\cdot(y\cdot\nabla E)=-\tfrac34X\), while the zeroth-order term contributes \(+\tfrac12X\).

Define the quadratic form
\[
\mathcal Q_W(s;E)=D(s)+\int E\cdot S(W)E\,dy-\tfrac14X(s).
\]
For \(r(s)=\|R_W(s)\|_{\dot H^{-1}}\), duality gives
\(|\langle R_W,E\rangle|\le r(s)\sqrt{D(s)}\).

## 2. Forced gradient-retaining coercivity criterion

Suppose an admissible perturbation class \(\mathcal X\) contains the actual error \(E(s)\) and, for all \(E\in\mathcal X\), one has a uniform estimate
\[
\boxed{
\mathcal Q_W(s;E)\ge\lambda\|E\|_2^2+\eta\|\nabla E\|_2^2,
\qquad \lambda>0,\quad\eta>0.
}
\tag{2}
\]
Then (1) and Young's inequality imply
\[
\tfrac12X'+\lambda X+\tfrac{\eta}{2}D
\le \frac{r(s)^2}{2\eta}.
\]
Consequently, if \(E(0)\in L^2\) and \(r\in L^2((0,\infty);\dot H^{-1})\),
\[
\boxed{
\int_0^\infty D(s)\,ds
\le \frac{X(0)}{\eta}
+\frac1{\eta^2}\int_0^\infty r(s)^2\,ds<\infty.
}
\tag{3}
\]
Thus \(T^{-1}\int_0^T D(s)\,ds\to0\).

If, in addition, the moving-window profile hypotheses of NS-07-S38 hold with \(\alpha>0\) and \(0<\beta<\infty\), finite similarity-time BKM integral would force
\[
\liminf_{T_n\to\infty}\frac1{T_n}\int_0^{T_n}D(s)\,ds
\ge\frac{\alpha^2}{\beta}>0,
\]
contradicting (3). Under all these hypotheses, the BKM integral must diverge. This is a conditional breakdown criterion, not a construction of \(W\) or proof that (2) holds.

The residual in (1) must be exactly the \(\dot H^{-1}\) defect controlled by the source budget. The S13/S18 residual receipts should not be substituted without verifying this norm and similarity-time normalization.

## 3. Low-frequency no-go for the unrestricted full-space class

Assume \(S(W(s))\in L^2(\mathbb R^3)\) at a fixed similarity time \(s\). Let
\(\phi\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) be nonzero, divergence-free, and normalized by \(\|\phi\|_2=1\). For \(L\ge1\), set
\[
E_L(y)=L^{-3/2}\phi(y/L).
\]
Each \(E_L\) is smooth, compactly supported, divergence-free, and belongs to
\(L^2\cap\dot H^1\). Direct scaling gives
\[
\|E_L\|_2^2=1,\qquad
\|\nabla E_L\|_2^2=A L^{-2},\qquad
\|E_L\|_4^2=B L^{-3/2},
\]
where \(A=\|\nabla\phi\|_2^2\) and \(B=\|\phi\|_4^2\). Hölder yields
\[
\left|\int E_L\cdot S(W)E_L\,dy\right|
\le \|S(W)\|_2\|E_L\|_4^2
=B\|S(W)\|_2L^{-3/2}.
\]
Therefore
\[
\boxed{
\mathcal Q_W(s;E_L)
\le A L^{-2}+B\|S(W(s))\|_2L^{-3/2}-\tfrac14
\longrightarrow-\tfrac14.
}
\tag{4}
\]
If the admissible class \(\mathcal X\) contains this dilation family (in particular, if it is the unrestricted divergence-free \(L^2\cap\dot H^1\) class), then the spectral infimum proposed in PR #1006 obeys
\[
\boxed{\lambda_W(s)=
\inf_{\substack{E\in\mathcal X\\\|E\|_2=1}}\mathcal Q_W(s;E)
\le-\tfrac14.}
\tag{5}
\]
Hence neither a positive global \(L^2\) gap \(\mathcal Q_W\ge\lambda X\), nor the stronger gradient-retaining condition (2), can hold on that unrestricted class for a finite-enstrophy reference field. If \(\sup_s\|S(W(s))\|_2<\infty\), the negative upper bound can be chosen uniformly in \(s\).

This no-go is conditional on the admissible class containing the broad low-frequency packets \(E_L\). It does **not** rule out a coercivity estimate on a fixed Floquet cell, a symmetry sector that excludes this dilation family, a weighted space, or a trajectory-specific estimate. Such a restriction must be stated precisely, and the actual error \(E(s)\) must be proved to lie in it; excluded modes and boundary/interface terms cannot be ignored.

## 4. Physical-energy weight does not supply the BKM tracking norm

The one-sided compressive-strain estimate used in the S15/S18 route naturally weights the perturbation energy by \(Y=e^{-s/2}X\). With \(\sigma_-(s)=\|S(W(s))_-\|_\infty\), (1) yields the familiar bound
\[
\tfrac12Y'(s)+\tfrac12e^{-s/2}D(s)
\le \sigma_-(s)Y(s)+\tfrac12e^{-s/2}r(s)^2.
\tag{6}
\]
This controls a physical-energy-weighted dissipation budget, not the unweighted long-time average required by NS-07-S38. The scalar example \(D(s)\equiv1\) has
\[
\int_0^\infty e^{-s/2}D(s)\,ds=2,
\qquad
\lim_{T\to\infty}\frac1T\int_0^T D(s)\,ds=1.
\]
Thus weighted dissipation finiteness alone cannot imply the BKM tracking conclusion.

## 5. Consequences for the research program

1. Do not use the positive global \(L^2\) Floquet gap in PR #1006 on the unrestricted full-space class when \(S(W)\in L^2\); (4) rules it out.
2. A viable coercivity route must specify a restricted/weighted perturbation space or a trajectory-specific estimate and prove that the actual \(E\) belongs to it.
3. If a Floquet-cell restriction is used, prove the matching conditions, mode completeness, and control of low-frequency/complement modes.
4. Match the S13/S18 residual budget to the exact \(\dot H^{-1}\) residual in (1), including its similarity-time weight.
5. Independently establish the positive weighted profile mean \(\alpha>0\) required by NS-07-S38.

**Classification:** R1 analytic identity and conditional criterion; R1 low-frequency no-go under the stated full-space/dilation-family hypothesis; R2 exact-rational scaling regression. No finite-time blow-up theorem is established.
