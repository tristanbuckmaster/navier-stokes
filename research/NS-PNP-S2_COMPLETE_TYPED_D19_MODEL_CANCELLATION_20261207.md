# NS-PNP-S2: a complete typed D19 model with exact cancellation

**Date:** 2026-12-07. **Dependency base:** 5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae.  
**Publication base:** 10e59b0243f6c1e54509aa3feed940b26783f0b9.  
**Evidence:** R1 finite model identity; R2 independent exact algebraic checks.  
**Scope:** six complex divergence-free homogeneous test fields, not an actual
profile, real finite-energy initial data, or a Navier-Stokes solution.

## Result

The finite inventory consisting of P/T degree-19 modes at radial order 9 and
P/T degree-20/21 modes at radial order 10 has eight candidate pairs for the
order-19, degree-39, azimuthal-38, phase-frequency-zero source channel.
All eight are now derived, included and checked against the typed inventory.

Let \(x_P,x_T\) be the two order-9 amplitudes and let
\(y_{P20},y_{T20},y_{P21},y_{T21}\) be the four order-10 amplitudes.
In the unnormalized complex-harmonic convention below, the complete
degree-39 coefficient for this finite model is

\[
C=\frac{6403}{210}x_Py_{P20}
 -60040x_Ty_{T20}
 +i\left(-20828x_Py_{T21}
       +\frac{4203484}{231}x_Ty_{P21}\right).
\]

The additional T19–P21 source coefficient is \(4203484i/231\).
The full table, with each unordered cross pair included once, is:

| Order-9 mode | P20 | T20 | P21 | T21 |
|---|---:|---:|---:|---:|
| P19 | \(6403/210\) | \(0\) | \(0\) | \(-20828i\) |
| T19 | \(0\) | \(-60040\) | \(4203484i/231\) | \(0\) |

For unit amplitudes,
\[
C=-\frac{12601997}{210}-i\frac{607784}{231},
\qquad |C|^2=\frac{19252989874014689}{5336100}.
\]

Nevertheless, the strictly positive amplitude choice
\[
x_P=x_T=y_{T20}=y_{T21}=1,\qquad
y_{P20}=\frac{663600}{337},\qquad
y_{P21}=\frac{29337}{25631}
\]
gives \(C=0\) exactly. All six mode amplitudes are nonzero. This is an explicit
finite-model cancellation, showing why isolated nonzero P-P, T-T and P-T
examples cannot prove a full profile coefficient is nonzero.

## Fields, normalization and proof

Write \(w=x+iy\), \(r=|(x,y,z)|\), and use solid harmonics
\[
H_{19}=w^{19},\quad H_{20}=zw^{19},\quad
H_{21}=(x^2+y^2-40z^2)w^{19}.
\]
All three are harmonic. For \(\lambda=1+2a\),
\(c=(2-\lambda)/[\ell(\ell+1)]\), and \(d=1-c\ell\), set
\[
P_\ell^{(a)}
 =c\,r^{1-\lambda-\ell}\nabla H_\ell
   +d\,r^{-1-\lambda-\ell}H_\ell x,\qquad
T_\ell^{(a)}=r^{-\lambda-\ell}x\times\nabla H_\ell.
\]
Here the final \(x\) in each vector expression denotes the position vector.
These equal the spherical conventions in the pinned vector-type note [1].
They are smooth complex fields on \(r>0\) and divergence-free.

Attach the phase factor \(e^{i\sigma}\) to the two order-9 modes and
\(e^{-i\sigma}\) to the four order-10 modes. The phase \(\sigma\) is an
independent fixed parameter during spatial differentiation; it is **not**
silently replaced by a logarithm of radius. No profile evolution equation or
Floquet radial ansatz is assumed.

At \(r=1\), direct Cartesian differentiation gives
\[
\partial_iP_j
=c[(1-\lambda-\ell)x_iH_j+H_{ij}]
+d[(-1-\lambda-\ell)x_iHx_j+H_ix_j+H\delta_{ij}],
\]
\[
\partial_iT_j
=(-\lambda-\ell)x_i(x\times\nabla H)_j
 +(e_i\times\nabla H+x\times\nabla H_i)_j.
\]
The checker forms the full derivatives before setting \(y=0\); in particular
it retains the second \(y\)-derivative of \(x^2+y^2-40z^2\).
The trace of each gradient vanishes after imposing \(x^2+z^2=1\).

