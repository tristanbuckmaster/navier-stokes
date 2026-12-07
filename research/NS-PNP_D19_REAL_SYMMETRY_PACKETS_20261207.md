# Real D19 packets: the half-turn, reality, and phase-sensitive cancellation

**Task:** NS-PNP-D19-SYMMETRY-PACKETS-20261207  
**Date:** 2026-12-07 UTC  
**Base:** `33eaea687eddeae99d4c7a4acc0fb9e6c21a0a91`  
**Evidence:** R1 finite exterior-field identities; R2 independent exact
Cartesian and signed-Fourier checks. No actual DSS profile or blow-up claim.

## Result

Closing the Floquet model under the real D19 symmetry changes its pressure
coefficient. The spatial half-turn sends `(m,n)` to `(-m,n)`; reality sends it
to `(-m,-n)`. Confusing these maps can omit a necessary zero-frequency pair
or give its amplitude the wrong complex phase.

For the mode pairs of the merged Floquet coupling note [1], set

\[
C_{PP}(\kappa)=\frac{6403+1561\kappa^2}{210}
 -\frac{267}{35}i\kappa,\quad
C_{TT}=-60040,\quad
C_{PT}(\kappa)=5740\kappa-20828i.
\]

Let `A` and `B` be the two packet seed amplitudes specified below, and
`Z=A*conjugate(B)`. The complete `(a_sum,L,M,N)=(19,39,38,0)` coefficient
of these finite real packets is

\[
S_{PP}=-2i\operatorname{Im}(C_{PP}Z),\qquad
S_{TT}=-2i\operatorname{Im}(C_{TT}Z),\qquad
S_{PT}= 2i\operatorname{Im}(C_{PT}Z).
\tag{1}
\]

Consequently, real unit seed amplitudes give

| Packet sector | Full `+38,0` coefficient | Interpretation |
|---|---:|---|
| P-P | `i*(534/35)*kappa` | Nonzero for every positive Floquet frequency; comes entirely from the radial Fourier derivative. |
| T-T | `0` | Two nonzero pair contributions cancel exactly. |
| P-T | `-41656*i` | Nonzero; its real frequency-dependent parts cancel. |

A nonzero coupling therefore does not guarantee a nonzero full packet sum.
For example, at `kappa=1`, taking

\[
A=\frac{3982}{105}+\frac{267}{35}i
=\overline{C_{PP}(1)},\qquad B=1
\tag{2}
\]

gives `S_PP=0` with every one of the eight mode amplitudes nonzero.
Conversely, the real unit P-P packets prove that completing the correct
symmetry orbit does not eliminate the first resonance identically.

## Model and hypotheses

Use the exact harmonic normalization, Poisson sign convention, and P/T
fields of [1]. Explicitly,

\[
\eta=\log r-s/2,\quad \kappa=4\pi/S>0,\quad
\lambda=1+2a-i\kappa n,
\]

\[
U_P=r^{-\lambda}e^{-i\kappa ns/2}
\left(Y_{\ell m}e_r+
\frac{2-\lambda}{\ell(\ell+1)}\nabla_S Y_{\ell m}\right),\qquad
U_T=r^{-\lambda}e^{-i\kappa ns/2}
e_r\times\nabla_S Y_{\ell m}.
\tag{3}
\]

Here `a` is a nonnegative integer, `ell>=1`, `|m|<=ell`, and `n` is an
integer. The fields are smooth on `R_s x (R^3\{0})` and divergence-free.
They are generally singular at the origin, and no finite-energy initial
datum or Navier–Stokes evolution equation is asserted.

The normalized scalar harmonic has a real polar factor and satisfies
`Y_(ell,-m)=conjugate(Y_(ell,m))`. We use finite sums of the fields (3), with
constant complex amplitudes. The C19 and half-period screw conditions are
`19 divides m` and `n congruent to m/19 modulo 2`. All equality statements
below concern these explicitly defined fields, for all `r>0` and real `s`.

## Two different involutions

Let `H=diag(1,-1,-1)=R_x(pi)` and define its push-forward by
`(H_*U)(x)=H U(H^(-1)x)`. On spherical coordinates H sends
`(theta,phi)` to `(pi-theta,-phi)`. The Legendre derivative has parity

