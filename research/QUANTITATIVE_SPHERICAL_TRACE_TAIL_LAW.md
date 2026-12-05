# Quantitative spherical-trace tail law

**Date:** 2026-12-05

**Status:** conditional theorem under the smooth periodic-profile hypotheses; not a profile-existence or blow-up theorem.

**Depends on:** CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md.

## 1. Setup and hypotheses

Use the notation and profile equation of the companion note. Assume a similarity-time period \(P\), orthogonal period matching, and uniform bounds
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2},\quad
|\nabla q(s,y)|\le C_q(1+|y|)^{-3}.
\]
Let
\[
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=E'(R).
\]
Thus
\[
S(R)=\int_0^P\int_{\partial B_R}|W|^2,
\]
and write \(G_\infty=\lim_{R\to\infty}G(R)\).

The exact finite-radius identity from the companion note is
\[
E(R)+4\nu G(R)=R S(R)+\mathcal R(R).
\]
The pressure normalization there gives
\[
|q(s,y)-c(s)|\le C_{q,*}(1+|y|)^{-2},
\qquad C_{q,*}=(\pi+\tfrac12)C_q.
\]
For \(R\ge1\), one valid explicit remainder bound is
\[
|\mathcal R(R)|\le \frac{C_{\mathcal R}}R,
\quad
C_{\mathcal R}=8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_W C_\nabla.
\]

The exterior gradient energy obeys
\[
0\le G_\infty-G(R)
\le 4\pi P C_\nabla^2\int_R^\infty r^2(1+r)^{-4}\,dr
\le \frac{C_G}{R},
\qquad C_G=4\pi P C_\nabla^2.
\]

## 2. Quantitative finite-part expansion

Put \(F(R)=E(R)/R\). The exact identity yields
\[
F'(R)=\frac{R E'(R)-E(R)}{R^2}
=\frac{4\nu G(R)-\mathcal R(R)}{R^2}.
\]
In particular, \(F'\) is integrable at infinity, so \(F(R)\to L\ge0\). Integrating from \(R\) to infinity and separating \(G_\infty\) gives
\[
F(R)=L-\frac{4\nu G_\infty}{R}
+4\nu\int_R^\infty\frac{G_\infty-G(\rho)}{\rho^2}\,d\rho
+\int_R^\infty\frac{\mathcal R(\rho)}{\rho^2}\,d\rho.
\]
The two final integrals are bounded respectively by
\(C_G/(2R^2)\) and \(C_{\mathcal R}/(2R^2)\). Hence
\[
\boxed{
|E(R)-LR+4\nu G_\infty|
\le \frac{2\nu C_G+C_{\mathcal R}/2}{R}.
}
\]

## 3. Every-sphere trace estimate

Rearrange the exact finite-radius identity:
\[
S(R)-L=
\frac{E(R)-LR+4\nu(G(R)-G_\infty)-\mathcal R(R)}{R}.
\]
Using the finite-part estimate, the gradient-tail estimate, and the boundary-remainder estimate proves
\[
\boxed{
|S(R)-L|
\le \frac{6\nu C_G+\tfrac32 C_{\mathcal R}}{R^2}
\qquad(R\ge1).
}
\]

## 4. Consequences and proof-audit use

The companion finite-part argument shows that \(L=0\) forces
\(G_\infty=0\), hence \(W\equiv0\) by spatial decay. Thus every nonzero
profile in this class has \(L>0\). The estimate above then gives
\[
S(R)\ge L/2
\quad\text{whenever}\quad
R\ge \max\left(1,
\sqrt{\frac{2(6\nu C_G+\tfrac32 C_{\mathcal R})}{L}}\right).
\]
This is a lower bound on every sufficiently large sphere, not merely
on one radius selected from each dyadic shell.

If, in addition, a uniform angular asymptotic
\[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1})
\]
holds with a dominated remainder sufficient for the spherical integral,
then
\[
L=\int_0^P\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta\,ds.
\]
The trace law does not assume this expansion; it supplies a necessary
period-integrated spherical-mass condition even when no leading angular
coefficient has been constructed.

The accompanying exact-rational script checks the finite-part-to-trace
algebra and its constant propagation on rational model data. It does not
verify the PDE, the profile hypotheses, or the analytic tail estimates.
This result is a conditional profile diagnostic, not a profile-existence
or Navier–Stokes blow-up theorem.
