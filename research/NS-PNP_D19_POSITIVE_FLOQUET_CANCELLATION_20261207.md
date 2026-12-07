# Positive parameters can cancel the real D19 Floquet resonance

**Task:** NS-PNP-D19-POSITIVE-FLOQUET-CANCELLATION-20261207.  
**Date:** 2026-12-07 UTC.  
**Base:** `05a46ad3aa8c991742006fda0529161370c42d1b`.  
**Evidence:** R1 exact finite-field identities; R2 independent Cartesian and
spherical arithmetic replay. No actual profile or PDE construction.

## 1. Result and its limit

The full six-packet model has **24 nonzero signed Fourier modes** and
**16 unordered pairs** in the pressure-source target
`(radial order, degree, azimuthal index, log-frequency)=(19,39,38,0)`.
For every real `kappa>0`, two explicit choices of six positive parameters
make this entire finite target projection zero while preserving reality,
D19 half-turn/rotation covariance and the screw index rule. The true
logarithmic-radius derivatives are retained.

The first family uses six positive **real seed coefficients**. Write their
names as `A_P,A_T,B_P20,B_T20,B_P21,B_T21`. The choice is

\[
A_P=A_T=B_{P20}=B_{T20}=1,\qquad
B_{P21}=\frac{29337}{25631},\qquad
B_{T21}=1+\frac{267}{728980}\kappa.
\tag{1}
\]

The second family preserves the predecessor's seed phases: degree-19
and degree-21 seeds are real, and degree-20 seeds are purely imaginary
with positive imaginary parts. Its six positive magnitudes are

\[
x_P=x_T=y_{T20}=y_{T21}=1,\qquad
y_{P20}=\frac{12608400}{6403+1561\kappa^2},\qquad
y_{P21}=\frac{29337}{25631}.
\tag{2}
\]

All denominators are positive. Every signed mode amplitude is nonzero;
some symmetry partners have negative or imaginary amplitudes, as required
by the orbit rules. Positivity refers to the parameters just displayed,
not to all signed entries of the Fourier inventory.

This rules out inferring noncancellation of this finite resonance from
individual nonzero couplings, these symmetries, and positive parameters
alone. It does not decide whether a solution of the profile equations
can have these coefficients. In each family, changing `kappa` changes a
seed magnitude: these are families of finite models, not one fixed
inventory satisfying every period.

Only the **n=0 resonant projection** cancels. The n=±2 degree-39
projections survive in both examples at `kappa=1`, as independently checked
below. The whole angular channel does not vanish for every phase.

## 2. Explicit vector modes and symmetry orbits

Use exactly the normalization and radial-Fourier convention of [1]:

\[
\eta=\log r-s/2,\quad \kappa=4\pi/S,\quad
\lambda=1+2a-i\kappa n,
\]
\[
U_{P,a,\ell,m,n}
=r^{-\lambda}e^{-i\kappa ns/2}
\left(Y_{\ell m}\,e_r+
\frac{2-\lambda}{\ell(\ell+1)}\nabla_{S^2}Y_{\ell m}\right),
\]
\[
U_{T,a,\ell,m,n}
=r^{-\lambda}e^{-i\kappa ns/2}
e_r\times\nabla_{S^2}Y_{\ell m}.
\tag{3}
\]

The nonzero harmonics needed here are

\[
Y_{19,19}=\sin^{19}\theta\,e^{19i\phi},\quad
Y_{20,19}=\cos\theta\sin^{19}\theta\,e^{19i\phi},
\]
\[
Y_{21,19}=(1-41\cos^2\theta)\sin^{19}\theta\,e^{19i\phi},
\qquad Y_{\ell,-19}=\overline{Y_{\ell,19}}.
\tag{4}
\]

P and T occur at `(a,ell)=(9,19),(10,20),(10,21)`.
For each triple, a seed `A` at `(m,n)=(19,1)` determines the four entries

| `(m,n)` | Amplitude |
|---|---|
| `(19,1)` | `A` |
| `(-19,1)` | `h A` |
| `(-19,-1)` | `conjugate(A)` |
| `(19,-1)` | `h conjugate(A)` |

Here `h=(-1)^(ell+19)`: it is +1 for degrees 19 and 21, and -1 for
degree 20. As proved in [2], the spatial half-turn
`H=diag(1,-1,-1)` preserves `n` and changes `m` to `-m`; reality changes
both indices. H is a proper rotation, so P and T have the same h.
All modes have `m` divisible by 19 and `n=m/19 mod 2`.

In family (1), degree-20 positive-m coefficients have opposite signs at
n=1 and n=-1. In family (2) the degree-20 seed is `i*y`, so its positive-m
coefficient is `i*y` at both frequencies. Both patterns satisfy the same
half-turn and reality equations. A prescribed phase convention must not
be confused with the symmetry equations themselves.