\[
p_{\ell,|m|}(-c)=(-1)^{\ell+|m|}p_{\ell,|m|}(c),
\]

so, writing `h_(ell,m)=(-1)^(ell+m)`,

\[
Y_{\ell m}(H^{-1}x)=h_{\ell,m}Y_{\ell,-m}(x).
\]

The radial coordinate and `eta` are unchanged. Surface gradients commute
with orthogonal push-forward, and H is orientation-preserving, so the cross
product in T transforms in the same way as P. Thus, for either family,

\[
H_*U_{a,\ell,m,n}=h_{\ell,m}U_{a,\ell,-m,n}.
\tag{4}
\]

In particular **n is unchanged**. This is a spatial transformation, with
no conjugation of the Fourier factor or amplitude.

Complex conjugation instead conjugates both the angular harmonic and
`lambda`, and reverses the time Fourier factor. Hence

\[
\overline{U_{a,\ell,m,n}}=U_{a,\ell,-m,-n}.
\tag{5}
\]

For a finite inventory explicitly closed under both index maps, amplitudes
`z_(a,ell,m,n)` therefore give a real H-invariant field if they obey

\[
z_{a,\ell,-m,n}=h_{\ell,m}z_{a,\ell,m,n},\qquad
z_{a,\ell,-m,-n}=\overline{z_{a,\ell,m,n}}.
\tag{6}
\]

Together with the C19/screw rules, (6) suffices for all the declared finite
field symmetries. At fixed points of either map the same equations apply:
an axisymmetric odd-degree H-fixed coefficient must vanish, and an `(m,n)=(0,0)`
reality-fixed coefficient must be real. No special-case permission is needed.

## Eight-mode packets and proof of (1)

Each seed at `(m,n)=(19,1)` closes into four entries:

| `(m,n)` | Amplitude |
|---|---|
| `(19,1)` | `A` |
| `(-19,1)` | `h*A` |
| `(-19,-1)` | `conjugate(A)` |
| `(19,-1)` | `h*conjugate(A)` |

Choose the first packet at `(a,ell)=(9,19)` and the second at `(10,20)` for
P-P/T-T or `(10,21)` for P-T. Both P and T at degree 19 have `h_a=1`;
degree 20 has `h_b=-1`, and degree 21 has `h_b=1`.

Only two unordered pairs contribute to the `+38,0` target: the positive-m
`(+1,-1)` and `(-1,+1)` frequency pairs. The first has amplitude
`h_b*A*conjugate(B)=h_b*Z`, the second `h_a*conjugate(A)*B=h_a*conjugate(Z)`.
Same-radial-order pairs have order 18 or 20, so they do not enter this
order-19 coefficient. Opposite-m pairs have output m=0, so they do not enter
this target either. This enumerates the complete finite target pair set.

The first pair has coefficient `C(kappa)` from [1]; interchanging the two
frequency signs while preserving `m=19` replaces `kappa` by `-kappa` in the
complex radial exponents. The identities in [1] give

\[
C_{PP}(-\kappa)=\overline{C_{PP}(\kappa)},\quad
C_{TT}(-\kappa)=\overline{C_{TT}(\kappa)},\quad
C_{PT}(-\kappa)=-\overline{C_{PT}(\kappa)}.
\]

Adding the two terms gives
`h_b*C(kappa)*Z + h_a*C(-kappa)*conjugate(Z)`, which is exactly (1).
The table and cancellation (2) follow by substitution. This completes the
finite model proof, with no assumption about actual profile amplitudes.

Every resulting `+38,0` coefficient is purely imaginary, as it must be:
the target harmonic has `h_(39,38)=-1`. Half-turn invariance requires
`S_(-38)=-S_(+38)`, while reality at N=0 requires
`S_(-38)=conjugate(S_(+38))`. If `S_(+38)=i*gamma`, the two real target
partners therefore combine into

\[
-2\gamma\,r^{-42}\cos\theta\sin^{38}\theta\sin(38\phi).
\tag{7}
\]

