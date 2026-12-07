# D19 Floquet coefficient certificates over a frequency interval

**Date:** 2026-12-07 UTC.

**Coordinated task:** NS-PNP-KERNEL-CONTINUATION-20261207-0557.

**Base:** `49d364a3d03ff65257a266aa91ae5e022dc8b983` in
`MatthewUtzig/navier-stokes`.

**Evidence:** R1 finite-model polynomial and enclosure theorem, with exact
arithmetic regression and an independent Cartesian reference. No actual
profile, period enclosure, continuum certificate, or blow-up is verified.

## 1. Improvement and precise hypotheses

The existing `d19_floquet_coupling.py` derives the source coefficient at one
positive rational frequency. Its associated note explicitly leaves interval
frequency verification open. Substituting a nearby rational frequency for an
unknown true frequency cannot discharge that obligation.

`d19_floquet_interval.py` now derives a polynomial for the entire frequency
parameter and encloses that polynomial on a supplied rational interval. It
sums all typed pair contributions **before** enclosing the result. Exact
cancellation is therefore preserved instead of being lost in separate pair
absolute-value bounds. Finite search can discard a frequency interval only
when the resulting strict certificate excludes zero throughout it.

The setting is the declared finite exterior model on
`s in R`, `x in R^3 \ {0}`, with the basis convention
`d19.legendre-constant-or-leading.floquet.v1` of the dependency [1]. There is
no regularity or boundary condition at the origin. The model fields are
smooth away from the origin and generally singular there. The Fourier labels
obey the checked D19 screw selection, and the typed inventory includes every
pair with radial orders summing to 19, azimuthal indices summing to 38, and
phase indices summing to zero. No other coupling is silently discarded.

Every mode amplitude is a **fixed exact Gaussian rational throughout the
frequency interval**. The basis harmonics and normalization are fixed too.
This is not a statement about a family of profile solutions whose amplitudes
vary with frequency. Applying the result to such a family requires a separate
uniform bound for that variation, or a further multivariate enclosure.

Let `0 < L <= U` be rational and let `kappa in [L,U]`. Use

\[
\lambda=1+2a-i\kappa n,\qquad
U_P=r^{-\lambda}e^{-i\kappa ns/2}
 \left(Y_{\ell m}e_r+
 \frac{2-\lambda}{\ell(\ell+1)}\nabla_S Y_{\ell m}\right),
\]

\[
U_T=r^{-\lambda}e^{-i\kappa ns/2}e_r\times\nabla_S Y_{\ell m}.
\]

The pressure convention is `-Delta p = tr((grad U)^2)`. Each unordered pair
uses its already symmetrized cross source `2 tr(G_a G_b)`; no extra factor
two is introduced. The normalized target is the same `(19,39,38,0)` channel
as [1]. No finite-energy reconstruction or Navier--Stokes evolution equation
is imposed.

## 2. Polynomial-degree theorem and exact derivation

**Theorem.** Under these finite-model hypotheses, every normalized P-P
coupling has degree at most four in `kappa`, every P-T or T-P coupling has
degree at most three, and every T-T coupling has degree at most two. The
complete finite coefficient `C(kappa)` is a Gaussian-rational polynomial of
degree at most four.

**Proof.** After removing the common radial and temporal factors, the
poloidal components are affine functions of `lambda`, hence affine functions
of `kappa`. Toroidal components are independent of `kappa`. Angular
differentiation preserves this degree. One radial derivative multiplies a
component by `-lambda`, so the spherical orthonormal gradient has degree at
most two for P and one for T. The remaining connection terms contain no
frequency-dependent denominator. Contracting two gradients adds their
degrees. The target's angular integration is a fixed linear functional with
a fixed, positive normalization; it cannot increase degree. For the selected
pair, `n_a+n_b=0`, so the radial/temporal oscillatory factors cancel. Thus no
unexpanded exponential remains in the projected coefficient. The finite
Gaussian-rational amplitudes are independent of `kappa`, so multiplying and
summing preserves the degree bound. All angular moments in this basis are
rational beta moments. This proves the claim.

For a pair with degree bound `d`, the implementation derives its exact values
at `kappa=0,...,d` through the existing spatial-gradient and angular-integral
code. Lagrange interpolation over these `d+1` distinct exact rational nodes
then determines the polynomial identically. Zero is an internal algebraic
sample, not an allowed physical-frequency interval endpoint. The degree
bound is proved above; it is not guessed from observed sample values.

