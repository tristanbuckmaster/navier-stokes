# Pointwise enstrophy identity and sharp peak threshold under critical tails

**Date:** 2026-12-05
**Status:** conditional analytic consequence of the smooth profile hypotheses; not a profile construction or blow-up theorem.
**Target:** smooth, unforced, divergence-free 3D Navier–Stokes similarity profiles on \(\mathbb R^3\).

## 1. Profile hypotheses

Let \(W(s,y),q(s,y)\) solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume smoothness and similarity-periodicity up to a fixed orthogonal map:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q^{\mathsf T}Q=I.
\]
Assume, uniformly over one period and for \(|y|\ge1\),
\[
|W|\le C|y|^{-1},\quad
|\nabla W|\le C|y|^{-2},\quad
|\nabla^2W|\le C|y|^{-3},\quad
|\nabla q|\le C|y|^{-3}.
\]
These are the polynomial-tail bounds in the strong smooth profile hypothesis. No decay assumption on \(\partial_s\nabla W\) is imposed below.

The equation itself gives
\[
|\partial_sW|\le C'|y|^{-1},
\]
because \(y\cdot\nabla W=O(|y|^{-1})\), while \(\Delta W\), \((W\cdot\nabla)W\), and \(\nabla q\) are \(O(|y|^{-3})\).

The pressure may be normalized so that \(q=O(|y|^{-2})\). Indeed, the radial derivative bound makes \(q(r\theta)\) converge along each ray with error \(O(r^{-2})\); the angular derivative of the limiting function vanishes because \(|\nabla_{\mathbb S^2}q|\le r|\nabla q|=O(r^{-2})\). Subtract the resulting constant.

## 2. Upgrade the cutoff identity from period-averaged to pointwise

Set
\[
G(s)=\|\nabla W(s)\|_2^2,\qquad
D(s)=\|\Delta W(s)\|_2^2,
\]
and choose a smooth radial cutoff \(\chi_R\), equal to one on \(|y|\le R\), zero on \(|y|\ge2R\), with
\(|\nabla\chi_R|=O(R^{-1})\) and \(|y\cdot\nabla\chi_R|=O(1)\).

