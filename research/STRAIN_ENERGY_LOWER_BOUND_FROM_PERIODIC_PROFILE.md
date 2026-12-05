# \(L^2\) strain lower bound from periodic profile enstrophy

**Correction dated 2026-12-05:** the earlier \(A,B\)-only space-time Gagliardo–Nirenberg step was not justified. Spatial interpolation at each time does not, by itself, control the space-time \(L^4\) norm from only the two space-time \(L^2\) norms. The valid estimates below include time-uniform quantities.

## 1. Enstrophy identity

For a smooth periodic-up-to-isometry strong profile, let
\[
\omega=\nabla\times W,\qquad
S=\frac12(\nabla W+\nabla W^\mathsf T),
\]
and define
\[
A^2=\int_0^P\int_{\mathbb R^3}|\omega|^2,\qquad
B^2=\int_0^P\int_{\mathbb R^3}|\nabla\omega|^2.
\]
The global profile enstrophy balance is
\[
\mathcal T:=\int_0^P\int_{\mathbb R^3}\omega^\mathsf TS\omega
=\frac14A^2+B^2.
\]

## 2. Corrected space-time estimates

Set
\[
M=\operatorname*{ess\,sup}_{s\in[0,P]}\|\omega(s)\|_2,\quad
Q=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla\omega(s)\|_2,\quad
N=\operatorname*{ess\,sup}_{s\in[0,P]}\|\omega(s)\|_6.
\]
At each \(s\), spatial Sobolev interpolation gives
\[
\|\omega(s)\|_4^4
\le C_S^3\|\omega(s)\|_2\|\nabla\omega(s)\|_2^3.
\]
Using the time-uniform bounds \(M,Q\) and integrating,
\[
\|\omega\|_{L^4_{s,y}}^4
\le C_S^3 M Q B^2,
\qquad
\|\omega\|_{L^4_{s,y}}^2
\le C_S^{3/2}(MQ)^{1/2}B.
\]
A second estimate follows from \(N\):
\[
\|\omega\|_{L^4_{s,y}}^4
\le N^3\int_0^P\|\omega(s)\|_2ds
\le N^3P^{1/2}A,
\]
hence
\[
\|\omega\|_{L^4_{s,y}}^2
\le N^{3/2}P^{1/4}A^{1/2}.
\]
Finally, if \(|\omega|\le C_\omega(1+|y|)^{-2}\), then
\[
\|\omega\|_{L^4_{s,y}}^2\le C_\omega A.
\]

Define
\[
K_4=\min\{C_S^{3/2}(MQ)^{1/2}B,\,
N^{3/2}P^{1/4}A^{1/2},\,C_\omega A\}.
\]
Hölder's inequality and the enstrophy identity yield
\[
\boxed{\|S\|_{L^2([0,P]\times\mathbb R^3)}
\ge\frac{\frac14A^2+B^2}{K_4}.}
\]

The strong-profile pointwise bounds make \(M,N,Q\) finite. If
\[
|\omega(s,y)|\le C_\omega(1+|y|)^{-2},\qquad
|\nabla\omega(s,y)|\le C_{\nabla\omega}(1+|y|)^{-3},
\]
then
\[
M\le C_\omega(4\pi/3)^{1/2},\quad
N\le C_\omega(4\pi/495)^{1/6},\quad
Q\le C_{\nabla\omega}(2\pi/15)^{1/2}.
\]
These are profile-dependent bounds, not universal constants.

## 3. Why \(A,B\) alone are insufficient

A smooth time-concentration family
\[
\omega_\epsilon(s,y)=\epsilon^{-1/2}
\phi((s-s_0)/\epsilon)\psi(y),
\]
periodically extended in \(s\), can keep \(A,B\) fixed while its space-time \(L^4\) norm grows like \(\epsilon^{-1/4}\). Choose \(\phi\) supported inside one period and \(\psi\) smooth, compactly supported, and divergence-free. This is a functional counterexample to an \(A,B\)-only interpolation inequality, not a solution of the profile equation.

## 4. Scope

The corrected strain estimate is a necessary inequality for the strong smooth profile, once the time-uniform quantities are bounded. It does not apply directly to the weak profile before the regularity/decay upgrade. It is not a contradiction and does not prove blow-up. The Hardy-enhanced weighted-strain estimate and its joint certificate checks are in HARDY_ENHANCED_WEIGHTED_STRAIN_BOUND.md.
