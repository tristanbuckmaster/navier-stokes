# NS-11-CURVATURE-ACTION: a swirl-gradient energy budget for curvature

Date: 2026-12-07 UTC. Base: `6ebd7ba84f6f5b6ba598aa5a7943551c30118944`.
Master-coordinated task. Evidence: R1 conditional same-trajectory estimate
and exact arithmetic checks. No numerical PDE budget or blow-up is supplied.

## 1. Distinct scope and existing results used

The merged physical-enstrophy bridge and weighted-enstrophy receiver already
turn total physical enstrophy/stretching data into a curvature budget. This
note uses the **swirl component's own gradient balance** instead, with
explicit bounds on lifted strain and the gradient of radial strain. It
also retains the favorable squared curvature mean. This supplies a second
set of actual-trajectory inputs when full vorticity stretching is unavailable;
neither bound is asserted to dominate the other.

The spatial constant is taken from
`NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`, introduced at
`60548bfb6f9e42f1d2274ea91698da28b4687508`. The general weighted energy
method is already present in `NS-11_WEIGHTED_ENSTROPHY_PICONE_20261207.md`,
merged at `319a4557811a26de448ce4c911d95bbebf6beda0`. No new claim is made
for that method. The swirl energy identity used below is independently
derived here and also appears in the reviewed CONTINUATION source
`c749d77d22252b49b374e3250595a7a5b9418d18`.

## 2. Domain, same-trajectory assumptions, and spatial coefficient

Use a classical axisymmetric solution of unforced incompressible NS on R3,
`nu>0`, over a finite cell `[s,t]`, with the regular-axis lift

\[
\eta=u^\theta/r,\quad A=u^r/r,\quad
\eta_t+U\cdot\nabla_5\eta=\nu\Delta_5\eta-2A\eta,
\qquad\operatorname{div}_5U=2A.
\]

Assume the energy and quartic observer identities are justified, including
the finite displayed integrals and vanishing boundary fluxes. The H5/C1H3
regular-continuation class in CONTINUATION is one sufficient class. Require
independently verified numerical bounds, valid **throughout this cell**,

\[
Z_4=\int\eta^4\ge z>0,\qquad\|\eta\|_\infty\le M.
\]

All norms and integrals below use full R5 measure unless one common
constant multiple of that measure is explicitly used for every spatial
integral. Set

\[
E=\|\eta\|_2^2,\quad D=\|\nabla_5\eta\|_2^2,\quad
H_2=\|\Delta_5\eta\|_2^2,\quad
Q_4=\frac{\|\nabla_5(\eta^2)\|_2^2}{Z_4},
\]

\[
\alpha=\|A\|_\infty,\quad\beta=\|\nabla_5A\|_\infty,\quad
L=\|\operatorname{sym}\nabla_5U\|_{\mathrm{op},\infty}.
\]

The variance uses `B=-nu C_eta/eta^2` in the quartic measure,
`C_eta=8eta Delta eta+12|grad eta|^2`. Set B to any finite value on
`{eta=0}`. As in the merged sign-changing extension at
`e97d8f1b0d90bb6dbe8d1121e718ef27ed6b9752`, regular zeros have Lebesgue
measure zero and the remaining zeros have `grad eta=0`; thus C_eta=0
almost everywhere on this set. With C_eta in L2, the weighted second
moment of B is exactly `nu^2 int C_eta^2/Z4`. The sufficient continuation
class supplies this integrability. No positivity assumption on eta is used.
Write the already-divided scalar curvature debt as
`C=Var4(B)/28>=0`.

The merged Hessian identity and its norm estimate are

\[
\int C_\eta^2=64\int\eta^2|D^2\eta|^2+80\int|\nabla\eta|^4
\le784\|\eta\|_\infty^2H_2.
\]

Here `||D2 eta||2=||Delta eta||2` is a full-space identity; the gradient
estimate `int|grad eta|^4<=9||eta||infinity^2||D2 eta||2^2` gives
`64+80*9=784`. Moreover
`<B>4=12nu int eta^2|grad eta|^2/Z4=3nu Q4`. Consequently the **retained-mean**
version of the spatial receiver is

\[
\boxed{\mathcal C
\le\frac{28\nu^2M^2}{z}H_2-\frac{9\nu^2}{28}Q_4^2.}\tag{1}
\]

The coefficient 28 is explicit, not asserted optimal. Increasing M or
decreasing z weakens this bound. An upper Fisher bound cannot be used in
the favorable subtraction.

## 3. Actual swirl-gradient energy balance

Differentiate D using the lifted scalar equation. Integration by parts
gives

\[
\begin{aligned}
D'={}&-2\nu H_2
-2\int\nabla\eta\cdot\operatorname{sym}(\nabla U)\nabla\eta\\
&-2\int A|\nabla\eta|^2
-4\int\eta\nabla A\cdot\nabla\eta.
\end{aligned}\tag{2}
\]

In particular the drift divergence contributes `+2int A|grad eta|^2`,
which combines with the reaction's `-4int A|grad eta|^2`. Bounding the last
three terms in (2), without a sign assumption on A, proves