These are fields on `r>0`. Their real radial homogeneities are r^-19
and r^-21, and they are singular at the origin. They provide neither
smooth finite-energy initial data nor a viscous profile solution.

## 3. Complete typed coupling table

Use `-Delta p=tr((grad U)^2)`. For a pair with first mode at `(9,19,19,1)`
and second mode at `(10,ell,19,-1)`, let C be its normalized coefficient
of

\[
r^{-42}Y_{39,38},\qquad
Y_{39,38}=\cos\theta\sin^{38}\theta\,e^{38i\phi}.
\]

Each C already contains both ordered cross terms, namely
`2 tr(G_a G_b)`. The angular normalization is
`integral(source*conjugate(Y))/integral(|Y|^2)` with ordinary surface
measure on the unit sphere. The common azimuthal factor 2pi cancels.

| First mode | Second mode | `C(kappa)` |
|---|---|---|
| P19 | P20 | `(6403+1561 kappa^2)/210 - (267/35) i kappa` |
| P19 | T20 | `0` |
| P19 | P21 | `0` |
| P19 | T21 | `5740 kappa - 20828 i` |
| T19 | P20 | `0` |
| T19 | T20 | `-60040` |
| T19 | P21 | `(1218356/231) kappa + (4203484/231) i` |
| T19 | T21 | `0` |

The T19/P21 formula completes the Floquet table needed for the full
six-packet model. All eight entries are reconstructed in two coordinate
systems, rather than supplied to the verifier as trusted coefficients.

The four zeros also have a parity explanation. Under spatial inversion,
the Cartesian gradient of a P field has parity `(-1)^ell`; the gradient
of a T field has parity `(-1)^(ell+1)`. PP and TT source products therefore
have parity `(-1)^(ell_a+ell_b)`; PT and TP have the opposite parity.
The degree-39 target is odd. Thus PP/TT at degrees 19,21 and PT/TP at
degrees 19,20 have zero projection. Complex radial exponents do not
change inversion parity because r is unchanged.

For completeness of the polynomial identities, a P gradient has degree
at most two in `kappa` and a T gradient at most one. Integration and
division by the fixed angular norm do not increase degree. Consequently
PP coefficients have degree at most four, TT at most two, and mixed
coefficients at most three. The test reconstructs each coefficient
independently at the five exact values `kappa=0,1,2,3,4`. Equality to the
displayed polynomial at those five distinct values proves the polynomial
identity, given these degree bounds. This is exact rational arithmetic,
not a floating-point fit. Zero is used only for this algebraic limit;
the exported Floquet models require `kappa>0`.

Only radial orders 9 and 10 sum to 19. For m=38, both modes must have
m=19. For n=0 they have opposite n. Thus there are
`2 first types * 4 second types * 2 frequency assignments = 16`
unordered target pairs. Eight have nonzero coupling, and eight have zero
coupling. Every row is retained in the finite-inventory certificate.

## 4. Packet sum and the two cancellation families

Write `Z_ab=A_a conjugate(B_b)`. Reversing both input frequencies replaces
`kappa` by `-kappa`. For the PP/TT degree-20 channels,
`C(-kappa)=conjugate(C(kappa))` and `h_b=-1`, so each packet contributes
`-2i Im(C Z_ab)`. For the PT/TP degree-21 channels,
`C(-kappa)=-conjugate(C(kappa))` and `h_b=+1`, so the contribution is
`+2i Im(C Z_ab)`. The full positive-m coefficient is therefore

\[
\begin{aligned}
S_+={}&-2i\operatorname{Im}
 \left(C_{PP}A_P\overline{B_{P20}}+
       C_{TT}A_T\overline{B_{T20}}\right)\\
 &+2i\operatorname{Im}
 \left(C_{PT}A_P\overline{B_{T21}}+
       C_{TP}A_T\overline{B_{P21}}\right).
\end{aligned}
\tag{5}
\]

The negative-m n=0 coefficient is its conjugate. The target's half-turn
sign is -1, consistent with (5) being purely imaginary.

### 4.1 Positive real seeds

When all six seeds are real, (5) becomes

\[
S_+=i\left[
\frac{534}{35}\kappa A_P B_{P20}
-41656 A_P B_{T21}
+\frac{8406968}{231}A_T B_{P21}\right].
\tag{6}
\]

The TT packet cancels although each of its two primitive couplings is
nonzero. Substituting (1), the constant terms cancel because

\[
\frac{8406968}{231}\frac{29337}{25631}=41656,
\]

and the linear terms cancel because

\[
41656\frac{267}{728980}=\frac{534}{35}.
\]

This proves `S_+=0` for every `kappa>0`. Positivity in (1) is immediate.
Changing `B_T21` by a real `delta` changes the source by
`-41656 i delta`; for small changes the parameters remain positive.
Thus the checker also has a nearby nonzero control.

