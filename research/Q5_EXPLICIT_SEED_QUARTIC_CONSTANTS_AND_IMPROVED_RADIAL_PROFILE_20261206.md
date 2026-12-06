# Q5 explicit-seed quartic constants and improved radial profile

**Date:** 2026-12-06  
**Source audited:** arXiv:2610.24142v1, quartic-moment criterion and Appendix A, Proposition A.1.  
**Status:** exact radial-integral reduction and candidate one-parameter seed improvement. Not a blow-up proof.

## 1. Source criterion and exact reductions

Set \(F=u^\theta/r\), \(u^\theta=rF\), \(d\mu=r\,dr\,dz\), and \(U=u^r/r\). The quartic receiver and viscous debit are
\[
V_4=\int |u^\theta|^4d\mu,\qquad
D_4=3\int |u^\theta|^2|\nabla_{r,z}u^\theta|^2d\mu
+\int |u^\theta|^4r^{-2}d\mu.
\]
For a pure-swirl datum, \(U_{\rm src}(0)=0\). The source slope used in the cited appendix is
\[
V_4(0)\sigma'_{\rm src}(0)
=-\int r^2F^4K(F^2)\,dm_5,
\quad K=-\partial_{zz}(-\Delta_5)^{-1},
\quad dm_5=r^3drdz.
\]

Use the slowly cut off periodic profile
\[
F_\epsilon(r,z)=\chi(\epsilon z)
\sqrt{f_0(r^2)+f_1(r^2)\cos z},
\quad f_i(x)=e^{-x}P_i(x),
\]
where \(\chi\) is smooth, compactly supported and nonnegative. Put \(x=r^2\), \(P=P_0+P_1\cos z\), and \(Q_i=(1-x)P_i+xP_i'\). Period averaging gives
\[
\epsilon V_{4,\epsilon}\to M_4C_V,\qquad
\epsilon D_{4,\epsilon}\to M_4C_D,\qquad
\epsilon V_{4,\epsilon}\sigma'_{\rm src,\epsilon}(0)
\to M_6C_\sigma,
\]
where \(M_j=\int\chi(Z)^j dZ\) and
\[
C_V=\frac12\int_0^\infty x^2(P_0^2+P_1^2/2)dx,
\]
\[
C_D=\frac12\int_0^\infty x\left[
3(Q_0^2+Q_1^2/2+xP_1^2/8)+P_0^2+P_1^2/2
\right]dx,
\]
\[
C_\sigma=-\frac12\int_0^\infty x^2e^{-3x}
P_0(x)P_1(x)(x-2)dx,
\]
for the elliptic response \(w_1=(x-2)e^{-x}\), satisfying
\((-\Delta_4+1)w_1=e^{-x}P_1\) with \(P_1=-4x^2+25x-26\).

All these integrals are polynomial-exponential integrals and hence exact rationals, evaluated using
\(\int_0^\infty x^ne^{-\lambda x}dx=n!/\lambda^{n+1}\).

## 2. Reproduce the paper seed

The source profile uses
\[
P_0^{\rm paper}=x^9+4x^2+25x+27.
\]
Its positivity conditions are
\[
P_0^{\rm paper}+P_1=x^9+50x+1>0,
\quad
P_0^{\rm paper}-P_1=x^9+8x^2+53>0.
\]
Exact integration gives
\[
C_\sigma^{\rm paper}=\frac{6,839,252}{59,049},\quad
C_V^{\rm paper}=\frac{9,280,836,575,509}{16},
\]
\[
C_D^{\rm paper}=\frac{59,395,882,399,455}{64},
\quad
\frac{C_D^{\rm paper}}{C_\sigma^{\rm paper}}
\approx8.0127262542\times10^9.
\]

## 3. Improved degree-10 candidate

Keep \(P_1,w_1\) fixed and use
\[
\boxed{P_0^\sharp(x)=x^{10}/64+4x^2+25x+27.}
\]
Then
\[
P_0^\sharp+P_1=x^{10}/64+50x+1>0,
\]
\[
P_0^\sharp-P_1=x^{10}/64+8x^2+53>0
\quad (x\ge0).
\]
The elliptic response is unchanged, so the same source-slope identity applies. Exact rational integration gives
\[
C_\sigma^\sharp=\frac{956,452}{59,049}>0,
\]
\[
C_V^\sharp=\frac{2,143,905,856,309,403}{131,072},
\quad
C_D^\sharp=\frac{6,820,780,410,386,355}{262,144}.
\]
Consequently,
\[
\frac{C_D^\sharp}{C_V^\sharp}\approx1.59073692306,
\quad
\frac{C_D^\sharp}{C_\sigma^\sharp}
\approx1.60636233902\times10^9.
\]
The quartic debit per unit initial source slope is reduced by a factor
\[
\frac{(C_D/C_\sigma)_{\rm paper}}
{(C_D/C_\sigma)_\sharp}
\approx4.98811884439.
\]
The degree-10 family \(P_0=4x^2+25x+27+cx^{10}\) has positivity threshold
\(c>37341/4576000\approx0.00816018\). A numerical one-parameter optimization gives \(c_{\rm opt}\approx0.01631968\); this optimizer is exploratory and is not needed for the certified candidate \(c=1/64\).

## 4. Interpretation and limits

This improves an explicit one-event source seed: the initial source slope remains positive while the quartic viscous debit per unit source slope drops by approximately fivefold. It does **not** show that the source criterion forces repeated positive events, controls the full source-current evolution, or yields singularity.

The slow-cutoff limit also retains the factor \(M_6/M_4\) in the limiting source slope; this cutoff-shape dependence must be tracked in any later optimization.

Classification:
- radial integral reductions: exact algebra;
- positivity: exact for the stated candidate;
- rational constants: checked by dependency-free exact arithmetic;
- one-parameter optimizer: floating-point exploratory value;
- Navier–Stokes trajectory / repeated-event argument / blow-up: not established.