Define \(G_R(s)=\int\chi_R|\nabla W|^2\). Since \(|\nabla W|^2=O(r^{-4})\), \(G_R\to G\) uniformly with tail error \(O(R^{-1})\). Differentiating on the compact support and integrating by parts gives
\[
\frac12G_R'(s)
=\int\chi_R\,\partial_sW\cdot(-\Delta W)
-\int\nabla\chi_R:(\partial_sW\otimes\nabla W).
\]
The first integrand has tail \(|\partial_sW||\Delta W|=O(r^{-4})\), whose volume tail is \(O(R^{-1})\). The annular cutoff term is also \(O(R^{-1})\):
\[
R^{-1}\,R^{-1}\,R^{-2}\,R^3=R^{-1}.
\]
Thus \(G_R'\) converges uniformly to
\(2\int\partial_sW\cdot(-\Delta W)\). Uniform convergence of both \(G_R\) and \(G_R'\) proves
\[
G\in C^1,\qquad
\frac12G'(s)=\int\partial_sW\cdot(-\Delta W).
\]
In particular, this argument does **not** require a bound on \(\partial_s\nabla W\).

Now pair the profile equation with \(-\chi_R\Delta W\) and let \(R\to\infty\) at each fixed \(s\). The viscous term converges to \(\nu D(s)\). Integration by parts in the nonlinear term gives
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy;
\]
its annular errors are \(O(R^{-3})\). The dilation term contributes
\(-\tfrac14G(s)\), and the separate amplitude term contributes
\(+\tfrac12G(s)\), for a net \(+\tfrac14G(s)\). Their cutoff errors are \(O(R^{-1})\). The pressure term is a boundary term
\(\int q\,\nabla\chi_R\cdot\Delta W\), of size \(O(R^{-3})\). All estimates are uniform in \(s\) over one period.

Consequently the stronger pointwise identity holds:
\[
\boxed{
\frac12G'(s)+\nu D(s)+N(s)+\frac14G(s)=0.
}
\]
This upgrades the period-averaged identity in
\texttt{PERIODIC\_SELF\_SIMILAR\_ENSTROPHY\_BALANCE.md}
under the polynomial-tail hypotheses above.

## 3. Sharp cubic estimate and peak-time consequence

For \(A=\nabla W(y)\), incompressibility gives \(\operatorname{tr}A=0\). The sharp trace-free matrix inequality established in
\texttt{WEIGHTED\_STRAIN\_THRESHOLD.md} is
\[
\left|\sum_{i,j,k}A_{jk}A_{ik}A_{ji}\right|
\le \frac1{\sqrt6}|A|_F^3.
\]
The constant is sharp for trace-free real \(3\times3\) matrices, with equality at
\(A=\operatorname{diag}(2,-1,-1)\). Therefore
\[
|N(s)|\le\frac1{\sqrt6}\|\nabla W(s)\|_3^3.
\]
Define the dimension-dependent Gagliardo–Nirenberg constant \(C_{\mathrm{GN},3}\) by
\[
\|F\|_3\le C_{\mathrm{GN},3}
\|F\|_2^{1/2}\|\nabla F\|_2^{1/2}.
\]
For \(F=\nabla W\), the full-Hessian identity
\(\|\nabla^2W\|_2=\|\Delta W\|_2\) gives
\[
|N(s)|\le\frac{C_{\mathrm{GN},3}^3}{\sqrt6}
X(s)^{3/2}Y(s)^{3/2},
\quad X=\|\nabla W\|_2,\quad Y=\|\Delta W\|_2.
\]

Orthogonality of \(Q\) makes \(G(s)=X(s)^2\) periodic. Choose a maximum \(s_*\) over one period. For a nonzero decaying profile, \(X_*=X(s_*)>0\), and \(G'(s_*)=0\). Also \(Y_*=\|\Delta W(s_*)\|_2>0\): otherwise \(W(s_*,\cdot)\) is harmonic and decays, hence vanishes, contradicting \(X_*>0\). The pointwise identity yields
\[
\nu Y_*^2+\frac14X_*^2
=-N(s_*)
\le |N(s_*)|
\le\frac{C_{\mathrm{GN},3}^3}{\sqrt6}
X_*^{3/2}Y_*^{3/2}.
\]
Writing \(r=Y_*/X_*>0\) and dividing by \(X_*^2\),
\[
X_*\ge\frac{\sqrt6}{C_{\mathrm{GN},3}^3}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]
The expression in parentheses has its global minimum at
\(r^2=3/(4\nu)\), with value \((4\nu/3)^{3/4}\). Hence
\[
\boxed{
\max_{s\in[0,P]}\|\nabla W(s)\|_2
\ge
\frac{\sqrt6}{C_{\mathrm{GN},3}^3}
\left(\frac{4\nu}{3}\right)^{3/4}.
}
\]
This is a factor \(\sqrt6\) stronger than the peak bound obtained from the generic estimate
\(|N|\le\|\nabla W\|_3^3\).

## 4. Scope and proof boundary

- The new step is the uniform-cutoff argument proving the **pointwise** enstrophy identity from the polynomial spatial tails without assuming \(\partial_s\nabla W=O(r^{-2})\).
- The sharp cubic matrix estimate is independently documented and regression-checked in \texttt{WEIGHTED\_STRAIN\_THRESHOLD.md} and \texttt{check\_weighted\_strain\_threshold.py}.
- This note leaves \(C_{\mathrm{GN},3}\) symbolic. The follow-up \texttt{EXPLICIT\_SOBOLEV\_PEAK\_ENSTROPHY\_FLOOR.md} supplies an explicit universal upper bound via Talenti's scalar Sobolev constant and Kato's inequality; the resulting threshold is rigorous but need not be optimal for the constrained matrix-gradient class.
- This is a necessary condition for the strong smooth periodic profile class. It neither constructs a profile nor verifies a certificate, proves stability, establishes matching to smooth finite-energy initial data, or proves blow-up.
- The argument does not use \(W\in L^2\); the critical velocity tail \(O(r^{-1})\) is compatible with the enstrophy pairing even though it need not give finite profile kinetic energy.
- It does not apply directly to the weaker distributional profile class without the stated smoothness and pointwise tail bounds.