For real unit P-P seeds its coefficient is `-1068*kappa/35`, and for real
unit P-T seeds it is `83312`. The common azimuthal `2*pi` is canceled by
the target-harmonic norm, exactly as in [1]. Every unordered cross coupling
already contains both ordered gradient contractions; no additional factor
of two belongs in (1).

## Checker and independent validation

`research/d19_symmetry_packets.py` adds two stages. First, it checks the
finite inventory against the two distinct equations (6), reporting each
expected partner and exact amplitude. It requires explicit partners even
for zero-amplitude entries. This is a deliberate finite inventory contract;
missing zero entries can be supplied without changing the model field.

After symmetry acceptance, it invokes the merged Floquet coupling replay
and finite pair-coverage check. It also requires the independently derived
target coefficient to lie on the correct imaginary H-fixed line. The
negative target coefficient in its output is clearly labeled as inferred
from reality. An independent test computes it directly as well.

The supported basis, exact rational `kappa`, mode and pair bounds are those
of [1]. Actual profile basis/period matching, coefficients, inventory
completeness and tail estimates remain unverified. The S2 arithmetic
sub-result is retained without editing its scope flags; S3 supplies a
separate, explicitly finite symmetry receipt.

The independent reference in `research/test_d19_symmetry_packets.py`
differentiates the Cartesian solid harmonics from [1]. It checks the
matrix transformation `H G(Hx) H^T` for both P/T families in degrees
19, 20 and 21 with **the same n** on both sides. It then constructs the
entire **ordered** signed-Fourier source sum and projects both target
channels using exact binomial sphere moments. This checks signs, phases,
normalization and the orientation factor independently of the production
unordered-pair enumeration.

Reproduction:

```sh
python3 -B research/test_d19_symmetry_packets.py -v
python3 -B -O research/test_d19_symmetry_packets.py
python3 -B -OO research/test_d19_symmetry_packets.py
python3 -B research/d19_symmetry_packets.py --demo
python3 -B research/d19_symmetry_packets.py \
  inventory.json certificate.json binding.json --kappa 1/3
```

The 11 focused tests passed in normal mode (0.767 seconds), `-O`
(0.660 seconds), and `-OO` (0.661 seconds). They cover both
signed target channels at `kappa=1/3,1,2`, complex seed phases, exact
cancellation with nonzero amplitudes, missing and incorrectly conjugated
same-n partners, axisymmetric self-partners, omitted target pairs, bounded
typed inputs, and unchanged false profile/blow-up claims. No floating point
calculation, remote worker dispatch or native kernel switch is used.

## Scope and next obligation

The neighboring note
`NS-PNP-S2_COMPLETE_TYPED_D19_MODEL_CANCELLATION_20261207.md` [2] treats
a different model: a spatially independent phase with real radial powers,
six complex fields, and eight P/T pair entries. It expressly leaves real
D19 symmetrization open. The present note retains logarithmic-radius
derivatives and completes the real spatial/temporal symmetry packets;
neither result assumes or proves P=NP.

The useful cross-track method remains search followed by separate finite
verification. No independently validated theorem from a separate parallel
P=NP project was located or used. These real exterior packets still have
no verified relation to an actual exact DSS profile. Obtain the candidate
coefficients, prove their basis/period correspondence, include all remaining
pairs and tails, and close the existence/stability/localization argument
before drawing any continuum blow-up conclusion.

## Pinned dependencies

All repository paths refer to the base commit stated above.

1. `research/NS-PNP-S2_D19_FLOQUET_COUPLING_REPLAY_20261207.md`,
   `research/d19_floquet_coupling.py`, and its independent Cartesian
   reference in `research/test_d19_floquet_coupling.py`; merged in PR #1524,
   merge commit `eaf03ac4d02ba81734985993538c0c1f0ed2f320`.
2. `research/NS-PNP-S2_COMPLETE_TYPED_D19_MODEL_CANCELLATION_20261207.md`:
   adjacent independent-phase finite cancellation result, cited for scope
   comparison only and not imported.
3. `research/check_d19_finite_inventory.py`: complete typed pair binding.
4. `research/DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md`:
   the group and similarity-coordinate conventions.
