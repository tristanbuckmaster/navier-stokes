# Enstrophy mass forced near maximal strain by the moment hierarchy

**Date:** 2026-12-05
**Status:** conditional quantitative profile obstruction; exact-rational companion checks
**Scope:** consequence of the averaged similarity-profile identity and a global strain upper bound. This is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Hypotheses and normalization

Assume a smooth, decaying, similarity-periodic profile for which the averaged identity and all integrations below are justified:
[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14 B,
\qquad
A=\overline{\|\nabla\Omega\|_2^2}>0,
\quad
B=\overline{\|\Omega\|_2^2}>0.
]
Let \(\lambda=\lambda_{\max}(S)\), assume \(\lambda\le M\) globally with \(M>1/4\), and put \(\delta=M-1/4\). Define the probability measure
[
d\mu=\frac{|\Omega|^2}{B}\,dx\,d\tau
]
with the similarity-period averaging included in the measure, and define
[
X=\frac{(\lambda-1/4)_+}{\delta}\in[0,1].
]
Set
[
r=\frac{\nu A}{B\delta}.
]

The previously derived moment hierarchy gives, for every real \(q\ge2\),
[
\mathbb E_\mu[X^q]\ge qr-(q-1)=1-q(1-r). \tag{1}
]
Since \(0\le X\le1\), necessarily \(r\le1\). In particular, if \(r>1\), the assumed profile and global bound \(M\) are incompatible.

## 2. Quantitative mass near the peak

Fix \(0<\eta\le1\) and let
[
P_\eta=\mu\{X>1-\eta\}.
]
On the complement, \(X^q\le(1-\eta)^q\); on the superlevel set, \(X^q\le1\). Therefore
[
\mathbb E_\mu[X^q]
\le P_\eta+(1-\eta)^q(1-P_\eta).
]
Combining with (1) and solving for \(P_\eta\) yields the sharper bound
[
\boxed{
P_\eta\ge
\max\left\{0,\ \frac{1-q(1-r)-(1-\eta)^q}{1-(1-\eta)^q}\right\}.
} \tag{2}
]
Taking the maximum over integer \(q\ge2\) gives a computable family of enstrophy-mass concentration bounds. Integer moments suffice for the exact-rational implementation; the analytic hierarchy permits real \(q\ge2\).

For example, when \(r=9/10\) and \(\eta=1/2\), the \(q=2\) bound is
[
P_{1/2}\ge\frac{1-2/10-1/4}{1-1/4}=\frac{11}{15}.
]
Thus at least 73.3% of the enstrophy-weighted space-time mass must lie where the positive strain excess is greater than half its global maximum excess. The \(q=3\) bound is \(23/35\), so the second moment is sharper in this example. These values are conditional on the profile hypotheses and the stated value of \(r\); they are not measurements of a Navier–Stokes solution.

At the endpoint \(r=1\), (1) forces \(\mathbb E[X^q]=1\), hence \(X=1\) \(\mu\)-almost everywhere. This is an extreme rigidity condition: enstrophy-weighted mass must be supported at the global strain maximum.

## 3. The second moment is optimal for this tail bound

Write \(a=1-\eta\in[0,1)\) and \(\varepsilon=1-r\ge0\). The bound from order \(q\) is
\[
P_\eta\ge \max\left\{0,1-\varepsilon\frac{q}{1-a^q}\right\}.
\]
For fixed \(a\in(0,1)\), the function \(q\mapsto q/(1-a^q)\) is increasing for \(q>0\): with \(c=-\log a>0\) and \(y=cq\), it is \(c^{-1}y/(1-e^{-y})\), whose derivative has the sign of \(1-(1+y)e^{-y}>0\). For \(a=0\), it is simply \(q\). Hence among all \(q\ge2\), the strongest lower bound in (2) is always attained at \(q=2\). Higher moments remain useful as profile diagnostics, but they do not improve this particular one-threshold mass estimate.

The endpoint \(\eta=1\) is nondegenerate: then \(a=0\), the denominator in (2) is one, and the set is \(\{X>0\}\). The excluded endpoint is \(\eta=0\), not \(\eta=1\).

## 4. Interpretation and limitations

- The estimate quantifies *where enstrophy mass must sit* if a candidate profile has a small gap \(\delta\) between its global strain bound and the similarity drift threshold.
- It does not show that such a profile exists, is dynamically accessible, or matches smooth finite-energy initial data.
- The measure is enstrophy-weighted and averaged over similarity time; it is not a pointwise-in-time volume fraction.
- A finite-grid maximum is not a valid global \(M\) without validated interpolation and tail bounds.
- The averaged identity, decay, pressure normalization, integrations by parts, and finiteness assumptions require independent proof.
- A zero lower bound is vacuous. A positive lower bound is a necessary concentration condition, not evidence of blow-up.

## 4. Reproducibility

Run:
```sh
python3 research/check_periodic_profile_strain_excess_superlevel_mass.py
```
The companion test uses exact rational arithmetic for the moment-to-superlevel implication. It does not validate the PDE profile hypotheses or perform interval certification.
