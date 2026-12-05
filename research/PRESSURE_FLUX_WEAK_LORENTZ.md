# Weak-Lorentz pressure flux for the DSS cutoff identity

**Date:** 2026-12-05
**Status:** conditional analytic estimate using Lorentz-space Calderón–Zygmund boundedness.
**Scope:** pressure cutoff term for smooth backward discretely self-similar profiles; not a profile-existence or blow-up theorem.

## 1. Question and profile pressure

The compact-cutoff energy identity in `CUTOFF_PROFILE_ENERGY_IDENTITY.md` contains the pressure flux
[
F_Q(R,s)=\int_{\mathbb R^3}Q(s,y)W(s,y)\cdot\nabla(\chi_R^2)(y)\,dy,
\qquad \chi_R(y)=\chi(|y|/R).
]
The earlier pointwise estimate uses an additional far-field hypothesis such as
(|Q(s,y)|\lesssim |y|^{-2}). This note replaces that pointwise pressure hypothesis by a global weak-Lorentz estimate, while retaining the pointwise velocity envelope needed on the cutoff annulus.

Take the divergence of the unforced profile equation and use
(\nabla\cdot W=0):
[
-\Delta Q=\partial_i\partial_j(W_iW_j).
\]
Fix the canonical Riesz pressure
[
Q=\mathcal R_i\mathcal R_j(W_iW_j),
\]
with the Riesz-transform convention giving multiplier
(-\xi_i\xi_j/|\xi|^2). A spatially constant gauge (c(s)) does not affect the flux:
[
\int c(s)W\cdot\nabla\chi_R^2
=-c(s)\int\chi_R^2\nabla\cdot W=0.
]
The profile class used by the Lean theorem also supplies a pressure-gradient bound
\[
|\nabla q(s,y)|\le C(1+|y|)^{-3},
\]
uniformly in similarity time (see `lean/README.md`, Theorem 1.1). This bound identifies the actual pressure with the canonical Riesz pressure up to a spatial constant; the harmonic ambiguity is not an extra assumption in this profile class.

For fixed \(s\) and each \(\theta\in\mathbb S^2\), radial integration gives a limit
\[
q_\infty(s,\theta)=\lim_{r\to\infty}q(s,r\theta),
\qquad
|q(s,r\theta)-q_\infty(s,\theta)|
\le C\int_r^\infty(1+\rho)^{-3}\,d\rho
\le \frac{C}{2(1+r)^2}.
\]
The limit is independent of direction: the shorter great-circle arc between
\(r\theta\) and \(r\phi\) has length at most \(\pi r\), so
\[
|q(s,r\theta)-q(s,r\phi)|
\le \pi r C(1+r)^{-3}\longrightarrow0.
\]
Write the common limit as \(q_\infty(s)\). Then
\(q(s,\cdot)-q_\infty(s)\in L^{3/2,\infty}(\mathbb R^3)\).
The canonical \(Q\) also belongs to this space by (2.1), and
\(h=q-q_\infty-Q\) is distributionally harmonic. By Weyl's lemma and the
mean-value property, the local weak-Lorentz \(L^1\) estimate (3.1) gives
\[
|h(x)|
=\left|\fint_{B_R(x)}h\right|
\le |B_R|^{-1}\int_{B_R(x)}|h|
\le C\|h\|_{L^{3/2,\infty}}R^{-2}
\longrightarrow0.
\]
Thus \(h=0\), and
\[
\boxed{q(s,y)=q_\infty(s)+\mathcal R_i\mathcal R_j(W_iW_j)(s,y).}
\]
The spatially constant, possibly time-dependent gauge cancels from the cutoff
flux as shown above. This proves that the profile pressure-gradient hypothesis
excludes every nonconstant harmonic addition. Outside this pressure-gradient
class, the canonical normalization must still be imposed or the harmonic part
estimated separately.

## 2. Weak-Lorentz pressure bound

Use the convention
[
\|f\|_{L^{p,\infty}}
=\sup_{\lambda>0}\lambda
  |\{|f|>\lambda\}|^{1/p}.
]
Assume uniformly over one similarity-time period that
[
M_W:=\sup_s\|W(s)\|_{L^{3,\infty}(\mathbb R^3)}<\infty.
]
The Lorentz product inequality gives
[
\|W_iW_j\|_{L^{3/2,\infty}}
\le C\|W_i\|_{L^{3,\infty}}\|W_j\|_{L^{3,\infty}}
\le C M_W^2.
]
Each Riesz transform is a Calderón–Zygmund operator bounded on
(L^{p,\infty}) for (1<p<\infty). Therefore
[
\boxed{\sup_s\|Q(s)\|_{L^{3/2,\infty}}
\le C_{CZ}M_W^2.}
\tag{2.1}
]
This is a global Lorentz-space bound. It does **not** assert the pointwise estimate
(|Q(y)|\lesssim |y|^{-2}).

## 3. Local (L^1) estimate on an annulus

For (1<p<\infty) and a measurable finite-measure set (E), layer cake gives
[
\begin{aligned}
\int_E|f|
&=\int_0^\infty |E\cap\{|f|>\lambda\}|\,d\lambda\\
&\le\int_0^\infty
\min\left(|E|,\left(\frac{\|f\|_{L^{p,\infty}}}{\lambda}\right)^p\right)d\lambda\\
&=\frac{p}{p-1}\|f\|_{L^{p,\infty}}|E|^{1-1/p}.
\end{aligned}
\tag{3.1}
]
For (A_R=\{R\le|y|\le2R\}), (|A_R|=O(R^3)). With (p=3/2), (3.1) and (2.1) imply
[
\int_{A_R}|Q(s,y)|\,dy
\le C M_W^2 R.
\tag{3.2}
]

