# NS-11: retain the physical enstrophy history inside the Picone test

Date: 2026-12-07 UTC. Master-coordinated task
`NS-11-WEIGHTED-ENSTROPHY-20261207-0557`.
Base: `890e2779d652e12dea212bb2bdbec9208d32ba6e`.
Evidence: R1 conditional analytic estimate, with exact polynomial regression
controls. No same-trajectory envelopes or Navier–Stokes blowup are proved.

## 1. What improves

The physical enstrophy bridge bounds a **total** curvature debt. Multiplying
that total by the largest squared Picone witness discards the enstrophy
history. This note instead integrates the physical enstrophy balance with
the squared witness still present. For a decreasing witness, a lower bound
for enstrophy throughout a time cell gives a favorable contribution.

Let `o'=sigma-nu*d` with `o,d>=0`, and let `phi` have endpoint values one
and zero. Write `w=phi^2`. The exact identity is

\[
\boxed{\int_s^T w\,\nu d
  =o(s)+\int_s^T w\sigma+\int_s^T w'o.}\tag{1}
\]

In particular, the last integral is nonpositive when `w` decreases. It must
not be discarded and then reintroduced with the opposite sign. The bound
below also handles nonmonotone and sign-changing witnesses correctly.

This is a new use of the already merged physical enstrophy identity, not
a new enstrophy evolution theorem. The principal dependencies at the base are
`NS-11_PHYSICAL_ENSTROPHY_CURVATURE_BRIDGE_20261207.md` (merge
`49d364a3d03ff65257a266aa91ae5e022dc8b983`), `signed_picone.py` and
`signed_picone_global.py`. Their domain, source-normalization and boundary
hypotheses are retained.

## 2. Exact abstract theorem

Fix a finite interval `[s,T]`. Assume `o` is nonnegative and absolutely
continuous, `sigma,d` are integrable real functions, `d>=0` almost everywhere,
and `o'=sigma-nu*d` almost everywhere for a constant `nu>0`. Let `phi` be
continuous piecewise affine on the strictly increasing nodes `t_0=s,...,t_n=T`,
with `phi(s)=1`, `phi(T)=0`. No sign or monotonicity of `phi` is required.

On each closed cell suppose that independently valid bounds give

\[
0\le \ell_i\le o(t)\le u_i,
\quad\int_{I_i}\sigma\le S_i,
\quad\int_{I_i}\sigma_-\le N_i,
\quad N_i\ge0.\tag{2}
\]

The enstrophy bounds in (2) hold **throughout the cell**, not just at grid
nodes. Assume also `o(s)<=O_+` and `o(T)>=O_->=0`. Define

\[
a_i=\min_{I_i} w,\quad b_i=\max_{I_i}w,\qquad
V_i^+=\int_{I_i}(w')_+,\quad V_i^-=\int_{I_i}(w')_-.
\]

Then both numbers

\[
Q_1=O_++\sum_i\big[b_i S_i+(b_i-a_i)N_i
                       +u_iV_i^+-\ell_iV_i^-\big],\tag{3}
\]
\[
Q_0=(\max_i b_i)\left(O_+-O_-+\sum_i S_i\right)\tag{4}
\]

are upper bounds for the nonnegative quantity `integral w*nu*d`. Therefore

\[
\boxed{\int_s^T w\nu d\le\min(Q_1,Q_0).}\tag{5}
\]

If either proposed upper bound is negative, the supplied hypotheses and
enclosures are inconsistent. A nonnegative output does not establish that
they are realizable, even as an abstract evolution.

### Proof

The product rule for the absolutely continuous functions `w,o`, followed by
integration, proves (1); the terminal term vanishes because `w(T)=0`.
The signed stretching term is bounded using positive and negative parts:

\[
\int_{I_i}w\sigma
\le b_i\int_{I_i}\sigma_+-a_i\int_{I_i}\sigma_-
=b_i\int_{I_i}\sigma+(b_i-a_i)\int_{I_i}\sigma_-
\le b_iS_i+(b_i-a_i)N_i.\tag{6}
\]

A bound on signed stretching mass alone cannot replace its negative-part
budget in (6). Positive stretching can occur where the witness is largest
and negative stretching where it is smallest. Likewise,

\[
\int_{I_i}w'o\le u_iV_i^+-\ell_iV_i^-.\tag{7}
\]

Substitution proves (3). Integrating the unweighted balance gives
`nu*integral d=o(s)-o(T)+integral sigma`; nonnegativity of `d` and the
maximum of `w` prove (4). This proves (5). No inequality in this proof
uses a sampled derivative or a quadrature rule.

### Exact variation on one affine cell

For endpoint witness values `x,y` with `xy>=0`,

\[
V^+=\max(y^2-x^2,0),\qquad V^-=\max(x^2-y^2,0).
\]

For `xy<0`, the witness crosses zero, so

\[
V^+=y^2,\qquad V^-=x^2.
\]

The latter case requires both variations even when the endpoint squares
are equal. In all cases `V^+-V^-=y^2-x^2`. These are integrated
variations; **no additional cell width** multiplies them or the masses in
(2). All expressions are rational for rational mesh and enclosure inputs.

## 3. Physical Q5 and the conditional scalar test

Use one actual classical, unforced, incompressible, axisymmetric solution
on full `R^3`, smooth across the axis, with the regularity and decay needed
for the physical enstrophy and Q5 observer identities. In the reduced
angular normalization,

\[
o=\tfrac12\int r|\omega|^2\,dr\,dz,\quad
\sigma=\int r\omega\cdot S(u)\omega\,dr\,dz,\quad
d=\int r|\nabla\omega|^2\,dr\,dz.
\]

All vector derivatives are Cartesian. These quantities satisfy the
hypotheses of (1) whenever the preceding regularity, integrability and
vanishing flux conditions hold. Finite initial kinetic energy alone does
not establish every hypothesis or give the enclosures (2).

Suppose the same trajectory, observer and interval obey

\[
m'\ge m^2+P-E,\qquad 0\le E\le\nu^2 C d,\qquad C\ge0.\tag{8}
\]

Here `E` is the **already-divided** nonnegative curvature-debt term in
the scalar inequality, not its variance. The original physical bridge
allows the time-independent bound `C=28 M_*^2/z_*` if
`||eta||_infinity<=M_*` and reduced quartic mass `z>=z_*>0` throughout.
Any smaller `C` needs a separately proved spatial receiver. No derivative
of a time-varying amplitude or mass bound is being silently dropped.

Combining (5) and (8),

\[
\int wE\le\nu C\min(Q_1,Q_0).\tag{9}
\]

If `L_P` is an independently valid lower bound for `integral wP`, the
Picone identity for finite continuation gives

\[
m(s)\le\int_s^T|\phi'|^2-L_P+\nu C\min(Q_1,Q_0).\tag{10}
\]

A strict initial lower bound exceeding the right side contradicts finite
continuation **under all these assumptions**. Equality is inconclusive.
`check_enstrophy_picone_witness` obtains `L_P` from the existing exact
global negative-mass allocation receiver; pressure and curvature remain
separate budgets. Its `curvature_factor_upper` input means `C` in (8),
not a curvature mass, not `nu*C`, and not a variance to divide again.

Under Navier–Stokes scaling with factor lambda, `o` and the stretching
time masses have degree one; `C` has degree one; viscosity is unchanged.
Thus the right side of (9) has degree two, matching `m`, the kinetic
witness cost, and the time-integrated Riccati source. This also checks
the absence of a spurious time-width or viscosity factor.

## 4. Reproducible scalar controls

On `[0,1]`, take `o(t)=1-t`, `nu*d=1`, `sigma=0`, and `phi=1-t`.
The exact weighted dissipation is `1/3`. With two half-width cells,
the lower enstrophy bounds are `(1/2,0)` and the upper bounds `(1,1/2)`.
Formula (3) gives `Q_1=5/8`, whereas (4) gives `Q_0=1`.
These enclosures are actual bounds for this explicit scalar energy path;
no Navier–Stokes field realizing it is asserted.

With the hypothetical scalar inputs `nu=C=1`, `P=0`, `m(0)>=7/4`,
the new Picone cost is `13/8`, giving strict margin `1/8`. The coarse
cost is `2`, which is inconclusive. Refining the valid enstrophy envelopes
on the same path makes the weighted bound decrease to `1/3`.

The tests also directly integrate polynomial witnesses with sign changes,
verify the product-rule identity, retain a nonzero weighted stretching
integral when its signed mass is zero, test contradictory data, and check
the complete NS scaling of the scalar receipt. Tests are independent
algebraic controls, not an interval PDE certificate.

```sh
python3 -B research/test_q5_weighted_enstrophy.py
python3 -B -OO research/test_q5_weighted_enstrophy.py
git diff --check
```

Eight tests pass in normal and `-OO` modes. Every PDE-validation flag is
false. The next research task is to obtain compatible full-cell enstrophy,
stretching, observer-shape and pressure bounds on a canonical actual
trajectory. This estimate makes those data more useful when available;
it supplies neither their existence nor finite-time blowup.
