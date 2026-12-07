# NS-11 — Center the quartic viscous debt and absorb it with strain variance

**Task:** NS-11-CENTERED-CURVATURE-20261207

**Date:** 2026-12-07 UTC

**Base:** `33eaea687eddeae99d4c7a4acc0fb9e6c21a0a91`, MatthewUtzig/navier-stokes

**Evidence:** R1 spatial identity and conditional PDE receiver; independent
algebra review. No actual trajectory bounds or blow-up theorem are supplied.

**Concurrent integration:** `NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md`
independently reached the same whole-viscosity identity while this task was
under review. Its centered variance is exactly `Var(B)=nu^2 H` in the
notation here. This note preserves the direct division-free proof, explicit
boundary assumptions, and the piecewise pointwise-envelope adapter to the
constructive signed Picone checker; the companion supplies an integrated
source-budget adapter. These are equivalent spatial estimates, not two
independent advances toward PDE closure.

## 1. Correction and result

The quartic coefficient `alpha=A+m`, with `m=-<A>_4`, is centered:
`<alpha>_4=0`. Therefore the proposed global positive barrier
`A+m>=a_0>0` in NS-11-S5 cannot hold on the full quartic-weight support
when `Z>0`. This is an empty hypothesis, rather than a difficult estimate
still waiting to be proved. Its pointwise completed-square formula remains
correct wherever `A+m>0`.

An integrated identity avoids that hypothesis. Define

\[
I=\frac1Z\int\eta^2|\nabla\eta|^2,\qquad
W=12|\nabla\eta|^2+8\eta\Delta_5\eta+12I\eta^2,\qquad
H=\frac1Z\int W^2.
\tag{1}
\]

Then the full quartic viscous term satisfies

\[
\mathcal V=-\frac\nu Z\int(A+m)\eta^2W,\qquad
\int\eta^2W=0.
\tag{2}
\]

Consequently its combination with the favorable strain variance obeys

\[
\boxed{7\operatorname{Var}_4(A)+\mathcal V\ge-\frac{\nu^2}{28}H.}
\tag{3}
\]

The constant `1/28` is sharp in the unrestricted spatial weighted-function
class described below. The estimate removes the need for a separate
weighted `grad A` bound from this receiver. The new quantity `H` contains
second derivatives of the swirl variable and still needs a same-trajectory
bound. It is defined without division by `eta`, so zeros and sign changes
of `eta` create no undefined score terms.

## 2. Hypotheses and normalization

For the spatial statement, work on `R^5` with ordinary Lebesgue measure.
For axisymmetric lifted functions this is equivalently
`dmu_5=2*pi^2*r^3 dr dz`. A sufficient class for every integration below is
real `eta` in the Schwartz class, not identically zero, and real `A` in
`C^1` with `A` and its first derivatives of at most polynomial growth.
Let `nu>=0`. Define

\[
Z=\int\eta^4>0,\quad
\langle B\rangle_4=Z^{-1}\int B\eta^4,\quad
m=-\langle A\rangle_4,\quad
\alpha=A+m,\quad
\sigma^2=\langle\alpha^2\rangle_4.
\tag{4}
\]

The argument also applies to weaker spatial classes if all displayed
integrals converge absolutely, `W` belongs to `L^2`, and the two boundary
fluxes used in integration by parts vanish:

\[
\lim_{R\to\infty}\int_{\partial B_R}\eta^3\partial_n\eta=0,
\qquad
\lim_{R\to\infty}\int_{\partial B_R}\alpha\eta^3\partial_n\eta=0.
\tag{5}
\]

For the PDE application, assume an actual smooth lifted
axisymmetric-with-swirl solution with fixed positive viscosity satisfies

\[
D_t\eta+2A\eta=\nu\Delta_5\eta,\qquad
D_tA=-A^2+\eta^2-\Pi+\nu\Delta_5A,\qquad
\operatorname{div}_5U=2A.
\tag{6}
\]

Require the same spatial integrability and flux conditions at each time
under consideration, positivity of `Z`, the time regularity needed to
differentiate the quartic moments, and finiteness of the pressure/swirl
average. The starting quartic identity additionally requires absolute
convergence of its transport and diffusion integrals and vanishing limits
of the boundary fluxes `integral_(partial B_R) (U dot n) eta^4`,
`integral_(partial B_R) (U dot n) A eta^4`, and
`integral_(partial B_R) eta^4 partial_n A` as `R` tends to infinity.
These conditions are separate from the two spatial fluxes in (5).
The source-pinned quartic calculation [1] then gives

\[
m'=m^2+7\sigma^2+P+\mathcal V,\qquad
P=\langle\Pi-\eta^2\rangle_4,
\tag{7}
\]

