# NS-11-INTEGRATED — Sharp signed-source bounds from integrated cell data

Date: 2026-12-07 UTC  
Task: NS-11-INTEGRATED, master-coordinated follow-up to NS-11-SIGNED.  
Dependency: NS-11-SIGNED, canonical merge 10e59b0243f6c1e54509aa3feed940b26783f0b9.  
Evidence: R1 scalar optimization theorem and exact-rational regression.  
**The source constraints below are not established for an actual Navier–Stokes solution.**

## Why integrated data matters

The [signed Picone receiver](NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md)
uses
\[
m(s)\le \int_s^T\frac{|\phi'|^2}{a}-\int_s^T F\phi^2
\]
under its stated finite-continuation hypotheses. Its first implementation
accepts pointwise signed source lower bounds. Energy estimates may instead
provide only time-integrated information. A bound on the signed integral
alone cannot control the weighted integral when positive and negative
contributions can concentrate at different times.

This note identifies precisely one sufficient additional input: a bound on
the integral of the source's negative part. It derives the sharp receiver
for those data, without assuming that the source is nonnegative or that
the Picone witness is monotone.

## 1. One-cell theorem

Let \(I\) be a finite interval of positive length, \(F\in L^1(I;\mathbb R)\),
and let \(w\) be measurable with
\[
0\le \ell\le w(t)\le u<\infty\quad\text{a.e.}
\]
Suppose the **integrated masses**, not densities, satisfy
\[
\int_I F\ge L,\qquad \int_I F_-\le D,\qquad D\ge0,
\tag{1}
\]
where \(F_-=\max(-F,0)\). Then
\[
\boxed{\int_I wF\ge
H(\ell,u,L,D):=\ell\max(0,L+D)-uD.}
\tag{2}
\]

### Proof

Write \(P=\int_I F_+\) and \(N=\int_I F_-\). Then
\(0\le N\le D\), \(P\ge0\), and \(P-N\ge L\). Thus
\[
\int_I wF\ge\ell P-uN
\ge g(N):=\ell\max(0,L+N)-uN.
\]
The function \(g\) is nonincreasing: its slopes are \(-u\) and
\(\ell-u\), both nonpositive. Consequently \(g(N)\ge g(D)\), which is (2).
Equivalently,
\[
H=\ell\max(L,-D)-(u-\ell)D.
\]
The max is necessary when a supplied lower bound \(L<-D\) is weaker than
the negative-part constraint itself.

### Sharpness, with the right scope

If \(\ell,u\) are the actual essential extrema of \(w\), (2) is the
infimum over **arbitrary integrable scalar sources** obeying (1).
For \(\ell<u\), put negative mass \(D\) in positive-measure neighborhoods
where \(w\) approaches \(u\), and positive mass \(\max(0,L+D)\) in disjoint
neighborhoods where \(w\) approaches \(\ell\). Normalized characteristic
densities give admissible \(L^1\) functions whose costs tend to (2).
Their signed mass is \(\max(L,-D)\ge L\). When \(\ell=u=c\), the cost is
\(c\int F\), and the exact optimum \(c\max(L,-D)\) is attained by a
constant signed source.

For a nonconstant continuous weight, an extremum may occur only at an
endpoint or isolated point. The sharp value is generally an infimum,
not an attained minimum in \(L^1\); endpoint Dirac masses are not integrable
densities. This sharpness statement says nothing about whether such sources
can arise from the Navier–Stokes equations.

If \(\ell,u\) are only loose bounding numbers, (2) remains valid, but sharpness
relative to the particular weight is not asserted.

## 2. Why a signed total alone is insufficient

If the actual essential maximum and minimum differ, fix the signed mass
at \(L\) and let the negative mass \(N\) grow. Put negative mass near the
maximum and positive mass \(N+L\) near the minimum, with \(N\) large enough
that \(N+L\ge0\). The weighted cost has leading term
\(-N(u-\ell)\), so it has no finite lower bound.

There is an explicit density example. On \([0,1]\), let \(w=(1+t)^2\).
Place positive mass \(N+2\) uniformly on \([0,1/4]\) and negative mass \(N\)
uniformly on \([3/4,1]\). The signed mass is exactly 2, whereas
\[
\int_0^1 wF=\frac{61}{24}-\frac94 N\longrightarrow-\infty.
\]
Thus a large favorable signed total cannot be safely inserted into a
nonconstant weighted contradiction without control of negative variation
or other time-localization information.

## 3. Exact P1 Picone receiver

Take a rational mesh \(t_0=s<\cdots<t_N=T\), positive coefficient lowers
\(a_i\), a continuous real P1 witness with values \(v_0=1,v_N=0\), and
cell data
\[
\int_{t_i}^{t_{i+1}}F\ge L_i,\qquad
\int_{t_i}^{t_{i+1}}F_-\le D_i.
\]
For \(\phi\) on one cell, its square has exact extrema
\[
u_i=\max(v_i^2,v_{i+1}^2),\qquad
\ell_i=
\begin{cases}
0,&v_iv_{i+1}\le0,\\
\min(v_i^2,v_{i+1}^2),&v_iv_{i+1}>0.
\end{cases}
\tag{3}
\]
An interior sign crossing must be included; endpoint squares alone would
give an incorrect positive lower weight.

Combining (2) cellwise with the signed Picone theorem gives
\[
\boxed{
m(s)\le B_h(v):=
\sum_i\frac{(v_{i+1}-v_i)^2}{a_i(t_{i+1}-t_i)}
-\sum_i H(\ell_i,u_i,L_i,D_i).
}
\tag{4}
\]
A proved \(m_*\le m(s)\) with \(m_*>B_h(v)\) rules out the stipulated
finite scalar continuation. There is no extra cell-width factor multiplying
\(L_i\) or \(D_i\), because they already denote integrated masses.

The per-cell constraint class is a Cartesian product; the source lower
bound is sharp for that class at a fixed witness. A single global bound on
\(\int F_-\) is a different allocation problem. Repeating that bound in each
cell is conservative but can be much weaker, and must not be called sharp
for the global-budget class.

## 4. Reproducible rational fixture

Use \(a_i=1\), mesh \(0,1/2,1\), values \(1,1/2,0\),
\(L_0=L_1=1/2\), and \(D_0=D_1=1/16\). Then
\[
(\ell_0,u_0)=(1/4,1),\qquad(\ell_1,u_1)=(0,1/4),
\]
\[
H_0=5/64,\qquad H_1=-1/64,\qquad
\sum H_i=1/16.
\]
The kinetic cost is exactly 1, so \(B_h=15/16\). For
\(m_*=19/20\), the strict scalar margin is \(1/80\).
The second cell can have an adverse weighted contribution despite its
positive signed total; this is retained in the calculation.

This is synthetic constraint data, not a sampled or certified PDE trajectory.
The implementation always retains the false flags for verified PDE
envelopes, realizability of extremal sources, and Navier–Stokes blow-up.

## 5. Validation and remaining obligations

The checker uses exact Fractions and the input validation of
[the signed receiver](signed_picone.py). Ten tests cover independent scalar
values, interior zero crossings, the rational fixture, clock/width units,
concentrating-density sharpness, the uncapped-negative-mass obstruction,
finite scalar allocation enumeration, monotonicity, and malformed inputs.

~~~sh
python3 research/test_ns11_integrated_picone.py
python3 -O research/test_ns11_integrated_picone.py
python3 -OO research/test_ns11_integrated_picone.py
python3 research/signed_picone_integrated.py
~~~

The first run passed all ten tests in 0.002 seconds. An independent reviewer
checked the source-mass optimization, the required sharpness qualifications,
the exact P1 extrema, and the receiver's inequality direction.

For the Q5 application, \(F\) must be the complete same-trajectory signed
source from the pinned quartic identity, including pressure, swirl and both
viscous terms. The outstanding analytic task is to prove compatible \(L_i\)
and \(D_i\), a valid opening \(m_*\), and the observer regularity/normalizer
through the same horizon. No new PDE source estimate or singular solution
has been constructed here.