Use the source convention +tr((grad U)^2), corresponding to -Delta p.
For each unordered pair, its cross source is
\[
\operatorname{tr}(G_aG_b+G_bG_a)=2\operatorname{tr}(G_aG_b).
\]
Thus the table already includes both ordered terms. Including each row twice
would double the source. The cross radial power is
\(r^{-20}r^{-22}=r^{-42}\), and the phase frequencies sum to zero.
The two same-order groups have radial orders 18 and 20 and do not enter this
order-19 coefficient. The full candidate set is therefore exactly \(2\cdot4=8\).

Both factors have azimuthal index 19, so the scalar cross source has index 38.
Rotational covariance reduces its polar calculation to \(y=0\).
Pairing with \(Y=z(x+iy)^{38}\) on the unit sphere and dividing by its squared
norm cancels the common azimuthal factor \(2\pi\). The polar norm is
\[
N=\int_{-1}^{1}z^2(1-z^2)^{38}\,dz
=\frac{18889465931478580854784}{5240976425750138602503975}.
\]
One calculation uses Cartesian polynomial derivatives and expands
\((1-z^2)^h\) by the binomial theorem before integrating each monomial.
A second calculation uses the earlier spherical-frame gradient and exact
beta-moment formula [2]. They agree for all eight entries. Each of the four
nonzero cross sources is exactly its displayed coefficient times
\(r^{-42}\cos\vartheta\,\sin^{38}\vartheta\,e^{i38\phi}\), as separately checked by polynomial
reduction. The other four have zero target projection, consistently with
vector-type inversion parity; their full source need not vanish.

Substitution of the two amplitude choices into the displayed bilinear
coefficient proves the unit-amplitude value and the exact cancellation.
This completes the finite-model argument.

## Reproduction and inventory application

Run from the repository root:

~~~sh
python3 -B research/test_d19_complete_typed_model.py -v
python3 -B research/check_d19_complete_typed_model.py
~~~

Four tests passed in 0.101 seconds in the local review environment. The
checker verifies six divergence identities, eight Cartesian/spherical
coupling agreements, the exact target shape of all four nonzero sources,
two complete eight-pair inventories, and the two resulting sums.
The result is recorded in d19_complete_typed_model_20261207.json.

Both cases pass the NS-PNP-S1 sidecar [3]. Four zero-coupling rows remain
explicit. Omitting even one of them fails finite coverage. The original
D19 arithmetic pack [4] returns example-only-computed in both cases, and
all actual-profile and blow-up claims remain false.

This example also exposes a concrete schema issue: six typed modes collapse
to only three numeric \((a,\ell,m,n)\) tuples. A future duplicate-pair guard
based only on numeric labels would reject legitimate P/T contributions.
Production integration must bind vector-family and basis convention to each
mode before treating numeric pair identity as sufficient.

## Limits and next obligation

These fields are complex and singular at the origin; no real D19 symmetrization,
finite-energy reconstruction, exact profile, PDE evolution, stability, or
omitted-mode tail estimate is proved. Zero tail in the synthetic fixture
means only that the stated six-mode model is exactly finite. It is not a
bound on omitted modes of an actual profile. Other spherical-harmonic
coefficients can survive when this target coefficient cancels.

The next useful input is an independently verified candidate inventory with
typed amplitudes, basis-normalized couplings and analytic tail bounds.
P=NP is not assumed, and this calculation establishes no complexity-theoretic
or Navier-Stokes blow-up result.

## Pinned dependencies

All paths below refer to base 5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae
in MatthewUtzig/navier-stokes.

1. research/DSS_D19_VECTOR_TYPE_PRESSURE_COUPLINGS_20261205.md.
2. research/check_dss_d19_vector_type_pressure_couplings.py, Git blob
   d1b54521d295be59dfab422d42450e4594b90f06; source SHA-256
   e7470071c18663886a839382abfbebe4436666fccb85f3e68fd6f595e8ec8e1d.
3. research/check_d19_finite_inventory.py, introduced by PR #1514.
4. moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py.

Source links:
https://github.com/MatthewUtzig/navier-stokes/tree/5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae/research
