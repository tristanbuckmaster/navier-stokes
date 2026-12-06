# C19 half-period Floquet lattice: parity-resolved nonresonant gap

**Date:** 2026-12-06
**Status:** exact Fourier arithmetic conditional on the C19 and half-period relative-return symmetries. This is a proof-audit refinement, not a profile-existence result or a Navier–Stokes blow-up proof.

## Setup

Let (S>0) be the full similarity-time period, (L=S/2), and
[
\alpha=\frac{\pi}{19},\qquad
\Omega=\frac{\alpha}{L}=\frac{2\pi}{19S}.
]
Assume the relative half-period return
[
W(s+L)=U_\alpha W(s)
]
and C19 invariance, so the allowed angular weights are (n=19j), (j\in\mathbb Z). Here (U_\phi) denotes the natural vector-field rotation about the (y_3)-axis.

Define the co-moving field
[
Z(s)=U_{-\Omega s}W(s).
]
Then (Z(s+L)=Z(s)). Expand in co-moving half-period modes:
[
Z(s)=\sum_{q,j}z_{q,j}
  \exp\left(\frac{4\pi i q s}{S}\right)\Phi_{19j}.
]
Since (U_{\Omega s}\Phi_{19j}
=\exp(2\pi i j s/S)\Phi_{19j}), the fixed-frame expansion is
[
W(s)=\sum_{q,j}z_{q,j}
  \exp\left(\frac{2\pi i(2q+j)s}{S}\right)\Phi_{19j}.
]
Write (m=2q+j) for the fixed-frame full-period temporal index. The half-period return is exactly the parity condition (m\equiv j\pmod 2); it is automatic after the conversion (m=2q+j). It does **not** impose (q\equiv j\pmod 2).

## Shifted frequency and exact gap

The co-moving derivative/rotation operator (D=\partial_s+\Omega A), with (A) the angular generator, has diagonal frequency
[
\omega_{q,j}=\frac{4\pi q}{S}+\frac{2\pi j}{S}
=\frac{2\pi}{S}(2q+j)
=\frac{2\pi}{S}m.
]
Resonance occurs exactly when (m=0), equivalently (q=-j/2); this is possible exactly for even (j).

- For odd (j), (m) is odd. There is no resonance and (|\omega|\ge 2\pi/S), sharply.
- For even (j), (m) is even. After removing the resonant mode (q=-j/2), every remaining (m) is a nonzero even integer, so (|\omega|\ge 4\pi/S), sharply.

Thus the global nonresonant gap remains (2\pi/S), while the even-(j) nonresonant sector has twice that gap. Without C19 restriction, the frequencies are
[
\frac{2\pi}{S}\left(2q+\frac{n}{19}\right)
=\frac{2\pi}{19S}(38q+n),
\qquad n\in\mathbb Z.
]
Because \(\gcd(38,1)=1\), the unrestricted angular lattice has sharp nonzero gap (2\pi/(19S)). Restricting to (n=19j) gives the sharp gap (2\pi/S), an exact factor of 19 improvement.

## Sectorwise inverse bounds

On the period cell with normalized (L^2) Fourier norm, let (P_{\rm odd}) project to odd (j), (P_{\rm even}) project to even (j), and (P_{\rm res}) project to (m=0). The diagonal multiplier gives
[
\|D^{-1}P_{\rm odd}\|_{L^2\to L^2}
\le \frac{S}{2\pi},
\qquad
\|D^{-1}P_{\rm even}(I-P_{\rm res})\|_{L^2\to L^2}
\le \frac{S}{4\pi}.
]
Both constants are sharp: the first is attained at (|m|=1) in an odd-(j) mode, and the second at (|m|=2) in an even-(j) nonresonant mode.

The resonant projection cannot be included in either inverse estimate. The resonant subspace of (D) is infinite-dimensional:
[
\ker(D)=\overline{\operatorname{span}}
\left\{
e^{-2\pi i j s/S}\Phi_{19j}:j\in2\mathbb Z
\right\}.
]
It is the fixed-frame stationary sector (m=0), with angular weights (n\in38\mathbb Z). It must be treated by the remaining spatial/angular profile operator; it is not removed by the nonresonant gap.

## Reflection pairing

Let (J) be the \(\pi\)-rotation about (e_1), with
[
J U_\phi J^{-1}=U_{-\phi}.
]
If (JW=W), then the co-moving reflection (R_s=U_{-2\Omega s}J) fixes (Z) and pairs Fourier modes by
[
(q,j)\longleftrightarrow(q+j,-j).
]
The fixed-frame index is unchanged:
[
2(q+j)+(-j)=2q+j.
]
This is the correct co-moving pairing; pairing ((q,j)) with ((q,-j)) at fixed (q) generally changes the frequency.

## What this estimate does and does not prove

The gap and reflection pairing are exact for the diagonal derivative/rotation operator. The profile-dependent terms in the full linearized Navier–Stokes operator can couple (q) and (j). Therefore these constants justify a diagonal preconditioner and modewise denominator bounds; they do not prove a full operator inverse, monodromy spectral gap, profile existence, or nonlinear stability.

The calculation is conditional on the stated C19 and half-period symmetries. It does not verify that the numerical certificate produces a profile with those symmetries.
