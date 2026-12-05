# First-moment limit gives the sharp superlevel-mass bound

**Date:** 2026-12-05  
**Status:** exact conditional concentration inequality derived from the real-order strain-excess hierarchy.  
**Scope:** a necessary enstrophy-weighted concentration condition for a profile with a certified global principal-strain cap; not a profile construction or a blow-up theorem.

## 1. Setup

Let \(W(s,y)\) satisfy the smoothness, decay, periodicity and averaged enstrophy identity assumptions of the real-order strain-excess hierarchy. Define
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S),
\]
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
Assume a **global essential cap**
\[
\lambda\le M\quad\text{a.e.},\qquad M>\tfrac14,
\]
and put
\[
\delta=M-\tfrac14,\qquad
X=\frac{(\lambda-\tfrac14)_+}{\delta}.
\]
Then \(0\le X\le1\). Define the enstrophy-weighted probability measure
\[
d\mu=\frac{|\Omega|^2}{B}\,d(\text{similarity time}\times\text{space}),
\]
where the similarity-time average is normalized over one period. Let
\[
r=\frac{\nu A}{B\delta}.
\]

## 2. First-moment lower bound from the real-order hierarchy

For every real \(q>1\), the moment hierarchy gives
\[
\mathbb E_\mu[X^q]
=\frac{\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}}{B\delta^q}
\ge qr-(q-1)=1-q(1-r).
\tag{1}
\]
If \(r>1\), the right side is strictly greater than one for every \(q>1\), contradicting \(0\le X\le1\). Thus any profile satisfying the global cap must have
\[
\boxed{r\le1,\qquad M-\tfrac14\ge\frac{\nu A}{B}.}
\tag{2}
\]
For \(r\le1\), \(X^q\to X\) pointwise as \(q\downarrow1\), and \(0\le X^q\le1\). Dominated convergence therefore applies to the probability measure \(\mu\). Taking \(q\downarrow1\) in (1) yields
\[
\boxed{\mathbb E_\mu[X]\ge r.}
\tag{3}
\]
This first-moment inequality is a valid consequence of the \(q>1\) family under the global cap. It does not assert that the threshold-integral proof itself is valid at moment order one.

## 3. Sharp superlevel-mass lower bound

For \(0<\eta\le1\), let
\[
P_\eta=\mu\{X>1-\eta\}.
\]
On the superlevel set \(X\le1\), and on its complement \(X\le1-\eta\). Hence
\[
\mathbb E_\mu[X]
\le P_\eta+(1-\eta)(1-P_\eta)
=1-\eta+\eta P_\eta.
\]
Combining with (3),
\[
\boxed{
P_\eta\ge
\max\left\{0,\frac{r-(1-\eta)}{\eta}\right\}
=
\max\left\{0,1-\frac{1-r}{\eta}\right\}.
}
\tag{4}
\]
Equivalently, at least this fraction of the enstrophy-weighted space-time measure must satisfy
\[
\lambda>\tfrac14+(1-\eta)(M-\tfrac14).
\]
For the exact rational example \(r=9/10\), \(\eta=1/2\), (4) gives
\[
P_{1/2}\ge\frac45.
\]
This is stronger than the earlier \(q=2\) bound \(11/15\) and \(q=3\) bound \(23/35\).

## 4. Why the first-moment limit is optimal among all higher moments

For \(q>1\), write \(a=1-\eta\), \(\epsilon=1-r\), and
\[
F(q)=\frac{1-\epsilon q-a^q}{1-a^q}.
\]
The \(q\)-moment superlevel argument gives \(P_\eta\ge\max(0,F(q))\). For \(0<\eta<1\), set \(b=-\log a>0\). Direct differentiation gives
\[
F'(q)=
\epsilon\,
\frac{-1+(1+bq)e^{-bq}}{(1-e^{-bq})^2}.
\]
Since \(e^{bq}>1+bq\) for \(bq>0\), \(F'(q)<0\) when \(r<1\). If \(r=1\), \(F(q)=1\) for every \(q\). Therefore the strongest member of the entire \(q>1\) family is the limit \(q\downarrow1\), precisely (4). Searching higher integer moments cannot improve this particular superlevel-mass conclusion.

The endpoint \(\eta=1\) is valid and gives \(P_1=\mu\{X>0\}\ge r\). The endpoint \(\eta=0\) is excluded because the denominator vanishes and the event is empty.

## 5. What this does and does not establish

This result forces enstrophy-weighted concentration near the global maximum of the principal strain, provided a true all-space, all-similarity-time cap \(M\) exists. It supplies a sharp necessary diagnostic for candidate profiles and a minimum admissible value of the cap.

It does **not** establish that such a cap exists, that a profile saturates the concentration estimate, or that the profile can be matched to smooth unforced initial data. A finite-grid maximum is insufficient: a global cap still needs validated spatial interpolation, tail control and time-uniform coverage. The result is not a finite-time blow-up theorem.

## 6. Reproducibility

Run python3 -B research/check_superlevel_first_moment_limit.py.

The companion checker uses exact rational arithmetic for the probability bound, the \(r=9/10,\eta=1/2\) comparison, endpoint cases, and monotonicity comparisons at rational sample orders. The derivative sign for arbitrary real \(q>1\) is proved analytically above.
