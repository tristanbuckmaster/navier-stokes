# NS-PNP-S2: retain radial Floquet derivatives in D19 pressure couplings

**Date:** 2026-12-07  
**Task:** NS-PNP-S2-COUPLING-20261207  
**Base:** `127bee1870d65d5d2b6a7ab39c72e8c438470e2a` in MatthewUtzig/navier-stokes  
**Evidence:** R1 exact model identities; R2 independent Cartesian/spherical
arithmetic checks. No actual profile, continuum certificate, or blow-up result.

## Result and the missing derivative

The prior vector-type calculation [1] uses real homogeneity
`lambda = 1 + 2*a` while recording Fourier labels `n=+1,-1`. It correctly
computes a nonoscillatory model. In the repository's far-field Floquet
convention [2], however,

\[
\eta=\log r-s/2,\qquad \kappa=4\pi/S,\qquad
r^{-1-2a}e^{i\kappa n\eta}
=r^{-\lambda}e^{-i\kappa ns/2},\quad
\lambda=1+2a-i\kappa n.
\]

The radial derivative therefore changes both the gradient and the coefficient
needed to make a poloidal mode divergence-free. This note computes those
terms. With exactly the harmonic normalization below, the three earlier
model pairs now give:

| Sector | First `(a,ell,m,n)` | Second `(a,ell,m,n)` | Symmetrized normalized coefficient |
|---|---|---|---|
| P-P | `(9,19,19,1)` | `(10,20,19,-1)` | `(6403+1561*kappa^2)/210 - (267/35)*i*kappa` |
| T-T | `(9,19,19,1)` | `(10,20,19,-1)` | `-60040` |
| P-T | `(9,19,19,1)` | `(10,21,19,-1)` | `5740*kappa - 20828*i` |

These identities hold for every real `kappa`. For every real frequency, the
P-P coefficient has strictly positive real part, the T-T coefficient is
strictly negative, and the P-T coefficient has a nonzero constant imaginary
part. Thus every sector can contribute to the resonant channel even after
the actual radial Fourier derivative is included. This is a pair-level
nonvanishing statement; amplitudes and other pairs can still cancel it.

## Precise model and normalization

The domain is `s in R`, `x in R^3 \ {0}`. Write `r=|x|`, `c=cos(theta)` and
`h=sin(theta)`. No boundary condition at the origin is imposed: these exterior
model modes are generally singular there and are not admissible initial data.
All derivatives below are spatial derivatives at fixed `s`.

For `ell>=1` and `|m|<=ell`, differentiate the Legendre polynomial `P_ell(c)`
exactly `|m|` times. Divide the resulting polynomial by its nonzero constant
coefficient if there is one, and otherwise by its leading coefficient.
Call the result `p_(ell,|m|)(c)`, and set

\[
Y_{\ell m}(\theta,\phi)
=h^{|m|}p_{\ell,|m|}(c)e^{im\phi}.
\]

This fixes a real phase and an unnormalized basis; in particular
`Y_(ell,-m)=conjugate(Y_(ell,m))`. The needed harmonics are

\[
Y_{19,19}=h^{19}e^{19i\phi},\quad
Y_{20,19}=ch^{19}e^{19i\phi},\quad
Y_{21,19}=(1-41c^2)h^{19}e^{19i\phi},\quad
Y_{39,38}=ch^{38}e^{38i\phi}.
\]

For `lambda=1+2a-i*kappa*n`, define

\[
U_P=r^{-\lambda}e^{-i\kappa ns/2}
\left(Y_{\ell m}e_r+
\frac{2-\lambda}{\ell(\ell+1)}\nabla_S Y_{\ell m}\right),
\qquad
U_T=r^{-\lambda}e^{-i\kappa ns/2}
e_r\times\nabla_S Y_{\ell m}.
\]

Both fields are divergence-free. For P this follows directly from

\[
\operatorname{div} U_P
=r^{-\lambda-1}e^{-i\kappa ns/2}
\left((2-\lambda)Y+
\frac{2-\lambda}{\ell(\ell+1)}\Delta_S Y\right)=0.
\]

For T it is the zero surface divergence of a rotated surface gradient.
Keeping the old real tangential coefficient while differentiating the true
Floquet factor instead leaves divergence

\[
i\kappa n\,r^{-\lambda-1}e^{-i\kappa ns/2}Y.
\]

