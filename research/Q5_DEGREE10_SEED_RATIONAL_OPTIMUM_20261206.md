# Q5 degree-10 seed: exact rational near-optimum

**Date:** 2026-12-06  
**Predecessor:** merged PR #1058, commit `e4a78ea0d63d4452f1256132cc5e2c8181a89f9c`  
**Status:** exact optimization of the explicit one-event seed family; not a repeated-source or blow-up theorem.

## 1. Seed family and radial coefficients

Keep
\[
P_1(x)=-4x^2+25x-26,\qquad w_1(x)=(x-2)e^{-x},
\]
and vary
\[
P_0(x;c)=cx^{10}+4x^2+25x+27,\qquad c>0.
\]
The positivity factors are
\[
P_0+P_1=cx^{10}+50x+1>0,\qquad
P_0-P_1=cx^{10}+8x^2+53>0.
\]
Also
\[
(-\Delta_4+1)w_1=e^{-x}P_1.
\]

Write \(g=(u^\theta)^2=xe^{-x}(P_0+P_1\cos z)\). Then
\[
D_4=\frac34\int |\nabla g|^2\,d\mu+\int g^2/r^2\,d\mu,
\quad g_r=2re^{-x}(Q_0+Q_1\cos z),\quad
 g_z=-xe^{-x}P_1\sin z,
\]
where \(Q_i=(1-x)P_i+xP_i'\). Averaging over one axial period and using \(r\,dr=dx/2\) gives the exact radial constants
\[
C_V(c)=\frac12\int_0^\infty x^2(P_0^2+P_1^2/2)e^{-2x}\,dx,
\]
\[
C_D(c)=\frac12\int_0^\infty x\left[
3(Q_0^2+Q_1^2/2+xP_1^2/8)+P_0^2+P_1^2/2
\right]e^{-2x}\,dx,
\]
\[
C_\sigma(c)=-\frac12\int_0^\infty x^2P_0P_1(x-2)e^{-3x}\,dx.
\]
All are evaluated by \(\int_0^\infty x^ne^{-\lambda x}dx=n!/\lambda^{n+1}\).

## 2. Exact rational optimization

Because \(P_0\) is affine in \(c\), the debit is quadratic and the source coefficient is linear:
\[
D(c)=C_D(c)=D_0+D_1c+D_2c^2,\qquad
S(c)=C_\sigma(c)=S_0+S_1c.
\]
The exact coefficients are
\[
D_0=\frac{101955}{64},\quad
D_1=-\frac{2330922825}{16},\quad
D_2=\frac{6821376709021875}{64},
\]
\[
S_0=-\frac{12908}{729},\qquad
S_1=\frac{128128000}{59049}.
\]
Thus \(S(c)>0\) precisely for
\[
c>c_{\min}=-S_0/S_1=\frac{37341}{4576000}.
\]

For \(R(c)=D(c)/S(c)\), its derivative has the sign of
\[
N(c)=D_2S_1c^2+2D_2S_0c-A,\qquad A=S_1D_0-S_0D_1.
\]
Moreover,
\[
N'(c)=2D_2S(c)>0\qquad(c>c_{\min}),
\]
so there is at most one admissible minimizer. Exact rational evaluation gives
\[
N(16319/10^6)<0<N(16320/10^6),
\]
with endpoint values
\[
-\frac{16273426784607394787}{6298560000},\qquad
\frac{4686022620300637}{3936600}.
\]
Therefore the unique minimizer lies in the certified interval
\[
\boxed{0.016319<c_*<0.016320}.
\]
The decimal value \(c_*\approx0.0163196846\) is only a display of this rational enclosure.

A convenient rational seed is \(c=1/61\), slightly above the minimizer. Its exact constants are
\[
C_V=\frac{2143903760199203}{119072},\quad
C_D=\frac{3410404171613565}{119072},\quad
C_\sigma=\frac{64349572}{3601989},
\]
and
\[
R(1/61)=\frac{28768707989944199955}{17944337792}
\approx1.603219261887\times10^9.
\]
For comparison,
\[
R_{\rm paper}=\frac{501038208543631185}{62530304}
\approx8.012726254196\times10^9,
\]
while the merged \(c=1/64\) candidate has
\[
R(1/64)=\frac{57537180350414839485}{35818307584}
\approx1.606362339021\times10^9.
\]
Hence \(R(1/61)<R(1/64)<R_{\rm paper}\), and the paper-to-\(1/61\) debit/source improvement is exactly
\[
\frac{79302066758164285469}{15867084048650624254}
\approx4.997897944891.
\]

## 3. Axial cutoff factor

For \(F_\varepsilon(r,z)=\chi(\varepsilon z)
\sqrt{e^{-x}(P_0(x;c)+P_1(x)\cos z)}\), write
\(M_j=\int_\mathbb R\chi(Z)^j\,dZ\). The slow-cutoff limits retain
\[
\varepsilon V_{4,\varepsilon}\to M_4C_V,\quad
\varepsilon D_{4,\varepsilon}\to M_4C_D,\quad
\varepsilon V_{4,\varepsilon}\sigma'_{\rm src,\varepsilon}(0)
\to M_6C_\sigma.
\]
Thus the actual asymptotic debit/source ratio includes \(M_4/M_6\). If \(0\leq\chi\leq1\), then \(M_6\leq M_4\). Smooth cutoffs with a plateau of length \(2L\) and fixed-width smooth transitions satisfy \(M_j=2L+O(1)\), so \(M_6/M_4\to1\) as \(L\to\infty\). Every finite \(L\) still gives a compactly supported axial envelope and finite-energy datum. The fivefold improvement is unchanged when comparing profiles with the same cutoff.

## 4. Verification and boundary of the claim

`verify_q5_degree10_seed_optimum.py` uses explicit `require` checks rather than Python `assert`; therefore all checks remain active under normal, `-O`, and `-OO` execution. It verifies positivity, the elliptic response, exact radial constants, the source-positivity threshold, monotonicity of the derivative numerator, the rational optimizer bracket, and the debit/source comparisons.

This is an exact improvement to the explicit **initial seed** and its one-time source/debit ratio. It does not prove that the actual Navier–Stokes trajectory sustains positive source production, does not establish repeated events, and does not establish finite-time blow-up. The next PDE gate remains a same-trajectory estimate for the signed post-cut source history with the physical quartic debit counted once.
