# NS-11-GOOD-START: averaged start-time Picone certificates from Fisher action

Date: 2026-12-07 UTC. Task coordinated with the master session.

Canonical base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33`.

Evidence: **R1 conditional scalar theorem** with an exact-rational verifier
and independent finite algebra tests. This does not supply a same-trajectory
Navier–Stokes bound or establish blow-up.

## 1. The endpoint gap addressed here

For a positive lifted swirl observer, the direct moment-growth variable is
`a=m-b`, where `m` is averaged compression and `b>=0` is the Fisher correction.
An integral bound on `b` does not bound its value at a specified starting time.
Consequently a lower bound on `m(s)` cannot simply be used as a lower bound
on `a(s)` in a Picone witness. A large, narrow Fisher pulse is an elementary
counterexample to that inference.

The result below averages a family of valid Picone witnesses over their
starting times. It needs only an integrated lower bound for compression and
an integrated upper bound for Fisher action on the initial window. It keeps
the remaining horizon and the location of adverse source terms explicitly.
It does not assert control at any preassigned starting time.

Dependencies at the base above are the signed Picone square-completion
method in `NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md` and the
normalization identity in
`Q5_POWER_DENSITY_FISHER_FLOW_JACOBIAN_HIERARCHY_20261206.md`.
The scalar theorem is proved independently below. The observer-alignment
proposal in canonical PR #1549, head
`21d26646189e904e114e4de2dbf0c26e436c49f2`, motivates the endpoint question;
that open draft is **not** treated as a validated PDE dependency.

## 2. Scalar theorem and hypotheses

Fix `T>0` and `0<delta<T`. Let

* `a` be real and absolutely continuous on `[0,T]`;
* `b>=0` and `F` be real integrable functions on `[0,T]`;
* `m=a+b`, defined almost everywhere; and
* the differential inequality hold almost everywhere:

\[
a'\ge a^2+2ba+F. \tag{1}
\]

Write `F_- = max(-F,0)`. Then finite continuation to `T` necessarily implies

\[
\boxed{
\int_0^\delta m(s)\,ds
\le \int_0^\delta b(s)\,ds
 +\log\frac{T}{T-\delta}
 +\int_0^T K_\delta(t)F_-(t)\,dt,
}\tag{2}
\]

where the nonnegative kernel is

\[
\boxed{
K_\delta(t)=
\begin{cases}
t(T-t)/T,&0\le t\le\delta,\\[2pt]
\delta(T-t)^2/[T(T-\delta)],&\delta\le t\le T.
\end{cases}}
\tag{3}
\]

The theorem does not require `a` or `m` to be positive. In particular, it
does not discard `2ba` on a negative-`a` set.

### Proof, including the sign issue

For a fixed start `s<T`, define

\[
\omega_s(t)=\exp\left(-2\int_s^t b(\tau)\,d\tau\right),\qquad
\psi_s(t)=\frac{T-t}{T-s}\quad(s\le t\le T).
\]

Both functions are absolutely continuous, `0<omega_s<=1`, and
`omega_s'=-2b omega_s` almost everywhere. Equation (1) gives

\[
(\omega_s a)'\ge\omega_s(a^2+F)
\]

regardless of the sign of `a`. Multiplying by `psi_s^2`, applying the
product rule, and completing the square yields

