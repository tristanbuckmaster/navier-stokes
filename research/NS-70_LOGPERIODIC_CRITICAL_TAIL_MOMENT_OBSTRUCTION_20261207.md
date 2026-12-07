# NS-70 — Log-periodic critical-tail radial-moment obstruction

**Date:** 2026-12-07
**Task:** NS-70
**Base:** d9e975f1d8c6c2277833aa3551480e7f50f05bb7
**Evidence:** R1 exact radial-moment identity and Fourier multiplier argument; R2 exact-rational coefficient regression.
**Scope:** Exact log-periodic exterior tails of critical degree -3. No candidate profile or blow-up theorem.

## 1. Setup

Let s=log r and consider a smooth log-periodic exterior field
\[
E(r\omega)=r^{-3}B(s,\omega),\qquad B(s+L,\omega)=B(s,\omega),
\]
with div E=0 and period L>0. Define
\[
b(s)=\int_{S^2}B(s,\omega)\,d\omega,\qquad
c(s)=\int_{S^2}\omega\,[B(s,\omega)\cdot\omega],d\omega.
\]
For r0>0, set s0=log r0 and define the velocity contribution to the conservative similarity-momentum defect by
\[
G_R(E):=\int_{r_0<|x|<R}E(x)\,dx-\frac R2\int_{\partial B_R}E\,dS.
\]
This is the isolated exterior velocity term; it does not include pressure, nonlinear-stress, or transition-annulus contributions.

## 2. Exact log-radius identity

For a general smooth divergence-free field, the annular divergence theorem gives
\[
\int_{r_0<|x|<R}E\,dx
=R^3c_E(R)-r_0^3c_E(r_0),
\]
where c_E(r)=int_{S2} omega (E(r omega)·omega) d omega. Differentiating yields
\[
b_E(R)=3c_E(R)+R c_E'(R).
\]
The corresponding defect identity is
\[
G_R(E)=-\frac12R^3\big(c_E(R)+R c_E'(R)\big)-r_0^3c_E(r_0).
\]
For E=r^-3 B(log r,omega), c_E(r)=r^-3 c(log r) and b_E(r)=r^-3 b(log r). Therefore
\[
\boxed{b(s)=c'(s),\qquad
G_R(E)=c(s)-\frac12c'(s)-c(s_0).}
\]
The first identity is the solenoidal compatibility relation for a log-periodic critical tail.

## 3. Necessary and sufficient condition for convergence

Because c is L-periodic, q(s)=c(s)-c'(s)/2 is also L-periodic. A periodic continuous function has a limit as s tends to infinity if and only if it is constant. Thus G_R(E) converges as R tends to infinity if and only if q is constant.

If q(s)=K, then
\[
c'(s)-2c(s)=-2K.
\]
The general solution is c(s)=K+C e^{2s}. Periodicity forces C=0. Hence
\[
\boxed{G_R(E)\text{ converges as }R\to\infty
\quad\Longleftrightarrow\quad c(s)\text{ is constant}.}
\]
When c is constant, G_R(E)=0 identically. Equivalently, every nonzero Fourier coefficient of the radial moment must vanish. For c(s)=sum_n c_n exp(i n omega s), the defect multiplier is
\[
q_n=(1-i n\omega/2)c_n.
\]
The multiplier never vanishes for real omega, so no nonzero log-periodic radial-moment mode can be hidden by the drift-sphere subtraction.

This is a stronger compatibility condition than pointwise O(r^-3) decay: a critical log-periodic tail must have constant degree-one radial moment if its isolated exterior momentum defect is to converge.

## 4. Explicit divergence-free log-periodic witness

Let a be a fixed nonzero vector, Y=a·omega, and choose a smooth L-periodic scalar phi(s). Define
\[
A(x)=r^{-3}\phi(\log r)(a\times x),\qquad E=\nabla\times A.
\]
Direct differentiation gives E=r^-3 B with
\[
B=(\phi'-\phi)a+(3\phi-\phi')Y\omega.
\]
Equivalently, its radial and tangential spherical components are
\[
B_r=2\phi Y,\qquad
B_T=(\phi'-\phi)\nabla_{S^2}Y.
\]
Since Delta_S Y=-2Y, the divergence equation reduces to
\[
\partial_s B_r-B_r+\operatorname{div}_{S^2}B_T
=2\phi'Y-2\phi Y-2(\phi'-\phi)Y=0.
\]
Thus E is exactly divergence-free. Using the spherical moments
\[
\int_{S^2}\omega Y\,d\omega=\frac{4\pi}{3}a,
\qquad \int_{S^2}\nabla_{S^2}Y\,d\omega=\frac{8\pi}{3}a,
\]
one obtains
\[
b(s)=\frac{8\pi}{3}\phi'(s)a,\qquad
c(s)=\frac{8\pi}{3}\phi(s)a.
\]
The compatibility b=c' holds exactly.

Because phi and its derivatives are bounded, this witness has |E|=O(r^-3) and |grad E|=O(r^-4). Its exterior kinetic-energy, L6, and gradient-L2 tails are respectively bounded by constants times
\[
\int_{r_0}^\infty r^{-4}\,dr,\qquad
\int_{r_0}^\infty r^{-16}\,dr,\qquad
\int_{r_0}^\infty r^{-6}\,dr,
\]
so all three converge. Multiplying the vector potential by a smooth radial cutoff that vanishes near the origin and equals one for r≥1 gives a smooth global divergence-free field with the same exact exterior tail for r≥1 and finite kinetic energy. Its full-ball moment differs from the exterior-annulus quantity only by a fixed core contribution; that constant cannot remove the oscillation in R. This remains a kinematic field, not a Navier–Stokes solution.

Take phi(s)=cos(2 pi s/L), which is smooth and nonconstant. With s0=0, the defect is
\[
G_R(E)=\frac{8\pi}{3}
\left(\cos(2\pi s/L)+\frac{\pi}{L}\sin(2\pi s/L)-1\right)a.
\]
It is periodic and nonconstant: it equals zero at s=0 and -16 pi a/3 at s=L/2. Therefore it has no limit as R tends to infinity, despite E being smooth and divergence-free on the exterior and having the critical pointwise decay O(r^-3).

## 5. Proof boundary and relevance to DSS

**Established:** for an exact log-periodic critical tail, convergence of the isolated exterior momentum defect is equivalent to constancy of its radial degree-one moment. An explicit curl-generated solenoidal witness realizes every smooth periodic scalar moment profile up to a fixed vector factor.

**Not established:** that a candidate DSS profile has a nonconstant degree-one radial moment, that the full nonlinear/pressure/transition terms cannot cancel the oscillatory velocity contribution, or that the candidate profile exists. The criterion is a compatibility test for the isolated exterior contribution, not a global nonexistence theorem.

The exact-tail hypothesis is essential. This result is not inferred from a bare value estimate E=O(r^-3), nor from a decomposition W=W0+R with R=O(r^-3). Such a value bound does not imply the differentiated estimate ∇R=O(r^-4); the explicit kinematic counterexample `DSS_VALUE_TAIL_NOT_DIFFERENTIATED_TAIL_COUNTEREXAMPLE_20261207.md` is now on main.

The next PDE obligation is to compute the candidate profile's radial moment from its actual profile equations and determine whether the nonzero log-periodic modes vanish or are balanced by rigorously controlled core/transition terms. This is not a blow-up proof.