\[
\boxed{D'+2\nu H_2\le2(L+\alpha)D+4\beta\sqrt{ED}.}\tag{3}
\]

Suppose actual enclosures give

\[
D(s)\le D_0,\quad D(t)\ge D_1\ge0,\quad
\int_s^t(L+\alpha)D\le J,\quad
\int_s^t\beta\sqrt{ED}\le K,\qquad J,K\ge0.
\]

Then

\[
2\nu\int_s^t H_2\le\mathcal B:=D_0-D_1+2J+4K.\tag{4}
\]

The terminal quantity is a **lower** gradient-energy bound because it is
subtracted. Setting `D1=0` is safe when no positive lower bound is known.
All supplied quantities must refer to the same trajectory and cell; node
samples alone do not bound the two work integrals.

Combining (1) and (4), and writing `h=t-s>0`, gives

\[
\boxed{\int_s^t\mathcal C
\le\frac{14\nu M^2}{z}\mathcal B
-\frac{9\nu^2}{28}\int_s^tQ_4^2
\le\frac{14\nu M^2}{z}\mathcal B
-\frac{9\nu^2F^2}{28h},}\tag{5}
\]

where `0<=F<=int_s^t Q4` is an independently justified **lower** action
bound. The last inequality uses Cauchy–Schwarz
`int Q4^2 >= (int Q4)^2/h >= F^2/h`. The safe default is F=0.

This replaces the time-integrated second-derivative input by a gradient
endpoint balance and two lower-order coefficient work integrals. Those
work integrals are still additional PDE inputs. A short cell need not make
the coarse bound small: if terminal gradient energy is discarded, the
remaining D0 term records an available dissipation burst.

For the lifted scalar heat equation (`U=A=0`), the endpoint energy identity
is exact with J=K=0 and exact D0,D1. This is a check of the scalar balance,
not an assertion that a pure-swirl NS trajectory remains pure swirl.
Equality in the final Cauchy--Schwarz step requires Q4 to be constant
almost everywhere in the cell and F to be its exact action. The spatial
norm and coefficient estimates need not be sharp. Under the stated
nonzero finite-L2 full-space hypotheses, a zero energy budget would force
Delta eta=0 almost everywhere in space and time, hence eta=0, contradicting
z>0. The adapter checks only necessary scalar consistency and does not
verify this PDE premise. The estimate loses numerical control as z
decreases to zero; no inviscid-limit assertion is made.

## 4. Connection to existing weighted receivers

For any nonnegative absolutely continuous temporal weight w for which the
displayed products are integrable, the same calculation gives

\[
2\nu\int_s^t wH_2\le
w(s)D(s)-w(t)D(t)
+\int_s^t[w'+2w(L+\alpha)]D+4\int_s^t w\beta\sqrt{ED}.
\tag{6}
\]

Multiplying the right side by `14nu M^2/z`, and subtracting
`(9nu^2/28)int w Q4^2`, gives the corresponding weighted curvature bound.
For the moment-ceiling kernel K_delta on its full horizon `[s,t]=[0,T]`,
both endpoint terms vanish. On a proper source cell the endpoint terms
must be retained, or canceled consistently when the exact weighted
identities are summed over adjacent cells. A negative contribution from
w'D requires a valid lower D bound; it cannot be assigned an upper D bound
in a favorable subtraction.

This is an application of the existing weighted energy method. More
explicitly, set

\[
o_\eta=D/2,\quad d_\eta=H_2,\quad
\sigma_\eta=-\int\nabla\eta\cdot\operatorname{sym}(\nabla U)\nabla\eta
-\int A|\nabla\eta|^2-2\int\eta\nabla A\cdot\nabla\eta.
\]

Then `o_eta'=sigma_eta-nu d_eta` exactly, so the abstract weighted-enstrophy
theorem applies if one has its signed source and full-cell envelopes.
These are swirl-gradient data, not the total physical enstrophy/stretching
data. Existing receipts labelled as physical enstrophy must not be used to
mislabel this alternative normalization.

## 5. Inputs available from other same-solution estimates

The scalar maximum principle for the lifted swirl equation, applied to both
signs of eta, gives

\[
\|\eta(\tau)\|_\infty
\le\|\eta(s)\|_\infty
\exp\left(2\int_s^\tau\|A_-(r)\|_\infty dr\right).
\]

Using alpha in place of `||A_-||infinity` is safe. Also the exact lift
identity and physical energy inequality give
`E(t)=pi||u_theta e_theta||2^2<=pi||u(s)||2^2`. Neither statement supplies
the derivative-of-strain work K. CONTINUATION proves qualitative positivity
of Z4 under regular extension, but a numerical z for (5) requires a
quantitative lower-normalizer estimate, such as a validated raw-action
receiver. Its premises must not themselves assume the same unproved z.

The pressure/swirl source is entirely separate. The curvature-action
bound must be combined with pressure information, moment growth or initial
compression, and a valid Picone horizon before it can give a contradiction.

## 6. Exact adapter and validation

`swirl_gradient_action_upper` is added to the existing
`q5_curvature_hessian.py`; no new receiver package is introduced. It computes
(4)–(5) in exact rational arithmetic and returns both the already-divided
debt action and `28` times that value as the variance action required by
the moment-ceiling adapter. The factor of 28 must not be applied twice.
Negative B or a negative final variance cap signals inconsistent supplied
hypotheses and is rejected, not silently clamped to zero. All PDE validation
and blow-up flags remain false.

The implementation allows full R5 measure or a common angular-reduced
measure: E,D,Z4 and both work integrals must all use the **same** constant
normalization. The normalized Q4 and F are invariant under that common
measure change. Mixing physical 3D values with lifted 5D values without the
proved factors is invalid.

```sh
python3 -B research/test_q5_curvature_hessian.py -v
python3 -B -OO research/test_q5_curvature_hessian.py -v
```

All 10 tests pass in both normal and optimized Python. Tests check the
action via three independently integrated polynomial energy
histories, signed weighted endpoint bookkeeping, every bound direction,
retained-mean subtraction, common-measure and NS scaling, existing Hessian
regressions and rejection of contradictory inputs. These are arithmetic
controls, not source enclosures for an NS trajectory.