\[
(\omega_s a\psi_s^2)'
\ge\omega_s(a\psi_s+\psi_s')^2
 -\omega_s|\psi_s'|^2+\omega_s F\psi_s^2.
\]

The traces are `psi_s(s)=1`, `psi_s(T)=0`, and `omega_s(s)=1`.
Integrating and dropping the nonnegative square gives

\[
\begin{aligned}
a(s)
&\le \int_s^T\omega_s|\psi_s'|^2
       -\int_s^T\omega_s F\psi_s^2\\
&\le\frac1{T-s}
       +\int_s^T F_-(t)\frac{(T-t)^2}{(T-s)^2}\,dt.
\end{aligned}\tag{4}
\]

All products are integrable: `a` is bounded on the compact interval,
`b,F` are integrable, and `s<=delta<T` bounds the denominators uniformly.
Integrate (4) over `0<=s<=delta`. The kinetic integral is
`log(T/(T-delta))`. Tonelli's theorem applies to the nonnegative source
integrand, and its kernel is

\[
(T-t)^2\int_0^{\min(t,\delta)}\frac{ds}{(T-s)^2}
=(T-t)^2\left(\frac1{T-\min(t,\delta)}-\frac1T\right).
\]

This is (3). Finally `a=m-b` gives (2). The proof is a one-dimensional
integral identity and does not depend on a discretized ODE or PDE.

## 3. Usable bounds and the good-start conclusion

Suppose externally justified bounds on that same interval give

\[
\int_0^\delta m\ge L,\qquad
\int_0^\delta b\le B,\qquad
\int_{I_j}F_-\le D_j
\]

for a finite partition of `[0,T]` into source cells `I_j`. Here `B,D_j>=0`,
whereas `L` may have either sign. Define

\[
\kappa_j=\max_{t\in\overline I_j}K_\delta(t).
\]

It follows that

\[
\boxed{L>B+\log\frac{T}{T-\delta}+\sum_j\kappa_jD_j}
\tag{5}
\]

contradicts finite continuation under (1). Equivalently, before integration
there must be a set of positive measure of starting times at which (4)
would fail. Thus the criterion finds a good start through integrated
information; it makes no assertion about an individually prescribed start.

For a single total source cap `integral_0^T F_- <= D`, the exact kernel norm is

\[
\boxed{
\kappa=\max K_\delta=
\begin{cases}
\delta(T-\delta)/T,&\delta\le T/2,\\[2pt]
T/4,&\delta\ge T/2.
\end{cases}}
\tag{6}
\]

For a source cell, the maximum is the largest of the endpoint values, the
value at `delta` if included, and the value at `T/2` if that point lies in
the cell and in `[0,delta]`. These are rational numbers for rational inputs.

The coefficient (6), and likewise each cell coefficient, is sharp for
bounding `integral K_delta F_-` using only the respective nonnegative
mass cap: smooth nonnegative narrow bumps concentrating at a maximizing
point approach the coefficient. This is sharpness of a scalar source-envelope
step. It does not claim sharpness among solutions of (1), let alone among
Navier–Stokes trajectories.

The source budgets are integrated masses. There is no additional cell-width
factor. Positive source credit has been dropped in this theorem; an actual
signed source estimate can further improve a different receiver, but is not
silently used here.

## 4. Constant compression and a closed-form Fisher threshold

Assume `F>=0` and `m>=M>0` almost everywhere on `[0,delta]`. Then `L=M delta`
and no adverse-source term is needed. If these hypotheses are available as
far as the chosen start window and `MT>1`, the largest possible value of

\[
M\delta-\log\frac{T}{T-\delta},\qquad 0\le\delta<T,
\]

occurs at `delta=T-1/M`. Its value is

\[
\boxed{H(MT)=MT-1-\log(MT).}\tag{7}
\]

Therefore `integral_0^(T-1/M) b < H(MT)` rules out finite continuation under
these scalar hypotheses. If `MT<=1`, the supremum over start windows is zero
and this constant-compression criterion gives no positive Fisher allowance.

This is the exact optimum of the stated averaged-linear-witness expression.
It is not asserted to be the optimal continuation test over all witnesses,
all differential information, or all PDE constraints.

For comparison, selecting one start using only
`b(s)<=B/delta` and the uniform remaining-horizon bound gives the weaker
allowance `(sqrt(MT)-1)^2`. For `x=MT>1`, the improvement is

\[
H(x)-(\sqrt{x}-1)^2
=2(\sqrt{x}-1-\log\sqrt{x})>0.
\]

This comparison concerns the two specified scalar selection arguments.

### Two synthetic checks

1. `T=1`, `delta=1/2`, `M=2`, `B=1/4`, and `F>=0` yield
   `L=1 > 1/4+log 2`. The old uniform-start allowance
   `(sqrt 2-1)^2` is smaller than `1/4`, whereas the averaged criterion
   succeeds. These are hypothetical scalar bounds, not a measured solution.
2. Keep `T=1`, `delta=1/2`, `L=1`, use `B=1/8`, and suppose all adverse
   source mass, at most one, is confined to `[3/4,1]`. Its kernel cost is at
   most `1/16`, and (5) succeeds. Collapsing this to an unrestricted total
   source cap gives cost `1/4` and an inconclusive bound. The improvement
   comes from proved source location only; a supplied cell cap is never
   assumed to be true merely because it is accepted by the checker.

## 5. Conditional Q5 interface and what remains missing

For a smooth positive-swirl axisymmetric solution with regular-axis extension,
sufficient decay, and justified whole-space differentiation and integrations
by parts, set

\[
\eta=u^\theta/r>0,\quad
Z_p=\int_{\mathbb R^5}\eta^p>0,\quad
m_p=-\langle u^r/r\rangle_p,\quad
Q_p=\frac{\int|\nabla(\eta^{p/2})|^2}{Z_p},\quad
b_p=\frac{2\nu}{p}Q_p\ge0.
\]

The existing moment identity gives

\[
a_p=\frac{(\log Z_p)'}{2(p-1)}=m_p-b_p,\qquad p>1.
\]

To apply the theorem, one must separately establish the **full** same-trajectory
source inequality `a_p' >= a_p^2+2b_p a_p+F`, with all pressure, transport,
viscous and observer-conversion terms retained. One must also establish its
regularity/integrability hypotheses and the bounds `L,B,D_j` on one common
interval. The simple adapter `fisher_action_upper(p,nu,q)` only converts a
proved `integral Q_p<=q` into `B=2nu q/p`.

The theorem does not identify the canonical initial data, validate the draft
same-IVP scaling receipts, or extend a short first-passage budget to a longer
horizon. In particular:

* `B` must bound the initial window `[0,delta]` used here; a disjoint later
  first-passage interval is insufficient.
* The `D_j` must cover the entire remaining horizon `[0,T]` of every witness.
* A lower bound on `m_p` at one time gives no `L` without a persistence or
  integrated-compression estimate.
* Finite-energy continuation must imply the displayed weighted quantities
  stay in the assumed classes before a scalar contradiction becomes a PDE
  breakdown argument.

The contribution removes a pointwise-Fisher input requirement **conditional
on stronger time-integrated information being proved**. It does not obtain
that time-integrated information or close the unforced 3D blow-up problem.

## 6. Rational logarithm certification

The checker accepts exact rational inputs and never uses a floating-point
logarithm for acceptance. For `x>=1`, write `x=2^k y` with `1<=y<2`. For
`v` equal to `y` or `2`, put `z=(v-1)/(v+1)`, so `0<=z<=1/3`. Integrating
the geometric series for `2/(1-z^2)` gives

\[
\log v=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+R_N,
\quad
0\le R_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]

Both endpoints are rational. Adding `k` times the enclosure for `log 2`
to the enclosure for `log y` gives directed bounds for `log x`. The receipt
subtracts the **upper** bound in (5), so a strictly positive reported margin
is a valid sufficient scalar certificate. An inconclusive receipt is not
a continuation proof.

Limits are 4,096 source cells, 4,096 bits in each rational API input, and
1–128 logarithm-series terms. Existing rational-string parsing is bounded
to 512 characters. Default series length is 12; range reduction avoids slow
convergence when `delta` approaches `T`. Exact-integer cost still depends on
operand size. No measured bottleneck warrants a native rewrite.

## 7. Reproduction and evidence limits

From the repository root:

```sh
python3 -B research/test_q5_good_start.py -v
python3 -B -OO research/test_q5_good_start.py -v
python3 -B research/q5_good_start.py
```

The independent source-kernel tests compare the piecewise kernel integral
against a separately expanded nested integral for seven monomial source
shapes and multiple rational horizons/windows. Further checks cover exact
kernel maximizers, endpoint/cell behavior, rational-log range reduction and
enclosures, adversarial input, finite-trajectory counterchecks, strict and
inconclusive synthetic receipts, and observer-explicit Fisher conversion.
They validate the stated finite arithmetic and implementation; the proof
in Sections 2–4 carries the continuum scalar argument.

Validation in the isolated task checkout: all 10 tests passed in normal
Python and in `-OO` mode, including all 63 independent nested-integral
cases; each suite completed in about 0.03 seconds. The demo reports exact
lower margins `39166/688905` for the nonnegative-source example and
`1315561/11022480` for the localized-source example, using four series terms.
The collapsed source bound is inconclusive, with margin `-375577/5511240`.
`git diff --check` passed. These timings are local finite-checker timings,
not a fleet benchmark or evidence of a PDE simulation.

All receipts keep `same_trajectory_bounds_verified=false` and
`navier_stokes_blowup_proved=false`, including successful scalar certificates.

### Background reference

Riccati/Picone square completion is established methodology, not a new
claim here. See the continuous-equation discussion in Section 1 of
O. Došlý, *Oscillation Theory of Linear Difference Equations*,
Archivum Mathematicum 36 (2000), 329–342,
[original article](https://dml.cz/bitstream/handle/10338.dmlcz/107749/ArchMathRetro_036-2000-5_2.pdf).
The precise start-time averaging kernel and bounds used above are derived
in full and do not rely on an unstated theorem from that reference.
