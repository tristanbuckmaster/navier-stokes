# NS-11-CURVATURE-P: general-power viscous debt and the actual Q5 input boundary

Date: 2026-12-07 UTC. Task: NS-11-CURVATURE-P.  
Source base: c22d28b5a2519688c454af2e13a18ba1ff8c3d10.  
Publication base: 541bab4680581129a67bb24e60c4e6c6b6a98202.  
Evidence: R1 conditional analytic theorem; R2 independent exact moment checks.  
No actual trajectory budget or Navier–Stokes blow-up is established.

## 1. Why the observer power must be explicit

The canonical quartic calculation [1] uses density proportional to eta^4.
The recovered X48 launch package [4] instead uses eta^365 and explicitly
marks its seed identity unreconciled with current canonical main.
An initial expectation, pressure average, or curvature variance for one
observer cannot be passed to the other without a proved conversion.

This note derives the whole-viscosity estimate directly from the canonical
lifted equations, for every real p>=2 with positive eta. Its coefficients are:

| Observer | Strain variance | Mixed gradient | Gradient covariance | Curvature variance debt |
| --- | ---: | ---: | ---: | ---: |
| p=4 | 7 | 8 | 12 | Var_4(B_4)/28 |
| p=365 | 729 | 730 | 132860 | Var_365(B_365)/2916 |

The table describes different weighted expectations, not merely different
constants multiplying one fixed variance.

## 2. General-power theorem derived from the lifted PDE

Let eta=u^theta/r>0, A=u^r/r, Pi=(partial_r pressure)/r, and let U be the
five-dimensional meridional lift. Assume a smooth, axis-regular, sufficiently
decaying solution on the time interval in question, with
\[
D_t\eta+2A\eta=\nu\Delta_5\eta,\qquad
D_t A=-A^2+\eta^2-\Pi+\nu\Delta_5 A,\qquad
\operatorname{div}_5 U=2A,\qquad \nu>0.
\tag{1}
\]
Use the full measure dY=2pi^2 r^3 dr dz. All displayed integrals,
differentiations under integrals, and boundary integrations by parts must
be justified on the same solution. These equations and sign conventions
come from the canonical quotient identity [2] and quartic moment note [1];
the stale fork's p-general claim is not assumed in this derivation.

For real p>=2 set
\[
Z_p=\int\eta^p>0,\quad
\langle h\rangle_p=Z_p^{-1}\int h\eta^p,\quad
N_p=\int A\eta^p,\quad m_p=-N_p/Z_p,\quad
H=|\nabla\eta|^2/\eta^2.
\]
In addition to the preceding regularity assume A belongs to weighted L2 and
\[
\int\eta^{p-4}C_p^2<\infty,\qquad
C_p=2p\eta\Delta_5\eta+p(p-1)|\nabla_5\eta|^2.
\tag{2}
\]
Positivity of eta makes the real powers and quotients unambiguous; no
zero-set extension is asserted here. The p=4 predecessor separately treats
sign-changing eta.

Differentiating and using the divergence in (1) gives
\[
Z_p'=-2(p-1)N_p-p(p-1)\nu\int\eta^{p-2}|\nabla\eta|^2,
\tag{3}
\]
\[
\begin{aligned}
N_p'={}&-(2p-1)\int A^2\eta^p+\int(\eta^2-\Pi)\eta^p\\
&-2p\nu\int\eta^{p-1}\nabla A\cdot\nabla\eta
-p(p-1)\nu\int A\eta^{p-2}|\nabla\eta|^2.
\end{aligned}
\tag{4}
\]
There are two equal gradient cross terms in (4): one from Delta A and one
from the diffusion in eta^p. Omitting either changes the final debt.

The quotient rule then gives the exact identity
\[
m_p'=m_p^2+(2p-1)\operatorname{Var}_p(A)
 +P_p+2p\nu X_p+p(p-1)\nu\operatorname{Cov}_p(A,H),
\tag{5}
\]
where
\[
P_p=\langle\Pi-\eta^2\rangle_p,\qquad
X_p=\langle\nabla A\cdot\nabla\eta/\eta\rangle_p.
\]
In particular, the coefficient of m_p^2 remains one.