The old coefficient is therefore compatible with this spatial model only
when `kappa*n=0`. This statement does not invalidate the earlier explicitly
nonoscillatory model; it specifies the extra derivative required to apply it
to logarithmic-radius Fourier modes.

Use the Poisson convention `-Delta p = tr((grad U)^2)`. For an unordered
pair with `a_1+a_2=19`, `m_1+m_2=38`, `n_1+n_2=0`, its cross source is

\[
2\operatorname{tr}(G_1G_2)
=r^{-42}e^{38i\phi}F(c,h).
\]

The factor two accounts for both orientations. A diagonal inventory pair
cannot occur because `2*a=19` has no integer solution. Its normalized
coefficient is

\[
C=\frac{\int_{-1}^{1}F(c,\sqrt{1-c^2})\,c(1-c^2)^{19}\,dc}
        {\int_{-1}^{1}c^2(1-c^2)^{38}\,dc}.
\]

The omitted azimuthal factor `2*pi` cancels. This is a coefficient, not the
unnormalized inner product called `J` in earlier notes. Reversing the Poisson
convention reverses all source signs.

## Proof of the three identities

An independent Cartesian computation makes the derivative and normalization
check explicit. Let `w=x+iy`, `v=x-iy`, `R2=wv+z^2`. The solid harmonics for
the three input degrees are

\[
H_{19,19}=w^{19},\quad H_{20,19}=zw^{19},\quad
H_{21,19}=(wv-40z^2)w^{19}.
\]

If `H=r^ell Y`, then the P mode, after omitting its spatially constant time
factor, equals `r^(-p)*V`, where

\[
p=\lambda+\ell+1,\quad
t=\frac{2-\lambda}{\ell(\ell+1)},\quad
V=(1-t\ell)xH+t r^2\nabla H.
\]

For T the corresponding expressions are
`p=lambda+ell`, `V=x cross grad H`. At `r=1`,

\[
\partial_j(r^{-p}V_i)=\partial_j V_i-px_jV_i.
\]

Thus the contraction is a finite polynomial computation. In complex
Cartesian coordinates `partial_x=partial_w+partial_v` and
`partial_y=i*(partial_w-partial_v)`. To project it, multiply the resulting
polynomial by `z*v^38`. A monomial `w^A*v^B*z^C` integrates to zero on the
sphere unless `A=B` and `C` is even; otherwise its integral divided by
`2*pi` is

\[
\int_{-1}^{1} c^C(1-c^2)^A\,dc
=\sum_{j=0}^{A}(-1)^j\binom{A}{j}\frac{2}{C+2j+1}.
\]

The denominator is the same formula for `A=38,C=2`. These equations give
a complete rational procedure for every coefficient in the table.

For a finite identity check, each P gradient has degree at most two in
`kappa`, and each T gradient at most one. The projected P-P, T-T and P-T
coefficients consequently have degrees at most four, two and three.
The two coordinate implementations give these exact values:

| `kappa` | P-P real part | P-P imaginary part | T-T | P-T real part | P-T imaginary part |
|---:|---:|---:|---:|---:|---:|
| 0 | `6403/210` | `0` | `-60040` | `0` | `-20828` |
| 1 | `3982/105` | `-267/35` | `-60040` | `5740` | `-20828` |
| 2 | `12647/210` | `-534/35` | `-60040` | `11480` | `-20828` |
| 3 | `10226/105` | `-801/35` | `-60040` | `17220` | `-20828` |
| 4 | `31379/210` | `-1068/35` | `-60040` | `22960` | `-20828` |

The displayed closed polynomials have those values. The difference has
degree at most four and five distinct roots, hence is identically zero.
This proves the three identities; the nonvanishing statements follow from
their indicated real or imaginary parts. The independent Cartesian tests
use the explicit binomial moments above, while the spherical calculation
uses factorial beta moments. No floating point fitting is involved.

## Finite replay contract

`research/d19_floquet_coupling.py` composes the S1 finite inventory binding
[3] with a fresh angular derivation and a replay of the existing aggregate
arithmetic [4]. Inputs are the same inventory, aggregate certificate and
binding, plus `--kappa` as a positive canonical rational string. The required
inventory basis label is `d19.legendre-constant-or-leading.floquet.v1` and
families are exactly `poloidal` or `toroidal`.

