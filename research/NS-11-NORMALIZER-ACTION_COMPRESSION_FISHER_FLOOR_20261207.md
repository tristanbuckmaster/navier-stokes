# NS-11-NORMALIZER-ACTION: a uniform normalizer from prefix action bounds

Date: 2026-12-07 UTC. Task: NS-11-NORMALIZER-ACTION.

Source base: 890e2779d652e12dea212bb2bdbec9208d32ba6e.

Evidence: R1 conditional scalar/analytic implication; R2 exact receiver checks.

## 1. Result and relation to existing work

The existing Q5 power-density hierarchy already proves the normalizer ODE.
NS-11-GOOD-START already uses its Fisher-corrected compression clock and
provides an exact rational logarithm enclosure. This note reuses those results.
The additional contribution is a **uniform-in-time** normalizer certificate
from explicitly stated prefix bounds, followed by the correctly directed
transfer of an unnormalized powered-field H2 time budget.

Fix p>=2, constant nu>=0 and one time interval J=[s,T], T>s. Write
\[
A=u^r/r,\quad m_p=-\langle A\rangle_p,\quad
\psi=\eta^{p/2},\quad Z_p=\int_{\mathbb R^5}\eta^p=\|\psi\|_2^2,
\quad I_p=\frac{\|\nabla\psi\|_2^2}{Z_p}.
\]
The symbol I_p here is the normalized gradient energy called Q_p in
NS-11-GOOD-START. It is distinct from the H2 ratio in NS-11-POWERFIELD.

Assume the mass identity below is valid, Z_p(s)>=z0>0, and that the same
solution and observer satisfy
\[
\boxed{\int_s^t m_p(\tau)\,d\tau\ge C
\quad\hbox{for every }t\in[s,T],\qquad
\int_s^T I_p(t)\,dt\le F.}
\tag{1}
\]
Here C<=0 and F>=0. The inclusion of t=s forces C<=0. Then
\[
\boxed{Z_p(t)\ge z0\exp\left(2(p-1)\left[C-\frac{2\nu}{p}F\right]\right)
\quad\hbox{for every }t\in[s,T].}
\tag{2}
\]
A rational candidate z_* is certified when a rigorous rational **upper**
enclosure for log(z_*/z0) is no larger than the exponent in (2).

The earlier sharp mass--second-moment normalizer uses different data. This
action-based bound does not improve its sharp variational constant and does
not assert that the compression/Fisher actions have been established.

## 2. Sign audit of the exact mass ODE