Let A_c=A+m_p and define
\[
B_p=-\nu\frac{C_p}{\eta^2}
=-\nu\left(2p\,\frac{\Delta_5\eta}{\eta}
           +p(p-1)\frac{|\nabla_5\eta|^2}{\eta^2}\right).
\tag{6}
\]
Integration by parts with grad A_c=grad A gives
\[
2p\nu X_p
=-2p\nu\left\langle A_c
  \left(\frac{\Delta\eta}{\eta}+(p-1)H\right)\right\rangle_p.
\]
Adding the last term of (5) leaves precisely Cov_p(A,B_p).
Writing k=2p-1>0 and B_c=B_p-<B_p>_p,
\[
k\operatorname{Var}_p(A)+\operatorname{Cov}_p(A,B_p)
=k\left\langle\left(A_c+\frac{B_c}{2k}\right)^2\right\rangle_p
-\frac{\operatorname{Var}_p(B_p)}{4k}.
\tag{7}
\]
Therefore
\[
\boxed{m_p'\ge m_p^2+P_p-
 \frac{\operatorname{Var}_p(B_p)}{4(2p-1)}.}
\tag{8}
\]
The constant is sharp over weighted algebraic data, with equality when
A_c=-B_c/(2k). No PDE realization of this equality is asserted.

## 3. Spatial moments and integrated source inputs

Writing
\[
I_p=\int\eta^{p-2}|\nabla\eta|^2,\qquad
J_p=\int\eta^{p-4}C_p^2,
\]
one more integration by parts yields
\[
\langle B_p\rangle_p=p(p-1)\nu I_p/Z_p,
\qquad
\operatorname{Var}_p(B_p)
=\nu^2J_p/Z_p-\left(p(p-1)\nu I_p/Z_p\right)^2.
\tag{9}
\]
This expression avoids explicit division by eta in the local C_p formula,
but eta^(p-4) can itself be singular near zero for p<4. The positivity and
integrability assumptions cannot be discarded. Approximate integration
requires directed enclosures; nonnegative subtraction of rounded numbers
does not constitute a variance certificate.

Let f_p=P_p-Var_p(B_p)/[4(2p-1)]. If simultaneous same-observer estimates give
on a cell
\[
\int P_p\ge s,\qquad \int(P_p)_-\le n,\qquad
\int\operatorname{Var}_p(B_p)\le v,
\]
then
\[
\boxed{\int f_p\ge s-\frac{v}{4(2p-1)},\qquad
\int(f_p)_-\le n+\frac{v}{4(2p-1)}.}
\tag{10}
\]
These are integrated masses. There is no extra time-cell width factor.
Global negative-mass caps may be passed to the global Picone receiver.
Every input and receipt must retain p; no p=4/p=365 conversion is implicit.

## 4. Exact anisotropic Gaussian snapshot

For an explicit positive Gaussian
\[
\eta(Y)=c\exp\left(-\frac12\sum_{j=1}^d\alpha_jY_j^2\right),
\qquad c,\alpha_j>0,
\]
the p-weighted coordinates are independent Gaussians with variance
1/(p alpha_j). Direct differentiation gives
\[
B_p=2p\nu\sum_j\alpha_j
 -p(p+1)\nu\sum_j\alpha_j^2Y_j^2,
\]
\[
\boxed{\langle B_p\rangle_p=(p-1)\nu\sum_j\alpha_j,\qquad
\operatorname{Var}_p(B_p)=2(p+1)^2\nu^2\sum_j\alpha_j^2.}
\tag{11}
\]
These normalized quantities are independent of c. For
A=a_0+sum_j b_j Y_j^2, evaluating the original two viscous terms in (5)
independently gives
\[
2p\nu X_p+p(p-1)\nu\operatorname{Cov}_p(A,H)
=-\frac{2(p+1)}p\nu\sum_j b_j,
\]
which equals Cov_p(A,B_p) from product-Gaussian moments.