The separately supplied point certificate must first pass the prior inventory,
coupling and aggregate replay at an anchor `kappa_0 in [L,U]`. The derived
polynomial must also reproduce that aggregate exactly at the anchor. An
incorrect or stale point coupling cannot pass by refreshing only a JSON hash.

## 3. Exact Bernstein enclosure and uniform-tail condition

Write either real coordinate of `C` as
`p(kappa)=sum_(k=0)^4 c_k kappa^k`, padding missing coefficients with zeros.
On a cell `[A,B]`, set `kappa=A+(B-A)t`. Its power coefficients in `t` are

\[
q_j=\sum_{k=j}^4 c_k {k\choose j}A^{k-j}(B-A)^j.
\]

Its degree-four Bernstein coefficients are

\[
b_i=\sum_{j=0}^i q_j\frac{{i\choose j}}{{4\choose j}},\qquad 0\le i\le4.
\]

Indeed the identity
`t^j = sum_(i=j)^4 [binom(i,j)/binom(4,j)] binom(4,i)t^i(1-t)^(4-i)`
follows by factoring `t^j` and expanding `(t+1-t)^(4-j)`. Substitution gives

\[
p(A+(B-A)t)=\sum_{i=0}^4 b_i{4\choose i}t^i(1-t)^{4-i}.
\]

For `0<=t<=1`, these basis functions are nonnegative and sum to one, so
`min b_i <= p <= max b_i`. This proof covers constant polynomials and point
intervals too. Every operation is exact rational arithmetic; no binary
floating point or numerical outward-rounding assumption enters the proof.

Apply the construction to the real and imaginary parts of the **summed**
polynomial. For each rectangle `[a,b]+i[c,d]`, define

\[
\delta^2=\operatorname{dist}(0,[a,b])^2+
          \operatorname{dist}(0,[c,d])^2.
\]

Every coefficient value in that cell has modulus at least `delta`.
The implementation divides `[L,U]` into a caller-selected, bounded number of
equal rational cells and takes the minimum of these squared distances.
The cells share their endpoints and cover the entire closed interval.

If a full coefficient has the form `C_full(kappa)=C(kappa)+e(kappa)` and a
separately justified **uniform** estimate `|e(kappa)|<=E` holds throughout
the interval, then

\[
\min_{\rm cells}\delta^2>E^2
\quad\Longrightarrow\quad C_{\rm full}(\kappa)\ne0
\quad\hbox{for every }\kappa\in[L,U].
\]

This follows from the triangle inequality. Equality is insufficient. The
reported squared margin `min delta^2-E^2` is a strict-comparison margin; it
is not asserted to be a lower bound for `|C_full|^2`. An enclosure touching
zero is inconclusive unless an independent root witness or the exact zero
polynomial establishes more. The receipt explicitly distinguishes an
identically zero finite polynomial from failure of interval exclusion.

The request therefore contains its own `uniform_tail_error_bound` and
`uniform_tail_evidence_sha256`. It **does not reuse** the old point
certificate's tail as a uniform bound. The reference digest is a content
reference only; this checker does not authenticate or verify the source
inequality. Actual profile period, coefficients, complete-mode inclusion,
symmetries, and uniform tail validation remain false in every receipt.

## 4. Exact examples and limiting cases

The published synthetic one-pair example has

\[
C(\kappa)=\frac{6403+1561\kappa^2}{210}
          -i\frac{267}{35}\kappa,\qquad
\kappa\in[1/3,2/3].
\]

Two cells give the exact squared-distance lower bound
`176315849/178605`, attained at the left endpoint. The sample is explicitly
example-only. Its placeholder evidence digest does not refer to a genuine
profile or uniform-tail proof.

For a cancellation test, take the real-seed 24-mode family of [2], fix the
six positive seed parameters at the cancellation choice for `kappa=1`, and
then vary only `kappa`. The complete 16-pair sum is exactly

\[
C(\kappa)=i\frac{534}{35}(\kappa-1).
\]

The interval `[1/2,3/2]` contains a root and is correctly not excluded,
although the endpoint values are both nonzero. A further synthetic example
sets the P20 seed to zero and restores T21 to one; the remaining nonzero
pair polynomials cancel identically before enclosure. The checker reports
the exact zero polynomial. This is a finite-model cancellation only.

