# Uniform phase-recurrence obstruction at the critical gradient endpoint

**Date:** 2026-12-07  
**Status:** exact conditional lemma with rational regression; no Navier–Stokes profile is constructed.

## 1. Scaling identity

In three dimensions write
\[
u(t,x)=\tau^{-1/2}U(s,x/\sqrt\tau),\quad
s=-\log(\tau/T),\quad \tau=T-t.
\]
For finite \(p>3/2\), set
\[
A_p(s)=\|\nabla U(s)\|_{L^p},\quad
\alpha=1-\frac{3}{2p},\quad q_c=\alpha^{-1}.
\]
Then
\[
\|\nabla u(t)\|_p=\tau^{-\alpha}A_p(s),\qquad dt=\tau ds,
\]
and therefore
\[
\int_{t_0}^{T}\|\nabla u(t)\|_p^{q_c}\,dt
=\int_{s_0}^{\infty}A_p(s)^{q_c}\,ds.
\]
This is the critical gradient mixed-norm line \(2/q+3/p=2\). The equality is exact, including cancellation of all powers of \(T\).

## 2. Uniform phase-recurrence lemma

Let \(P>0\), and let \(A_*:[0,P]\to[0,\infty)\) be measurable. Suppose there is a measurable set \(E\subset[0,P]\) with positive measure \(m=|E|>0\), and a number \(a>0\), such that
\[
A_*(\theta)\ge a\quad\text{for a.e. }\theta\in E.
\]
Suppose the tracked amplitude has uniform phase recurrence:
\[
\varepsilon_n:=
\mathop{\rm ess\,sup}_{0\le\theta<P}
|A_p(s_0+nP+\theta)-A_*(\theta)|
\longrightarrow0.
\]
Then for all sufficiently large \(n\), \(\varepsilon_n\le a/2\), so
\[
\int_{s_0+nP}^{s_0+(n+1)P}A_p(s)^{q_c}\,ds
\ge m(a/2)^{q_c}.
\]
Summing over infinitely many disjoint periods gives
\[
\boxed{\int_{s_0}^{\infty}A_p(s)^{q_c}\,ds=\infty.}
\]
Consequently the physical gradient does not belong to the strong critical space
\(L_t^{q_c}L_x^p\) near \(T\).

This strengthens the exact-periodic observation: exact periodicity is unnecessary. Uniform convergence of the phase amplitude to a nontrivial periodic reference suffices. Summability of \(\varepsilon_n\) is also unnecessary; convergence to zero is enough.

## 3. What the lemma does not establish

- It does not establish that a candidate DSS profile exists.
- It does not show that the physical solution's global \(L^p\) gradient amplitude tracks the profile.
- Local annular convergence cannot be substituted for global \(L^p(\mathbb R^3)\) convergence.
- Failure of a strong critical gradient norm is not itself a blow-up theorem; one must identify a continuation theorem whose exact hypotheses require that norm.
- A profile recurring only up to a spatial orthogonal map is compatible with scalar amplitude recurrence because orthogonal maps preserve gradient \(L^p\) norms. A phase-dependent non-orthogonal transformation is not covered.

## 4. Weak endpoint is compatible

If \(A_p(s)\le M\), then
\[
\|\nabla u(t)\|_p\le M(T-t)^{-1/q_c}.
\]
Thus the time function belongs to weak \(L^{q_c}\), since
\[
|\{t<T: M(T-t)^{-1/q_c}>\lambda\}|
\le M^{q_c}\lambda^{-q_c}.
\]
The strong endpoint divergence above and this weak endpoint bound can hold simultaneously. This is why the result must not be misreported as an ESS contradiction.

## 5. Exact-rational regression

The companion checker verifies the critical exponent at \(p=2,3,6\), the exact finite-period lower bound for rational \(a,m\), and the weak-Lorentz distribution estimate. The checker tests algebra and the quantitative lemma only; it does not verify PDE hypotheses.