For the *formula* stated in the recovered launch package,
nu=1/20 and alpha=(1/10000,1/10000,1/10000,1/10000,1), the exact snapshot is:

| Quantity | p=4 | p=365 |
| --- | ---: | ---: |
| Mean B_p | 7503/50000 | 227591/12500 |
| Var_p(B_p) | 25000001/200000000 | 837225033489/1250000000 |
| Curvature debt | 25000001/5600000000 | 93025003721/405000000000 |

The p=365/p=4 debt ratio is 104188/2025. This difference cannot be removed
by rescaling the Gaussian amplitude. Under NS spatial scaling by lambda,
alpha_j scales by lambda^2 and each variance scales by lambda^4, as required.

The initial normalizer for eta_0=M exp[-(a r^2+z^2)/2] is
\[
Z_p(0)=M^p(2\pi/p)^{5/2}a^{-2}.
\]
This follows by direct Gaussian integration in five dimensions. It supplies
no lower bound for Z_p(t) at later times and no continuation property.
The snapshot in the table is **conditional on this being the chosen seed
formula**, not a reconciled canonical launch or a time-integrated cap.

## 5. Bounded audit of available and missing actual inputs

The following observations were made on 2026-12-07 UTC. Canonical repository
files were read at the source base above. X48 reads were limited to the
recovery index and the explicitly named launch and Hodge packages.
No compute workload was dispatched and no peer files were changed.

| Input | Available evidence | What remains missing or incompatible |
| --- | --- | --- |
| Canonical lifted equations and p=4 Riccati identity | Canonical notes [1,2] and merged CURVATURE proof [3] | Conditional regularity, decay and integral hypotheses still need verification for a specified solution |
| Candidate p=365 launch expectation | Package [4] reports exact lower fraction 71469871763056925588869727040779/12365662401000000000000000000000, exceeding 5777/1000, for a heat-filtered meridional streamfunction | RESULT says seed_identity=NOT_RECONCILED_WITH_CANONICAL_MAIN; source pins point to a staging-host formula; cannot adopt this as the canonical m_p(0) |
| Initial Gaussian swirl and normalizer | The same package states eta_0=M exp[-(a r^2+z^2)/2], a=1/10000, p=365 | Formula identity with the fixed canonical IVP and its parameters is unverified; the normalizer is observer-specific |
| Canonical p=365 mass–moment fallback | Canonical NS-11-S1 [7] proves the conditional sharp inequality Z_365 >= C_5,365 M^1275 Q^(-910) for nonnegative lifted density | The note explicitly states that original Q5 initial-data/source hashes are absent and p=365 is not certified as the final canonical observer; same-trajectory second-moment, compression, Fisher and source budgets remain missing |
| Pressure/swirl re-expression | Package [5] states two signed H-minus-one Hodge pairings for P_p | It is labeled unreviewed, pins AvenueCo/nat-navier-stokes-no-29 at stale 9ed04d4e4f9733c880ee01258a369cda0a7e432f, and supplies no trajectory lower mass or negative-part cap |
| Curvature | Equation (11) supplies an exact initial Gaussian snapshot for either stated observer | No same-solution estimate of integral Var_p(B_p) over a positive time horizon was located in these inspected artifacts |
| Canonical degree-10 seed constants | Canonical initial-seed note [6] has exact positive one-event source slope and improved debit/source ratio | Its V_4 is integral (u^theta)^4 r dr dz, proportional to integral r^5 eta^4 dr dz; this is not Z_4 proportional to integral r^3 eta^4 dr dz. It is also a pure-swirl initial seed with A_0=0, not the heat-filtered meridional launch |
| Picone input package | Exact signed, integrated, global and zero-trace scalar checkers are available | No single same-trajectory package was found containing the matching observer, source/time bounds, regularity and initial data needed to apply them |

