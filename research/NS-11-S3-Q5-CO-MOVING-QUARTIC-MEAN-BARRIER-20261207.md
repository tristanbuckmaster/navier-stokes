# NS-11-S3: Q5 co-moving quartic-mean barrier criterion

**Task:** NS-11-S3, child of NS-11
**Base:** 5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae
**Evidence:** R1, conditional analytic criterion; not a blow-up theorem.

## Statement

Assume a smooth, sufficiently decaying axisymmetric-with-swirl solution of the 5D lift on an interval where eta>0 and Z=integral eta^4 dmu5>0:
\[
D_t\eta+2A\eta=\nu\Delta_5\eta,\quad
D_tA=-A^2+\eta^2-\Pi+\nu\Delta_5A,\quad
\operatorname{div}_5U=2A.
\]
Use the exact quartic identity from NS-11 / PR #1163 (merge 92089a8353a2596c844ec37c541d39a4dd7266ef):
\[
m'=m^2+7\operatorname{Var}_4(A)+\mathcal D_4,\quad
m=-\frac{\int A\eta^4}{Z},
\]
where
\[
\mathcal D_4=
\langle\Pi-\eta^2\rangle_4
+8\nu\langle\nabla A\cdot\nabla\log\eta\rangle_4
+12\nu\operatorname{Cov}_4(A,|\nabla\log\eta|^2).
\]

Fix a constant d>0 and define the co-moving barrier
\[
b(t)=m(t)+d,\qquad x(t,Y)=A(t,Y)+m(t)+d.
\]
Suppose:
1. Initially, m0+d>0 and x(0,Y)>0 for all Y, with the properness/decay needed for a first-contact argument.
2. A global source lower bound holds: eta^2-Pi >= -B(t), B(t)>=0.
3. The quartic debt obeys D4(t)>=-C(t), C(t)>=0.
4. The variance surplus persists:
\[
7\operatorname{Var}_4(A(t))\ge2m(t)d+d^2+B(t)+C(t)+\varepsilon
\]
for some epsilon>0.
5. The quartic swirl mass satisfies Z(t)>=Z_*>0.

Then
\[
m'\ge m^2+7\operatorname{Var}_4(A)-C
\ge(m+d)^2+B+\varepsilon=b^2+B+\varepsilon.
\]
Thus b'=m' pays the first-contact barrier inequality for x=A+b. At a first zero of x, grad A=0 and Delta A>=0, so the A equation gives D_t x>=epsilon, contradicting first contact from above. Hence x>0 throughout the interval.

## Inverse-cubic moment contradiction

Set
\[
M_3(t)=\int x^{-3}\eta^4\,d\mu_5,\qquad
M_2(t)=\int x^{-2}\eta^4\,d\mu_5.
\]
Direct product differentiation, div_5 U=2A, and integration by parts give
\[
M_3'=-3M_2
+3\int x^{-4}(b^2-b'-\eta^2+\Pi)\eta^4\,d\mu_5
-12\nu\int x^{-5}|\eta^2\nabla A-x\eta\nabla\eta|^2\,d\mu_5.
\]
The global source bound and b'>=b^2+B+epsilon make the second term nonpositive, so M3'<=-3M2.

The co-moving choice makes the first x-moment exact:
\[
\int x\eta^4\,d\mu_5
=\int(A+m+d)\eta^4\,d\mu_5=dZ.
\]
Jensen with probability measure Z^{-1}eta^4 dmu5 gives M2>=Z/d^2>=Z_*/d^2. Therefore
\[
M_3'\le-\frac{3Z_*}{d^2}.
\]
But M3 remains strictly positive while x>0 and eta is nonzero. Integrating shows no smooth solution can satisfy all five hypotheses for an interval of length
\[
\boxed{T_c=\frac{M_3(0)d^2}{3Z_*}}
\]
or longer. This is a conditional contradiction criterion only.

## Initial feasibility screen

A necessary initial lower bound for d is
\[
d>d_{\min}:=\max\{0,-m_0,\sup_Y[-A_0(Y)-m_0]\}.
\]
If initial B0,C0 are available, the variance condition also requires
\[
d^2+2m_0d<7\operatorname{Var}_4(A_0)-B_0-C_0-\varepsilon.
\]
When its radicand is positive, the corresponding upper endpoint is
\[
d_{\max}=-m_0+\sqrt{m_0^2+7\operatorname{Var}_4(A_0)-B_0-C_0-\varepsilon}.
\]
An initial seed can pass only if d_min<d_max. Persistence of the four trajectory estimates is a separate and currently open obligation.

## Evidence and remaining gaps

The companion exact-rational checker validates the moving-weight algebra, p=3 diffusion square, barrier sign, variance-surplus arithmetic, Jensen bound and scalar time identity in normal, -O and -OO Python modes. It does not validate PDE integrations by parts or the trajectory hypotheses.

The decisive missing estimates are a global lower bound for eta^2-Pi, a lower bound for D4, persistence of the variance surplus, and a positive lower bound for Z. No admissible finite-energy seed satisfying the full interval hypotheses has been exhibited, and no continuation/breakdown argument is proved.


## 7. Direct Riccati comparison

The variance-surplus hypothesis already gives
\[
b'=m'\ge b^2+B(t)+\varepsilon\ge b^2+\varepsilon.
\]
For \(\varepsilon>0\), scalar comparison with \(y'=y^2+\varepsilon\), \(y(0)=b_0=m_0+d>0\), yields
\[
y(t)=\sqrt{\varepsilon}\tan\!\left(
\arctan\frac{b_0}{\sqrt{\varepsilon}}+\sqrt{\varepsilon}\,t
\right),
\qquad
T_R=\frac{\pi/2-\arctan(b_0/\sqrt{\varepsilon})}{\sqrt{\varepsilon}}.
\]
Thus \(b\) cannot remain finite past \(T_R\) while the debt and variance-surplus hypotheses persist. In the limit \(\varepsilon=0\), the comparison time is \(1/b_0\).

This direct Riccati consequence does not require the additional \(Z_*\) hypothesis used by the inverse-cubic moment route. The latter is a separate weighted-moment contradiction certificate, with a different explicit time \(T_c\). Both remain conditional on the same unresolved trajectory estimates.