Use the canonical lifted equations
\[
(\partial_t+U\cdot\nabla_5)\eta+2A\eta=\nu\Delta_5\eta,
\qquad\operatorname{div}_5 U=2A.
\]
Assume enough regularity, integrability and decay for differentiation under
the integral and the indicated whole-space integrations by parts. Then
\[
\partial_t\eta^p+\operatorname{div}_5(U\eta^p)
=-2(p-1)A\eta^p+\nu\Delta_5(\eta^p)
 -\nu p(p-1)\eta^{p-2}|\nabla_5\eta|^2.
\]
The boundary fluxes vanish under the hypotheses of the existing hierarchy,
and \(\|\nabla\psi\|_2^2=(p^2/4)\int\eta^{p-2}|\nabla\eta|^2\). Hence
\[
Z_p'=2(p-1)m_pZ_p-\frac{4\nu(p-1)}p\|\nabla\psi\|_2^2,
\]
\[
\boxed{(\log Z_p)'=2(p-1)\left(m_p-\frac{2\nu}{p}I_p\right).}
\tag{3}
\]
Positive m_p means averaged radial compression because m_p=-<A>_p. It
increases the logarithmic normalizer; the nonnegative Fisher term decreases it.
This matches both the power-density hierarchy and NS-11-GOOD-START.

For the scalar implication, it suffices that Z_p>0 and log Z_p is absolutely
continuous, m_p and I_p are integrable, I_p>=0, and (3) holds almost everywhere.
Since I_p>=0, its integral on each prefix is at most the full-interval F.
Integrating (3), using (1), and then Z_p(s)>=z0 proves (2).

The estimate can exclude a first zero of a continuous Z_p if these same
bounds have separately been proved up to that first zero. The code does not
verify such a continuation argument or the PDE hypotheses behind (3).

## 3. Why endpoint compression is insufficient

An endpoint lower bound for integral_s^T m_p gives an endpoint normalizer
bound. It does **not** provide the all-prefix condition in (1).

For a scalar illustration, let s=0, T=1, p=2, nu=0 and Z_p(0)=1. Set
m_p=-2 on [0,1/2] and m_p=2 on [1/2,1]. Then
\[
\int_0^1m_p=0,\qquad
\min_{0\le t\le1}\int_0^t m_p=-1,
\qquad Z_p(1)=1,\qquad Z_p(1/2)=e^{-2}.
\]
The endpoint value hides an arbitrarily deep interim dip if the two rates
are multiplied by a common large factor. This is a scalar counterexample
to the input implication; it makes no PDE-realizability claim.

Some sufficient ways to obtain a legitimate C are:

- If integral_J (m_p)_-<=D, take C=-D.
- If m_p>=m_* almost everywhere, take C=min(0,m_*(T-s)).
- If a piecewise lower envelope for m_p is proved, integrate that envelope
  and take the minimum over all prefixes, including cell endpoints and any
  interior minima. Endpoint-only signed cell masses need additional control
  of adverse excursions within each cell.

These are conditional conversions, not new estimates for the actual flow.

## 4. Exact rational acceptance

Let
\[
E=2(p-1)(C-2\nu F/p),\qquad r=z_*/z0>0.
\]
The checker reuses `q5_good_start.log_interval` for arguments at least one.
For 0<r<1, if [l,u] encloses log(1/r), then [-u,-l] encloses log r.
The sign reversal is essential: the upper endpoint for log r is **-l**.
If U is this upper endpoint, acceptance is
\[
U\le E.
\tag{4}
\]
This proves log r<=E and therefore z_*<=z0 exp(E). Equality in (4) is
safe to accept. For example, the one-term lower bound log 2>=2/3 proves
3 log 2>=2 and hence 1/8<=exp(-2).

Failure of (4) can mean either that the floor is too large or that the
logarithm enclosure is too coarse. It is reported as an unaccepted proposal,
with `certified_normalizer_lower=None`. Increasing the permitted term count
can resolve an inconclusive proposal without changing its analytic inputs.
No floating-point exponential or logarithm participates in acceptance.

The API requires an explicit interval and names the compression input
`compression_prefix_integral_lower`. It rejects a positive prefix lower bound,
negative Fisher actions, nonpositive mass floors, reversed/empty intervals,
inexact numeric inputs, and unsupported logarithm parameters. Arithmetic cannot
detect an endpoint estimate incorrectly labeled as a prefix estimate. The
receipt therefore always keeps `same_trajectory_prefix_bounds_verified=false`.

## 5. Transfer to the powered-field curvature budget

Suppose, independently on the same J and same powered field,
\[
\int_J\|\Delta_5\psi(t)\|_2^2dt\le H_*.
\tag{5}
\]
Given an accepted z_*>0 from (4), nonnegativity gives
\[
\boxed{\int_J\frac{\|\Delta_5\psi(t)\|_2^2}{Z_p(t)}dt
\le H_*/z_*=:K.}
\tag{6}
\]
`normalized_powerfield_h2_budget` rejects an unaccepted floor before returning
K. It does not form a ratio of time integrals or insert another interval width.
For example, scalar positive functions Z(t)=1+t and H(t)=1 on [0,1] give
\[
\int_0^1H(t)/Z(t)dt=\log2>2/3
=\frac{\int_0^1H(t)dt}{\int_0^1Z(t)dt}.
\]
Thus pooling numerators and normalizers can underestimate the required budget.

Pass K to `powerfield_time_budget` with the same p and nu. Without an
independent lower bound on integral I_p^2, its valid curvature-debt bound is
\[
\int_J\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}dt
\le\frac{4\nu^2}{2p-1}\frac{(p+3)^2}{p^2}\frac{H_*}{z_*}.
\tag{7}
\]
The upper action F in (1) is **not** a lower bound for integral I_p or
integral I_p^2. In particular, F^2/(T-s) must not be used as a lower Fisher
subtraction in the centered POWERFIELD receiver.

The tests also compose the resulting variance budget with
`power_source_mass_inputs`, verifying that the denominator 4(2p-1) is applied
once. The receiver does not infer pressure or swirl budgets from (1) or (5).

## 6. Verification and remaining analytic obligations

Run from the canonical repository root:

~~~sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_q5_normalizer_action.py' -v
~~~

Seven tests passed in 0.004 seconds locally. They cover the directed logarithm
under inversion, precision refinement, p=365 signs and coefficients,
endpoint/prefix confusion, exact equality acceptance, the ratio-of-integrals
counterexample, the H2-to-curvature-to-source interface, mass scaling, time
reparameterization, invalid inputs, and false analytic-verification flags.
The examples are finite scalar checks rather than actual trajectory data.

Neither the all-prefix compression bound C, the normalized Fisher upper F,
nor H_* has been obtained for the canonical unforced IVP. A proof of F must
be independent of this proposed normalizer floor, or part of a separately
closed bootstrap; using the floor to assume F and then using F to assert the
floor would be circular. The initial observer/data identity, whole-space
regularity and integrations by parts, pressure/source budgets, and the final
scalar-to-PDE continuation implication remain required. No Navier--Stokes
blowup is proved.

## Pinned dependencies

- `Q5_POWER_DENSITY_FISHER_FLOW_JACOBIAN_HIERARCHY_20261206.md`, Git blob
  cbef9880e72f6671ac6be38eb98fc9330bbeb871: existing normalizer identity.
- `q5_good_start.py`, Git blob 64fcc73e03314d40a4c4d66e891ba2de76921096,
  merged through PR #1579: existing rational logarithm enclosure.
- `q5_powerfield_budget.py`, Git blob b21175acf8af6d4c24215e63a1a2484fc6fe5046,
  POWERFIELD merge PR #1586, commit 722e99dbe95991c3586bc8729f71b5b928ecc7b2.
- Canonical source tree:
  <https://github.com/MatthewUtzig/navier-stokes/tree/890e2779d652e12dea212bb2bdbec9208d32ba6e/research>.