### 4.2 Imaginary degree-20 seeds with positive magnitudes

Set `A_P=x_P`, `A_T=x_T`, `B_P20=i*y_P20`, `B_T20=i*y_T20`,
`B_P21=y_P21`, `B_T21=y_T21`. Equation (5) gives

\[
S_+=2i\left[
\frac{6403+1561\kappa^2}{210}x_Py_{P20}
-60040x_Ty_{T20}
-20828x_Py_{T21}
+\frac{4203484}{231}x_Ty_{P21}\right].
\tag{7}
\]

With (2), the first two terms are respectively +60040 and -60040;
the last two are -20828 and +20828. Every parameter is positive for
every real `kappa>0`. Changing `y_T20` by `delta` changes the source by
`-120080 i delta`.

At `kappa=0`, (2) reduces to the positive parameter choice in [3], since
`12608400/6403=663600/337`. For positive `kappa`, its corrected denominator
retains the true Floquet derivative contribution. The predecessor held
an independent phase fixed in spatial differentiation; its formulas
remain valid for that explicitly different model. Its all-phase
cancellation does not carry over: here only n=0 is cancelled.

## 5. Independent replay and scope receipt

`research/d19_positive_floquet_cancellation.py` creates the two synthetic
inventories and their complete 16-pair certificates. It invokes [2]'s
finite symmetry checker and [1]'s source-derived coupling replay; the
finite inventory, amplitude binding and aggregate checks in [4] remain
in force. The exported summary compares that result with (5).

The tests independently use Cartesian solid harmonics
`H19=(x+iy)^19`, `H20=z H19`, and
`H21=(x^2+y^2-40z^2) H19`. They differentiate the complex radial factors,
assemble all **ordered** signed Fourier pairs before projection, and
integrate polynomials on the sphere exactly. This avoids importing the
production unordered-pair factor two or its spherical derivative formula.
Both ±38, n=0 sums vanish for both families at
`kappa=1/3,1,2,17/5`.

As a scope control, the same Cartesian route computes nonzero n=±2
projections at `kappa=1` in both families. These frequencies are outside
the n=0 aggregate's claim. Omitting a zero-coupling row is also rejected;
a zero term is not permission to change the complete pair inventory.
Positive perturbations give the nonzero values predicted after (6) and
(7), so replay is not simply accepting every synthetic model as zero.

Reproduce from the repository root:

```sh
python3 -B research/test_d19_positive_floquet_cancellation.py -v
python3 -B -O research/test_d19_positive_floquet_cancellation.py -q
python3 -B -OO research/test_d19_positive_floquet_cancellation.py -q
python3 -B research/d19_positive_floquet_cancellation.py --kappa 1
git diff --check
```

Eight targeted tests pass. Every report keeps actual-profile, period,
omitted-profile-mode, finite-energy, PDE-solution and blow-up claims
false. No P=NP theorem is used or obtained. Exact finite checking is the
methodological connection; no unavailable parallel P=NP research result
is being substituted for a profile estimate.

The next substantive PDE obligation is to constrain these amplitudes
using the actual profile equations and all other modes, rather than
deducing a sign from individual channel couplings. Cancellation of one
necessary finite projection supplies no sufficient existence condition.
The checks use seconds of one local Python process; there is no measured
sustained compute bottleneck requiring a Zig or assembly port.

## Source pins

All dependencies below are in MatthewUtzig/navier-stokes at the stated
base. Their mathematical scope is retained.

1. `research/d19_floquet_coupling.py`, blob
   `4fd181bc4a07c27a2b9f14d7348e07a4ec9ba954`, and
   `NS-PNP-S2_D19_FLOQUET_COUPLING_REPLAY_20261207.md`;
   PR #1524, merge `eaf03ac4d02ba81734985993538c0c1f0ed2f320`.
2. `research/d19_symmetry_packets.py`, blob
   `0f572f4212eeda274bd708217cd597daf478b208`, and
   `NS-PNP_D19_REAL_SYMMETRY_PACKETS_20261207.md`;
   PR #1552, merge `efcab56146b52eb8cc7ff430135536617668bfc7`.
3. `research/NS-PNP-S3_REAL_D19_SCREW_MODEL_CANCELLATION_20261207.md`,
   blob `0e94b4aa1b64334eee8febffc5b6a7db91a7edc3`, and its predecessor
   `NS-PNP-S2_COMPLETE_TYPED_D19_MODEL_CANCELLATION_20261207.md`:
   real and complex models with an independent phase held fixed in spatial
   differentiation, not the log-radius convention (3).
4. `research/check_d19_finite_inventory.py`, blob
   `feb3a2ca91ad451094cd9330132c7398563c8fe9`, and
   `moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py`:
   exact finite coverage, certificate binding and aggregate arithmetic.