where

\[
\mathcal V=\frac\nu Z\int
\left(8\eta^3\nabla A\cdot\nabla\eta
+12\alpha\eta^2|\nabla\eta|^2\right).
\tag{8}
\]

These decay and moment hypotheses do not follow merely from finite
kinetic energy. They are explicit obligations of a PDE application.

## 3. Why the positive centered barrier is impossible

Equation (4) gives

\[
\int\alpha\eta^4=\int A\eta^4+mZ=0.
\tag{9}
\]

If `alpha>=a_0>0` almost everywhere with respect to the probability measure
`eta^4 dx/Z`, integrating would give `0>=a_0`, a contradiction. If only
`alpha>=0` is assumed, (9) forces `alpha=0` almost everywhere for that
measure. In particular, a nonzero weighted variance requires both positive
and negative centered strain on sets of positive quartic weight.

NS-11-S5's local identity
`Q_alpha=12 alpha|Y+X/(3 alpha)|^2-4|X|^2/(3 alpha)` is still valid on
the positive-alpha set. Applying it on only that set would require a
separate estimate for its complement. It cannot provide the proposed
global receiver by postulating a strictly positive centered coefficient.

## 4. Centered integration by parts and exact square

Since `grad alpha=grad A` at a fixed time, integration by parts in the
first term of (8) yields

\[
\begin{aligned}
\frac Z\nu\mathcal V
&=-8\int\alpha\left(3\eta^2|\nabla\eta|^2+
                              \eta^3\Delta_5\eta\right)
  +12\int\alpha\eta^2|\nabla\eta|^2\\
&=-\int\alpha\eta^2
                  \left(12|\nabla\eta|^2+8\eta\Delta_5\eta\right).
\end{aligned}
\tag{10}
\]

For `nu=0`, use the multiplied identity `V=-(nu/Z)...`, which remains
valid without division by zero. The separate integration by parts

\[
\int\eta^3\Delta_5\eta=-3\int\eta^2|\nabla\eta|^2=-3IZ
\tag{11}
\]

shows that

\[
\int\eta^2W=12IZ-24IZ+12IZ=0.
\tag{12}
\]

Adding `12I eta^2` inside (10) changes nothing because of (9), proving
(2). This centering minimizes the squared remainder among additions
`12|grad eta|^2+8 eta Delta eta+c eta^2`: differentiating that quadratic
in `c` gives the unique minimum at `c=12I`, since `Z>0`.

For every real `theta>0`, completing the square gives the exact identity

\[
\boxed{
7\sigma^2+\mathcal V
=(7-\theta)\sigma^2
+\frac1{\theta Z}\int
       \left(\theta\alpha\eta^2-\frac\nu2W\right)^2
-\frac{\nu^2}{4\theta}H.
}
\tag{13}
\]

Taking `theta=7` proves (3). The formula uses only polynomial expressions
in the fields and their derivatives. At a zero of `eta`, both sides and
the squared remainder remain defined; no `grad log eta` hypothesis is
needed. A lower variance bound can also be retained when `0<theta<=7`.

## 5. Exact Gaussian equality case

To check the constant, take the spatial model

\[
\eta(x)=e^{-|x|^2/2},\qquad
A(x)=c\left(|x|^2-\frac54\right),\qquad x\in\mathbb R^5.
\tag{14}
\]

The normalized quartic density is proportional to `exp(-2|x|^2)`.
Its coordinate second and fourth moments are `1/4` and `3/16`; therefore

\[
\langle |x|^2\rangle_4=\frac54,\qquad
\operatorname{Var}_4(|x|^2)=\frac58.
\]

Here `m=0`, `I=5/4`, `Delta_5 eta=(|x|^2-5)eta`, and

\[
W=20\left(|x|^2-\frac54\right)\eta^2,\quad
H=250,\quad
\sigma^2=\frac58c^2,\quad
\mathcal V=-\frac{25}{2}\nu c.
\tag{15}
\]

Thus

\[
7\sigma^2+\mathcal V
=\frac{35}{8}\left(c-\frac{10\nu}{7}\right)^2
-\frac{125\nu^2}{14}.
\tag{16}
\]

At `c=10nu/7` this equals `-nu^2*H/28`. The value `1/28` cannot be
decreased in the spatial class of Section 2. The equality field `A` has
polynomial growth and has not been realized as the strain of a smooth
finite-energy Navier–Stokes solution. This is sharpness of a spatial
functional estimate, not an admissible initial datum or a blow-up example.

Constant `A` gives `alpha=0`, so `sigma=V=0`; the lower bound can then
be strict. At zero viscosity all viscous terms vanish. Rescaling
`eta` by any nonzero constant leaves `I`, `H` and `V` unchanged because
the normalizer scales by its fourth power.