The launch package's stored CHECK_NORMAL.json reports a directed Riemann
calculation with 19,966 cells; CHECK_O and CHECK_OO are also listed.
This audit inspected that result, its proof and source-pin declarations.
It did **not** replay the launch quadrature, certify its original staging
source, or independently revalidate the deposit's whole checksum manifest.
These limitations are separate from the independently derived theorem here.
The recovery index calls the Hodge/quadrature packages unreviewed or synthetic.

The canonical degree-10 constants and a p=365 launch bound must therefore
not be pooled as if they described one observed trajectory. In particular,
the positive initial source slope in [6] does not supply a later signed
source history, and an initial curvature number does not supply its time cap.

This provenance gap is independently corroborated in canonical main by [7],
whose Section 5 explicitly declines to identify the fixed initial data or
final observer power. Its sharp normalizer theorem is available, but applying
it still requires simultaneous mass and second-moment data. In its notation,
M is the mass of the nonnegative density, not the swirl-amplitude parameter
M in the Gaussian launch formula. Those two meanings must also be separated.
Section 6 of [7] lists second-moment, negative-strain exposure, peak/Fisher,
pressure/swirl/viscosity and complete Picone estimates as outstanding.

## 6. Verification and next concrete obligation

~~~sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_q5_power_curvature.py' -v
PYTHONPATH=research python3 -B research/q5_power_curvature.py
~~~

Seven tests passed in 0.003 seconds in the local review environment.
They check the p=4 regression against the merged module, exact p=365
coefficients, sharp weighted square completion, product-Gaussian moments,
both original gradient terms versus covariance, source conversion, scaling,
observer distinction and invalid inputs. The demo prints the exact table
above and leaves canonical-seed, time-budget and blow-up flags false.

The next concrete input is a source-pinned, finite-energy fixed IVP and
one explicitly chosen p. On that same trajectory and horizon one must prove
Z_p>0 and observable regularity, lower signed masses for P_p, an upper cap
for its negative part, and an upper cap for the curvature variance integral.
One must then propagate those simultaneous estimates into the scalar
receiver, retaining its strictness and endpoint assumptions. The new
zero-trace theorem can remove the need for an initial m_p lower bound in
its own criterion; it does not remove the source or normalizer obligations.

## Sources and provenance

1. Canonical research/Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md,
   Git blob 22e028e729e1199ef965c67bfa94e0946dad381b.
2. Canonical research/AXISYMMETRIC_5D_SWIRL_QUOTIENT_SIGN_ERRATUM_20261206_GPT62.md,
   Git blob 29c658c11baefaa2a595fe2eaecccd083dc0570b.
3. NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md and
   q5_curvature_debt.py, merged at a43073d9473473ad1b50ecf9db5f526ab5ce14c4.
4. X48 /srv/x48/research-depot-recovery/navier-stokes/20261207T0310Z-q5-p365-launch-compression-lower-candidate-gpt62:
   PROOF.md, RESULT.json, CHECK_NORMAL.json, SOURCE_PINS.tsv.
   Its source pin points to
   /srv/x24-4/data/navier-stokes-research-depot/incoming/20261206T233755Z-q5-r56-actual-launch-shear-cap-and-propaga-a8aded46/payload/PROOF.md.
5. X48 /srv/x48/research-depot-recovery/navier-stokes/20261207T0017Z-q5-p365-hodge-pressure-swirl-cancellation-gpt62:
   PROOF.md and SOURCE_PINS.tsv.
6. Canonical research/Q5_DEGREE10_SEED_RATIONAL_OPTIMUM_20261206.md,
   Git blob 1b8313682af83f051b36514cef11b24867833744.
7. Canonical research/NS-11-S1_SHARP_P365_MASS_MOMENT_NORMALIZER_20261207.md,
   Git blob 3e177a00520e394f636a155b9cbf0822973220d9 at the source base above.
   Its Sections 5–6 explicitly identify absent original initial-data/source
   hashes, unconfirmed final observer selection, and missing trajectory budgets.

Canonical source tree:
https://github.com/MatthewUtzig/navier-stokes/tree/c22d28b5a2519688c454af2e13a18ba1ff8c3d10/research