The CLI supports at most 64 modes, 128 supplied pairs, degree `1..64`, radial
order `0..19`, and `|n|<=64`. The inherited JSON and rational text limits also
apply. Every inventory mode is validated, including modes with no target
partner. Out-of-scope input is rejected, never silently truncated. A zero
coupling must still have its explicit contribution row.

On accepted finite coverage, the checker constructs each gradient with the
complex exponent, derives the normalized angular integral, compares it to
the supplied coupling, and sums its own derived values times the bound
amplitudes. It reports exact values and content digests. This makes a
search-generated or stale coupling table independently reviewable. A changed
coupling cannot pass merely by refreshing the binding hash.

Exit codes are 0 when finite coverage, every coupling and the independently
derived aggregate sum match, 1 for a coverage/coupling/aggregate mismatch,
and 2 for invalid or unsupported input.
The existing aggregate verifier requires a nonempty contribution list, so
this composed replay does not accept a vacuous empty aggregate.

The result certifies only the declared finite model. It always leaves actual
profile basis/period matching, profile coefficient validity, full spatial
half-turn and reality constraints, profile inventory completeness, omitted
tail bounds and blow-up false. The reality-partner identity
`(m,n)->(-m,-n)` conjugates the gradient and is tested. It must not be confused
with the same-`n` spatial half-turn relation. The finite inventory need not
contain either full set of symmetry partners; the checker makes no such claim.

The mathematical table covers every real `kappa`, but the generic CLI accepts
only exact rational `kappa`. Approximating an unknown period by a rational
and replaying it is not validation at the true period. An interval-frequency
extension would need outward rounding and an authenticated period enclosure.

## Computational-complexity transfer and validation

The concrete idea carried over from SAT proof checking [5] is to separate
candidate generation from explicit independent checking. S1 checks which
pairs are present; this follow-up derives what each pair contributes. No
P=NP theorem, solver artifact, or assumed complexity collapse enters the
argument. The continuum existence and stability obligations remain analytic.

From the repository root:

```sh
python3 -B research/test_d19_floquet_coupling.py -v
python3 -B -O research/test_d19_floquet_coupling.py
python3 -B -OO research/test_d19_floquet_coupling.py
python3 -B research/test_d19_finite_inventory.py
python3 -B moana-kernel/tests/test_d19_order19_resonance.py
python3 -B research/d19_floquet_coupling.py \
  inventory.json certificate.json binding.json --kappa 1/3
```

Thirteen focused tests passed in 0.230 seconds in the final review run and
also passed under `-O` and `-OO`. The 17 S1 inventory tests and the 13 existing
D19 pack tests passed unchanged.
They include the independent coordinate checks, a noninteger frequency,
reversal of an unordered pair, the omitted-Floquet-derivative divergence,
stale/static coupling rejection, exact basis and family enforcement, missing
finite coverage, explicit zero rows, reality partners, strict integer bounds
before cache lookup, content binding, cache mutation isolation, and rejection
of an independently detected aggregate mismatch. The implementation uses the Python
standard library. This subsecond workload supplies no performance evidence
for a Zig or assembly port, and no worker dispatch is needed.

## Remaining obligations

Obtain independently validated profile coefficients, match their basis and
period to this convention, include all finite P/T pairs and omitted-mode
bounds, and perform the complete coefficient sum. Even nonzero full source
projection would establish a pressure-resonance condition rather than a
nonzero exact profile or smooth finite-energy blow-up solution. The profile
existence, stability, localization and finite-time breakdown chain is open
in this contribution.

## Dependencies and sources

Repository dependencies below are pinned to the base commit stated above.

1. `research/DSS_D19_VECTOR_TYPE_PRESSURE_COUPLINGS_20261205.md` and
   `research/check_dss_d19_vector_type_pressure_couplings.py`: normalization,
   exact spherical polynomial algebra and prior nonoscillatory models.
2. `research/DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md`:
   `eta=log r-s/2`, period and screw selection conventions.
3. `research/check_d19_finite_inventory.py` and
   `research/NS-PNP-S1_D19_FINITE_INVENTORY_COVERAGE_20261207.md`:
   finite typed inventory and pair-binding contract.
4. `moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py`:
   supplied aggregate arithmetic. Its production manifest and admission
   behavior are not modified by this standalone replay.
5. L. Cruz-Filipe et al., *Efficient Certified RAT Verification*,
   arXiv:1612.02353v2, https://arxiv.org/abs/1612.02353v2.
   The application here is a verification design analogy, not an invocation
   of the SAT theorem or a formal verification of the Python code.
