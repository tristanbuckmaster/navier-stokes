# DSS critical-gradient Lorentz ladder from similarity-time decay

**Date:** 2026-12-07 00:30 UTC
**Status:** conditional rearrangement/scaling lemma; no DSS profile or blow-up solution is constructed.
**Parent:** `DSS_LOG_DECAY_STRONG_CRITICAL_ENDPOINT_20261207.md`.

## 1. Setup and critical scaling

Fix `p>3/2` in three dimensions and set
\[
\alpha=1-\frac{3}{2p},\qquad q=\alpha^{-1}.
\]
For `\tau=T-t`, `s=-\log(\tau/T)`, the physical gradient norm has the form
\[
G(t)=\|\nabla u(t)\|_p
=\tau^{-1/q}A(s),\qquad A(s)=\|\nabla U(s)\|_p.
\]
On a terminal interval, `dt=d\tau`. The critical Lorentz scale is therefore determined by the rearrangement of
\[
g(\tau)=\tau^{-1/q}A(\log(T/\tau)).
\]

## 2. Rearrangement identity

Assume `g` is nonincreasing as a function of `\tau` on `(0,\tau_0)` (equivalently, the physical norm is nondecreasing as `t\uparrow T`). Then its decreasing rearrangement on that terminal interval is `g^*(a)=g(a)`, up to the harmless endpoint convention.

For every finite Lorentz secondary index `0<r<\infty`, the Lorentz quasi-norm is
\[
\begin{aligned}
\|G\|_{L^{q,r}(T-\tau_0,T)}^r
&\asymp \int_0^{\tau_0}
       [a^{1/q}g^*(a)]^r\,\frac{da}{a}\\
&=\int_0^{\tau_0}
       A(\log(T/a))^r\,\frac{da}{a}\\
&=\int_{s_0}^{\infty}A(s)^r\,ds.
\end{aligned}
\]
The constants depend only on the chosen Lorentz norm convention; the finiteness equivalence is exact. For `r=\infty`,
\[
\|G\|_{L^{q,\infty}}\asymp
\operatorname*{ess\,sup}_{s\ge s_0}A(s).
\]
Thus the Lorentz secondary index tests the integrability of the similarity-time amplitude, while the first index `q` is fixed by Navier--Stokes scaling.

A sufficient condition for the required monotonicity is that `A` is positive and differentiable eventually and
\[
\frac{A'(s)}{A(s)}\longrightarrow0.
\]
Indeed, `d\log g(Te^{-s})/ds=1/q+A'(s)/A(s)>0` for all sufficiently large `s`. If monotonicity is not known, the rearrangement step must be proved separately; pointwise comparison alone is not silently substituted for rearrangement.

## 3. Power/logarithmic amplitude classification

For the model
\[
A(s)\asymp(1+s)^{-\beta}[\log(e+s)]^{-\gamma},
\]
with the physical norm ultimately monotone as above, every finite Lorentz index `r` satisfies
\[
G\in L^{q,r}
\quad\Longleftrightarrow\quad
\beta r>1
\quad\text{or}\quad
\beta r=1\ \text{and}\ \gamma r>1.
\]
It diverges if `\beta r<1`, or if `\beta r=1` and `\gamma r\le1`. This follows by applying the power/log integral test to `\int A(s)^r ds`.

For weak-`L^q=L^{q,\infty}`, the condition is simply boundedness of `A`. In this model that holds when `\beta>0`, or when `\beta=0,\gamma\ge0`; it fails when the amplitude grows without bound.

The strong space is the special case `r=q`. Hence the earlier strong-endpoint threshold is recovered, while the full Lorentz ladder distinguishes intermediate spaces such as `L^{q,2}`, `L^{q,1}`, and weak-`L^q`.

## 4. Consequence for recurrent DSS amplitudes

If `A(s)` is periodic and nonzero in `L^r) on one period, then
\[
\int_{s_0}^{\infty}A(s)^r ds=\infty
\]
for every finite `r>0`. Under the monotone-rearrangement hypothesis, the physical critical gradient belongs to weak-`L^q` when `A` is bounded, but to no finite-secondary-index `L^{q,r}` space.

For approximate recurrence, if translated cell amplitudes `A_n` converge in `L^r(0,P)` to a nonzero `A_*`, then reverse triangle inequality gives a uniform positive lower bound on each sufficiently late cell's `L^r) mass. The same divergence follows. This part is a direct measure argument and does not need pointwise periodicity.

## 5. Proof obligations and limitations

1. Establish the global `L^p_x) gradient amplitude; local annular control is insufficient.
2. Verify eventual monotonicity of the physical norm, or prove a suitable rearrangement comparison by another argument.
3. Verify the profile/error decomposition in the same global `L^p) topology.
4. Keep the Lorentz membership statement separate from any continuation theorem. A continuation criterion must match the exact `(p,q,r)`, domain, endpoint and solution class.
5. This lemma does not construct a DSS profile, validate the missing certificate, or prove blow-up.

The main utility is diagnostic: it determines which critical Lorentz regularity classes a proposed recurrent or slowly decaying DSS amplitude can and cannot satisfy, rather than treating strong and weak endpoints as the only alternatives.

## 6. Exact-rational regression

`check_dss_critical_lorentz_ladder.py` checks the critical scaling line and the power/logarithmic thresholds for rational secondary indices. It verifies the algebraic threshold classification, not the monotonicity or PDE hypotheses.