Subdivision can improve an inconclusive bound without changing any input
hypothesis: `(kappa-2)^2+1/4` on `[1,3]` has a degree-four whole-interval
Bernstein enclosure containing zero; two cells certify squared distance at
least `1/16`. Conversely roots at endpoints and at cell boundaries always
remain included. The constant example `3+4i` illustrates the use of both
coordinates: its distance is five even though neither coordinate alone
excludes a tail of size `49/10`. A tail of exactly five fails the strict test.

## 5. Reproduction, input boundaries and resource use

All dependencies below are pinned to the base commit above. New artifacts:

- `research/d19_floquet_interval.py`: derivation, interval request parser,
  exact Bernstein receipt, and CLI.
- `research/test_d19_floquet_interval.py`: independent Cartesian comparisons,
  Bernstein identity checks, root/cancellation and invalid-input regressions.
- `research/fixtures/d19_frequency_interval.*.json`: four synthetic inputs
  and their deterministic expected receipt.

From the repository root:

```sh
python3 -B research/test_d19_floquet_interval.py -v
python3 -B -O research/test_d19_floquet_interval.py
python3 -B -OO research/test_d19_floquet_interval.py
python3 -B research/d19_floquet_interval.py \
  research/fixtures/d19_frequency_interval.inventory.json \
  research/fixtures/d19_frequency_interval.certificate.json \
  research/fixtures/d19_frequency_interval.binding.json \
  research/fixtures/d19_frequency_interval.request.json
```

Exit 0 means the finite range calculation was replayed, even if exclusion
is inconclusive or the polynomial is identically zero. Exit 1 means the
anchor's finite coverage/coupling/aggregate replay failed. Exit 2 means
invalid input or an internal arithmetic inconsistency. Users must inspect
the specific nonzero and evidence flags; exit 0 is not a blow-up claim.

The inherited input contract limits each JSON file to 16 MiB, the model to
64 modes and 128 pairs, degrees to 1 through 64, radial orders to 0 through
19, and absolute Fourier index to 64. New requests permit 1 through 256
subintervals and rational strings of at most 256 characters. Duplicate
JSON keys, floats, boolean aliases, noncanonical rationals, reversed or
nonpositive intervals, unsupported schemas and missing uniform-tail fields
are rejected. A point interval requires one cell.

All 16 focused tests pass in normal, `-O`, and `-OO` modes (0.789, 0.685, and
0.687 seconds in the local review environment). The 13 earlier Floquet
coupling tests and 17 finite-inventory tests also pass unchanged. This is
bounded exact arithmetic, with no demonstrated native-code
performance bottleneck. No Zig port, assembly, worker dispatch or runtime
hot swap is claimed. Polynomial derivation takes at most five existing
coupling evaluations per pair, and enclosure is linear in the cell count
with fixed polynomial degree. Exact rational bit complexity is not constant.

## 6. P=NP connection and remaining PDE implication

The useful computational-complexity connection is proof-producing search:
candidate generation may suggest a frequency range, but an independent
deterministic replay checks its arithmetic before pruning it. LRAT's
separation of SAT search from efficiently checked proof evidence is a design
analogy [3]. No P=NP statement or result from a separate P=NP repository is
used. A bounded search of connected repository metadata did not identify
such a result, so none is assumed.

The next actual-profile obligation is to obtain a justified frequency
enclosure and compatible coefficient/error evidence. For example, certified
positive enclosures `pi in [p_lo,p_hi]` and `S in [S_lo,S_hi]` would imply
`4*pi/S in [4*p_lo/S_hi, 4*p_hi/S_lo]`; the present code supplies neither
input enclosure. It also does not prove the profile equation, stability,
finite-energy localization, a same-trajectory amplification estimate, or
finite-time breakdown. Excluding zero in one finite exterior source channel
is a compatibility diagnostic, not construction of a Navier--Stokes solution.

### Dependencies and source

[1] `research/d19_floquet_coupling.py`,
`research/NS-PNP-S2_D19_FLOQUET_COUPLING_REPLAY_20261207.md`,
`research/check_d19_finite_inventory.py`, and
`research/check_dss_d19_vector_type_pressure_couplings.py` at the base commit.

[2] `research/d19_positive_floquet_cancellation.py` and
`research/NS-PNP_D19_POSITIVE_FLOQUET_CANCELLATION_20261207.md` at the same base.

[3] L. Cruz-Filipe et al., *Efficient Certified RAT Verification*,
[arXiv:1612.02353v2](https://arxiv.org/abs/1612.02353v2).
The source supports only the proof-checking design analogy; the polynomial
and Bernstein arguments above are derived in full here.
