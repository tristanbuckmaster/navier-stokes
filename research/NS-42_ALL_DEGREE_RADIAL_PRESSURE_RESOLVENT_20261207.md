# NS-42 — All-degree radial pressure resolvent away from the resonance ladder

Date: 2026-12-07
Base: canonical `main` at `f67ebf7f5d69cce549508556109935081f19cead`
Evidence: R1 exact scalar/spectral estimate; no profile or blow-up construction.

## Theorem

Let (D\ge0), (0<\varepsilon\le1), and (0\le\delta\le D) satisfy
\[
\operatorname{dist}(\delta,\{0,1,2,\ldots\})\ge\varepsilon.
\]
For each spherical harmonic degree \(\ell\ge0\), consider the homogeneous pressure Poisson mode
\[
-\Delta q_\ell=h_\ell r^{-4-\delta}Y_\ell(\omega),
\qquad q_\ell=A_\ell r^{-2-\delta}Y_\ell(\omega).
\]
Then
\[
A_\ell=-\frac{h_\ell}{\lambda_\ell(\delta)},\qquad
\lambda_\ell(\delta)=(2+\delta)(1+\delta)-\ell(\ell+1)
=(\delta+1-\ell)(\delta+\ell+2).
\]
In particular, the complete nonnegative resonance ladder is
\[
\delta=\ell-1,\qquad \ell=1,2,\ldots.
\]
For every Sobolev index \(s\in\mathbb R\), the angular multiplier maps
\[
H^s(S^2)\longrightarrow H^{s+2}(S^2)
\]
with norm at most
\[
C(D,\varepsilon)=
\max\left\{4,\max_{0\le\ell\le L}
\frac{1+\ell(\ell+1)}{\varepsilon(\ell+2)}
\right\},
\quad
L=\left\lceil\sqrt{2(D+1)(D+2)}\right\rceil+1.
\]
The same bound applies to the coefficient sequence \(A_\ell\) relative to \(h_\ell\), using the standard spectral Sobolev weights \((1+\ell(\ell+1))^{s/2}\).

## Proof

The spherical Laplacian identity
\[
\Delta(r^\alpha Y_\ell)=
[\alpha(\alpha+1)-\ell(\ell+1)]r^{\alpha-2}Y_\ell
\]
with \(\alpha=-2-\delta\) gives the stated coefficient and factorization. The factorization shows that resonance occurs precisely at \(\delta=\ell-1\); for \(\ell=0\) the root is negative and hence outside the allowed range.

For the low modes \(0\le\ell\le L\), the distance assumption gives
\[
|\lambda_\ell(\delta)|
=|\delta-(\ell-1)|(\delta+\ell+2)
\ge\varepsilon(\ell+2).
\]
This gives the finite-mode part of the displayed constant.

For \(\ell>L\), set \(A=(\delta+1)(\delta+2)\le(D+1)(D+2)\). By the choice of \(L\), \(\ell(\ell+1)\ge2A\), and therefore
\[
|\lambda_\ell(\delta)|
=\ell(\ell+1)-A
\ge\tfrac12\ell(\ell+1).
\]
Consequently
\[
\frac{1+\ell(\ell+1)}{|\lambda_\ell(\delta)|}
\le2\left(1+\frac1{\ell(\ell+1)}\right)\le4
\]
for \(\ell\ge1\). Taking the supremum of the diagonal spectral multipliers proves the \(H^s\to H^{s+2}\) estimate.

## Resonant replacement

At \(\delta=\ell-1\), the pure-power ansatz fails. Differentiating the Laplacian identity in \(\alpha\) at \(\alpha=-(\ell+1)\) gives
\[
-\Delta\left(r^{-(\ell+1)}\log r\,Y_\ell\right)
=(2\ell+1)r^{-(\ell+3)}Y_\ell.
\]
Thus the resonant particular solution is
\[
q_{\rm res}=\frac{h_\ell}{2\ell+1}
r^{-(\ell+1)}\log r\,Y_\ell,
\]
up to addition of a homogeneous harmonic term. A nonzero resonant source cannot be hidden by changing that harmonic term.

## Relevance to the DSS pressure tail

This closes a uniform angular summation gap for the scalar homogeneous pressure inversion when the radial remainder exponent stays in a compact set separated from every resonance. It also identifies exactly where a tail certificate must provide extra cancellation: near \(\delta=\ell-1\), the corresponding source coefficient must vanish at least at the scale of the spectral denominator, or the logarithmic resonant term must be admitted and controlled.

This result complements, but does not duplicate, the periodic log-radius resolvent: it treats a fixed homogeneous radial exponent and gains two angular derivatives away from the full resonance ladder. The two estimates address different variables and hypotheses.

## Limitations and next obligations

- The source coefficients \(h_\ell\) must come from the actual nonlinear pressure source \(\partial_i\partial_j(W_iW_j)\), retaining all angular couplings.
- The estimate is not uniform as \(\delta\) approaches a resonance; this loss is real, not a proof artifact.
- At resonance the logarithmic particular solution changes the asymptotic class and must be included in the tail ansatz.
- Global harmonic pressure components, core matching, and pressure normalization are not controlled by this modewise inversion.
- No candidate profile, finite-energy smooth initial datum, or blow-up solution is constructed.

## Reproducible regression

Run:

`python3 research/check_ns42_all_degree_radial_pressure_resolvent.py`

The checker uses exact rational arithmetic for the factorization, resonance ladder, low/high mode split, and logarithmic resonant coefficient. It checks the stated bound at representative rational parameter values; the proof above supplies the uniform argument.