Suppose the velocity has the uniform annular envelope
[
|W(s,y)|\le A(1+|y|)^{-1}.
]
Then on (A_R), (|W|\le A/R), and
(|\nabla\chi_R^2\|_\infty\le C_\chi/R). Hence
[
\begin{aligned}
|F_Q(R,s)|
&\le \frac{C_\chi A}{R^2}\int_{A_R}|Q(s,y)|\,dy\\
&\le \boxed{C A M_W^2 R^{-1}.}
\end{aligned}
\tag{3.3}
]
The bound is uniform in similarity time, so the same (O(R^{-1})) estimate holds after averaging over a finite similarity period.

The velocity envelope itself is sufficient to imply weak (L^3):
[
\sup_{\lambda>0}\lambda^3
|\{|W(s,\cdot)|>\lambda\}|
\le \frac{4\pi}{3}A^3,
\qquad
M_W\le\left(\frac{4\pi}{3}\right)^{1/3}A.
\]
Thus (3.3) can also be written ( |F_Q(R,s)|\le C A^3/R), with the constant including the Lorentz and cutoff constants.

## 4. General power-tail and dimension formula

The same argument works in dimension (d\ge2). Let (0<\alpha<d/2), assume uniformly in (s)
[
W\in L^{d/\alpha,\infty}(\mathbb R^d),
\qquad
|W(s,y)|\le A R^{-\alpha}
\quad (R\le|y|\le2R),
]
and take the canonical pressure (Q=\mathcal R_i\mathcal R_j(W_iW_j)).
Then
[
W_iW_j\in L^{p,\infty},
\qquad Q\in L^{p,\infty},
\qquad p=\frac{d}{2\alpha}>1.
]
Since (|A_R|=O(R^d)), the local (L^1) estimate yields
[
\int_{A_R}|Q|\lesssim R^{d(1-1/p)}
=R^{d-2\alpha}.
]
Multiplying by the annular bounds ( |W|\lesssim R^{-\alpha}) and
(|\nabla\chi_R^2|\lesssim R^{-1}) gives
[
\boxed{
|F_Q(R,s)|\lesssim
A M_W^2 R^{d-1-3\alpha}.
}
\tag{4.1}
]
The pressure flux is forced to vanish by this estimate when
[
\boxed{\alpha>\frac{d-1}{3}.}
\tag{4.2}
]
At equality the estimate is only (O(1)); below it the bound need not vanish. The restriction (\alpha<d/2) is essential for the stated Calderón–Zygmund step because (p>1) is required.

For (d=3), the threshold is (\alpha>2/3). At the candidate (\alpha=1) tail, (4.1) gives (O(R^{-1})), without a pointwise pressure-decay assumption.

## 5. Consequence for the DSS cutoff audit

For a three-dimensional (r^{-1}) velocity envelope and canonical Riesz pressure, the pressure flux in the compact-cutoff energy identity vanishes like (R^{-1}). Thus the pointwise (Q=O(r^{-2})) hypothesis used in the earlier pressure-flux estimate can be replaced by:

1. a uniform global (L^{3,\infty}) bound for (W);
2. the pointwise (O(r^{-1})) envelope for (W) on the annulus;
3. the profile pressure-gradient bound in `lean/README.md`, which identifies the pressure with the canonical Riesz pressure up to a spatial constant.

This removes one independent pointwise pressure-tail obligation from the (alpha=1) cutoff audit. For comparison, the pointwise velocity envelope alone gives the nonlinear transport-flux bound (O(R^{d-1-3\alpha})), the same power as (4.1). Thus in three dimensions both pressure and nonlinear transport fluxes vanish at the candidate (alpha=1) tail. This does **not** remove the leading similarity-drift/amplitude terms, whose individual sizes are (O(R)) and whose combined cancellation requires the renormalized radial-mass analysis in `TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md`. Nor does it establish the velocity profile, control every other cutoff term, or prove blow-up.

Within the matched power-tail window (1/2<\alpha\le1), the pressure estimate vanishes for (\alpha>2/3), is only bounded at (\alpha=2/3), and may grow for (1/2<\alpha<2/3). This agrees with the annular power count but obtains the pressure exponent from Lorentz-space boundedness rather than an assumed pointwise pressure estimate.

## 6. Verification and limitations

Run:
```sh
python3 research/test_pressure_flux_scaling.py
```

The regression checks exact rational exponents in dimensions 2–5, the three-dimensional (\alpha=1) case, the threshold (\alpha=2/3), threshold characterization in dimensions 2–8, and rejection of the (p\le1) range. It does not numerically verify the Calderón–Zygmund theorem, certify a candidate profile's global weak-Lorentz norm, or validate the profile certificate. The pressure-gauge identification in Section 1 is conditional on the profile pressure-gradient bound recorded in `lean/README.md`.

**Conclusion:** under the stated canonical-pressure and velocity hypotheses, the DSS pressure cutoff flux is (O(R^{-1})) at the candidate (r^{-1}) tail. This is a useful proof-audit improvement, not a profile-existence result or an unforced blow-up theorem.

## References

- E. M. Stein, *Singular Integrals and Differentiability Properties of Functions*, Princeton University Press, 1970.
- C. Bennett and R. Sharpley, *Interpolation of Operators*, Academic Press, 1988.