Under physical Navier–Stokes scaling `u_lambda(x,t)=lambda*u(lambda*x,lambda^2*t)`,
both `A` and `eta` scale with degree two. The five-dimensional normalizer
has degree three, `I` has degree two, `W` degree six, and `H` degree four.
The debt `nu^2 H/28` therefore has the same degree as `m^2` and `m'`.
This consistency does not provide an upper bound for `H`.

## 6. Conditional source envelopes and Picone interface

Combining (7) and (13) gives, on the same trajectory,

\[
m'\ge m^2+P+(7-\theta)\sigma^2-\frac{\nu^2}{4\theta}H,
\qquad 0<\theta\le7.
\tag{17}
\]

Suppose a cell has proved bounds `P>=P_i`, `H<=H_i`, and
`sigma^2>=S_i>=0`, with `H_i>=0`. The source lower envelope is then

\[
f_i=P_i+(7-\theta)S_i-\frac{\nu^2}{4\theta}H_i.
\tag{18}
\]

All three bounds must use the same observable, solution, time coordinate,
normalizer and cell. An unverified sample maximum of `H` is not a cellwise
upper bound. For `theta=7`, the variance lower bound is unnecessary.

`research/q5_centered_curvature.py` evaluates (18) with exact rational
inputs and passes the resulting signed sources to the independently
replayed Picone receiver [4], with quadratic coefficient one. The code
rejects negative moment bounds, negative viscosity, floats and `theta`
outside `(0,7]`. The zero-viscosity input is accepted only as an algebraic
limiting case. It checks no PDE data or source-enclosure proof.

As a synthetic arithmetic control, `nu=1`, `P>=4`, `H<=28`, `theta=7`
give `f>=3`. On a unit interval, the linear witness has cost
`1-3/3=0`, so the hypothetical initial bound `m(0)>=1/2` has strict
scalar margin `1/2`. No actual solution satisfying those bounds has been
constructed. Every report keeps all source-verification and blow-up flags
false, even when the scalar margin is positive.

The remaining dynamical target is now explicit: a lower pressure/swirl
bound and an upper bound for the centered swirl-curvature functional `H`
on one actual solution. The transfer to PDE breakdown additionally needs
smooth admissible initial data and proof that `m` and its positive
normalizer remain finite and well-defined under the assumed PDE
continuation. These implications are still open in this contribution.

## 7. Validation and source pins

Commands from the repository root:

```sh
python3 -B -m unittest research.test_q5_centered_curvature -v
python3 -B -O -m unittest research.test_q5_centered_curvature -q
python3 -B -OO -m unittest research.test_q5_centered_curvature -q
python3 -B -m unittest research.test_signed_picone_escape -q
python3 -B research/q5_centered_curvature.py
git diff --check
```

Nine targeted tests pass. An independent polynomial integrator compares
the original gradient terms, centered expression and exact square for
two boundary-vanishing swirl polynomials (one with an interior zero), two
strain polynomials, three viscosities and three positive square weights.
The tests also check Gaussian equality, constant strain, amplitude and
physical scaling, conservative envelope directions, strict input
rejection and absence of PDE promotion. The 14 Picone tests pass
unchanged. These checks support arithmetic consistency; they do not
prove any source bound on a Navier–Stokes trajectory.

The parent and an independent mathematical agent checked the integration
signs, centering and Gaussian equality. The standard-library checks take
less than one second. No fleet compute, cross-node transfer or native
port is required for this task.

1. `research/Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md`,
   at the stated base, blob `22e028e729e1199ef965c67bfa94e0946dad381b`:
   the starting quartic identity and its lifted PDE hypotheses.
2. `research/NS-11-S5_QUARTIC_VISCOUS_COVARIANCE_POINTWISE_OBSTRUCTION_20261207.md`,
   pre-correction blob `03befb02d0d78e732fe6f6ce53547ee4c52efb17`;
   PR #1504 inspected head `22978c7519cfbbbcfb8de0b68d21ec1263f8d371`,
   merged at `7ff7db8d90680028458d58414adeb97ca882bf84`.
   Its pointwise algebra is valid; this task corrects the impossible
   global centered-barrier interpretation in Section 5.
3. PR #1507, inspected head `027fc83270673018f66ae80eb8566f0fd7fbf20c`:
   its material-pressure rewrite is sign-correct but is not a dependency
   of the present combined-term integration by parts.
4. `research/signed_picone_escape.py`, blob
   `5e95c387723fe33a575f708e43cbd5abed5bc046`, merged via PR #1525 at
   `0ca38bd0832e47ddfa20a4fb066aacc6968ee72d`: exact scalar witness receiver.
