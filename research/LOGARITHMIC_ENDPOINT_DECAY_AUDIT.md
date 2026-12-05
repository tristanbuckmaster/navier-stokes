# Logarithmic refinement at the critical profile-decay endpoint

**Date:** 2026-12-05
**Status:** conditional cutoff/decay extension; not a profile construction or blow-up theorem.

## 1. Critical power

For the period-averaged enstrophy identity in dimension \(d\ge2\), the absolute-convergence cutoff argument with
\[
|\nabla^jW(y)|=O(|y|^{-\alpha-j})
\]
requires \(\alpha>(d-2)/2\). At the endpoint \(\alpha=(d-2)/2\), the enstrophy tail is logarithmically divergent under a pure power bound.

A natural endpoint refinement is
\[
|\nabla^jW(y)|
\le C |y|^{-\alpha-j}(\log |y|)^{-\beta},
\qquad j=0,1,2,\quad |y|\ge2,
\]
with \(\alpha=(d-2)/2\) and \(\beta>1/2\). Assume the corresponding pressure-gradient bound
\[
|\nabla q(y)|
\le C |y|^{-2\alpha-1}(\log |y|)^{-2\beta},
\]
and the same smoothness, similarity-periodicity, pressure normalization and uniform-in-time hypotheses as in the polynomial-tail cutoff audit.

## 2. Enstrophy integrability

At the endpoint,
\[
\int_{|y|\ge R}|\nabla W|^2\,dy
\lesssim
\int_R^\infty
r^{d-1-2\alpha-2}(\log r)^{-2\beta}\,dr
=
\int_R^\infty\frac{dr}{r(\log r)^{2\beta}}.
\]
This integral converges exactly when \(2\beta>1\), and then
\[
\int_{|y|\ge R}|\nabla W|^2\,dy
=O((\log R)^{1-2\beta}).
\]
Thus \(\beta>1/2\) supplies the finite enstrophy needed by this identity. At \(\beta=1/2\), the tail diverges like \(\log\log R\).

## 3. Cutoff errors

The time, dilation, amplitude and dilation-divergence cutoff errors have the same leading annular order as in the power-decay calculation:
\[
O\!\left(R^{d-2\alpha-2}(\log R)^{-2\beta}\right).
\]
At \(\alpha=(d-2)/2\), this becomes
\[
O((\log R)^{-2\beta})\longrightarrow0
\quad\text{for }\beta>1/2.
\]

The nonlinear and pressure cutoff errors retain the stronger power
\[
O\!\left(R^{d-3\alpha-3}(\log R)^{-3\beta}\right)
=O\!\left(R^{-d/2}(\log R)^{-3\beta}\right),
\]
which also tends to zero. The viscous and cubic bulk terms are integrable under these assumptions; the enstrophy tail is the controlling condition.

The same estimates are uniform in similarity time. In particular, the tails of
\[
G(s)=\|\nabla W(s)\|_2^2
\]
and of the differentiated cutoff identity are \(O((\log R)^{1-2\beta})\). Therefore the uniform-convergence argument used in the polynomial-tail audit still yields \(G\in C^1\) and the pointwise enstrophy identity, provided the stated uniform bounds hold.

## 4. Endpoint conclusion

For the specific absolute-convergence/cutoff proof:
- \(\alpha>(d-2)/2\) works with pure power decay.
- At \(\alpha=(d-2)/2\), the logarithmic refinement works for \(\beta>1/2\).
- The pure-power endpoint \(\beta=0\), and the logarithmic boundary \(\beta=1/2\), do not provide finite enstrophy by this estimate.

This is a sufficient endpoint condition for this proof method, not a necessary condition for every possible renormalized identity. Additional cancellation or a different notion of solution may permit other endpoint formulations.

## 5. Three-dimensional specialization

In \(d=3\), the critical power is \(\alpha=1/2\). Thus
\[
|\nabla^jW(y)|
=O\!\left(|y|^{-1/2-j}(\log|y|)^{-\beta}\right),
\qquad \beta>\tfrac12,
\]
is sufficient for the enstrophy-tail and leading cutoff estimates above.

This does not place the November 2026 formal profile at the endpoint: its recorded \(O(|y|^{-1-j})\) derivative decay is strictly stronger. The result instead characterizes a larger borderline class for independent profile searches.

## 6. Exact-rational companion

Run:
\`python3 research/check_logarithmic_endpoint_decay.py\`

The companion checks the critical power, logarithmic integrability threshold, and cutoff exponents symbolically with rational arithmetic. It does not verify the analytic profile hypotheses.
