# NS-11-CONTINUATION: regular NS continuation preserves the quartic observer

Date: 2026-12-07 UTC. Base: `85373c911de6fbb10792f95026923fd7cfb31323`.
Task coordinated by the master session. Evidence: R1 analytic continuation
bridge; exact polynomial/normalization checks accompany the proof.

## 1. What this closes, and the precise hypothesis

The Q5 Picone and quartic moment-ceiling arguments require a positive
normalizer and finite differentiable weighted observables through the
proposed horizon. A scalar contradiction would not establish loss of NS
regularity if its observable could become undefined while the actual flow
remained regular. This note rules out that possibility under a concrete
sufficient continuation class, including sign-changing swirl.

**Theorem.** Let `T<infinity`, `nu>0`, and let an axisymmetric, divergence-free
solution of the **unforced** incompressible Navier–Stokes equations on `R3`
continue with

\[
u\in C([0,T];H^5(\mathbb R^3;\mathbb R^3))
       \cap C^1([0,T];H^3(\mathbb R^3;\mathbb R^3)).\tag{1}
\]

Use the canonical Riesz pressure `p=sum_ij R_i R_j(u_i u_j)` (adding a
function of time is harmless). Assume the swirl component is not identically
zero at time zero. Then the lifted quartic normalizer `Z4=int_R5 eta^4`
is positive and bounded away from zero on `[0,T]`, even when `eta=u_theta/r`
changes sign. The quartic compression `m`, Fisher quantity `Q4`, pressure
average `P`, whole-curvature variance and retained square are bounded and
have the temporal regularity required by the merged quartic identities.
In particular `m`, `log Z4`, and the direct-growth variable
`a=m-(nu/2)Q4` are absolutely continuous.

No additional spatial moment or rapid-decay assumption is needed for these
basic conclusions. The separate second-moment bound used by the optional
uncertainty estimate is **not** implied by (1).

This is not an a priori bound on the H5 norm and not a global existence
theorem. If a rigorously justified same-solution Q5 certificate contradicts
these observer identities through `T`, it rules out an extension in class
(1); normalizer failure is not an alternative explanation within that class.
The source/curvature budgets and a certificate are still missing.

## 2. Swirl projection and exact 3D–5D norm identities

Let `R=diag(1,-1,1)` and `(Su)(x)=R u(Rx)`. For an axisymmetric vector field,
reflection preserves its meridional part and reverses its swirl. Therefore

\[
w=u^\theta e_\theta=(u-Su)/2.
\]

This is a bounded orthogonal projection on each Sobolev space Hs, since
reflection is an isometric involution there. It avoids treating the
apparently singular angular projection as an arbitrary variable-coefficient
multiplier at the axis. The meridional projection is `(u+Su)/2`.

For `Y=(y,z) in R4 x R`, `r=|y|`, put `eta(Y)=u_theta(r,z)/r`. Cartesian
axis regularity supplies the even regular extension of this quotient.
With the usual Euclidean measures,

\[
\boxed{
\|\eta\|_{L^2(\mathbb R^5)}^2=\pi\|w\|_{L^2(\mathbb R^3)}^2,
\quad
\|\nabla_5\eta\|_2^2=\pi\|\nabla_3w\|_2^2,
\quad
\|\Delta_5\eta\|_2^2=\pi\|\Delta_3w\|_2^2.
}\tag{2}
\]

The first identity follows from `|S3|=2pi^2`, `|S1|=2pi` and
`u_theta=r eta`. The vector Laplacian satisfies

\[
\Delta_3(r\eta e_\theta)
=r(\eta_{rr}+3\eta_r/r+\eta_{zz})e_\theta
=r\Delta_5\eta\,e_\theta.\tag{3}
\]

This proves the third identity by the first measure calculation. It also
shows that `eta` and its distributional Laplacian are L2, hence `eta in H2`
by the Fourier characterization. Pairing the two Laplacians with their
fields proves the middle identity. Smooth regular-axis approximation or
the resulting H2 integration by parts removes any need to assume a
pointwise radial boundary limit at infinity. The same identities hold for
differences of fields and their time derivatives. Thus (1) implies
`eta in C H2(R5)` and the L2/H1 time regularity needed below.

For pointwise estimates, if `v(r,z)` is either the radial or swirl amplitude,
then `v(0,z)=0` and

\[
v(r,z)/r=\int_0^1 \partial_r v(\theta r,z)\,d\theta.
\]

Differentiation shows that the quotient and its first two lifted derivatives
are bounded by the first three Cartesian derivatives of the corresponding
projected vector field. The radial derivatives extend regularly at `r=0`.
In dimension three, Fourier Cauchy–Schwarz gives
`H5 -> W^{3,infinity}` and `H3 -> W^{1,infinity}`: the integrals
`int |xi|^(2k)(1+|xi|^2)^(-s) dxi` are finite for the claimed orders.
Consequently `eta, grad eta, A=u_r/r, grad A, Delta A` and their needed
time derivatives are bounded on the compact interval.

## 3. Nonextinction without a sign assumption

The lift satisfies

\[
\eta_t+U\cdot\nabla\eta=\nu\Delta\eta-2A\eta,
\qquad \operatorname{div}_5 U=2A,
\quad U=(u^r y/r,u^z).
\tag{4}
\]

Set `E=||eta||2^2`, `D=||grad eta||2^2`, and, while `E>0`, `q=D/E`.
This `q` is the **quadratic** Dirichlet quotient; it is not the quartic
`Q4=||grad(eta^2)||2^2/Z4`. Define

\[
\alpha(t)=\|A\|_\infty,\quad
\beta(t)=\|\nabla_5 A\|_\infty,\quad
L(t)=\|\operatorname{sym}\nabla_5U\|_{\mathrm{op},\infty}.
\]

They are bounded under (1). Indeed the lifted Jacobian consists of three
tangential copies of `A` and the ordinary two-dimensional meridional
Jacobian in the radial/axial plane, so no new singular coefficient appears.

Direct integration by parts in (4), including the lifted divergence, gives

\[
E'=-2\int A\eta^2-2\nu D,
\]

\[
D'=-2\nu\|\Delta\eta\|_2^2
 -2\int\nabla\eta\cdot\operatorname{sym}(\nabla U)\nabla\eta
 -2\int A|\nabla\eta|^2-4\int\eta\nabla A\cdot\nabla\eta.
\tag{5}
\]

The term from `div U` is essential: it combines with the reaction to give
the coefficient `-2` of `A|grad eta|^2`, not `-4`.
With `<A>2=E^(-1)int A eta^2`, differentiation of `q` yields exactly

\[
\begin{aligned}
q'={}&-2\nu\left(\frac{\|\Delta\eta\|_2^2}{E}-q^2\right)
-\frac2E\int\nabla\eta\cdot\operatorname{sym}(\nabla U)\nabla\eta\\
&-2\left(\frac{\int A|\nabla\eta|^2}{E}-q\langle A\rangle_2\right)
-\frac4E\int\eta\nabla A\cdot\nabla\eta.
\end{aligned}\tag{6}
\]

Cauchy–Schwarz gives `D^2<=E||Delta eta||2^2`. Bounding the other three
terms, respectively, by `2Lq`, `4alpha q`, and `4beta sqrt(q)` proves

\[
q'\le(2L+4\alpha)q+4\beta\sqrt q.\tag{7}
\]

For a nonzero L2 field `q>0`: zero gradient would force a constant, and the
only L2 constant on R5 is zero. Put `y=sqrt(q)` and
`G(t)=int_0^t(L+2alpha)`. Then

\[
y'\le(L+2\alpha)y+2\beta,
\qquad
\boxed{y(t)\le Y(t):=e^{G(t)}\left[y(0)+2\int_0^t e^{-G(s)}\beta(s)\,ds\right].}
\tag{8}
\]

From the first equality in (5),

\[
(\log E)'=-2\langle A\rangle_2-2\nu q
\ge-2\alpha-2\nu Y^2,
\]

and hence

\[
\boxed{E(t)\ge E(0)\exp\left[-2\int_0^t\alpha-2\nu\int_0^tY(s)^2\,ds\right]>0.}
\tag{9}
\]

These estimates can first be applied before a hypothetical first zero of
`E`. The right side has a uniform positive lower bound on `[0,T]`, because
the coefficient integrals are finite. Continuity contradicts that first
zero. Thus swirl cannot extinguish in finite time within (1), without
assuming it has one sign and without invoking an external backward-uniqueness
theorem. The same argument needs only integrable `L,alpha,beta` and the
energy/differentiation hypotheses, though (1) is the concrete sufficient
NS class used here.

## 4. Positive quartic normalizer and finite curvature

The boundedness of `eta` and (2) imply
`Z4<=||eta||infinity^2 E<infinity`. Continuity in L2 and a uniform infinity
bound imply continuity in L4, for
`||eta(t)-eta(s)||4^4<=||eta(t)-eta(s)||infinity^2||eta(t)-eta(s)||2^2`.
By (9), `eta` is nonzero at every time, so `Z4>0` there. Compactness gives

\[
z_*:=\min_{[0,T]}Z_4>0.\tag{10}
\]

This proves existence of a lower normalizer bound, not a numerical value
for use in a computational certificate. If a quantitative uniform tail
radius is supplied with `int_{|Y|>R} eta^2 <=E_*/2`, where `E_*` is a proved
lower bound in (9), Cauchy–Schwarz makes it explicit:

\[
Z_4\ge \frac{E_*^2}{4|B_5(R)|}
=\frac{15E_*^2}{32\pi^2 R^5}.
\]

A radius exists by compactness of the image in L2; its numerical value
still requires a tail estimate.

Let `M=sup||eta||infinity`, `G1=sup||grad eta||infinity`,
`K1=sup||grad eta||2`, and `K2=sup||Delta eta||2`. All are finite. With the
same whole-curvature density as the merged quartic note,

\[
C_\eta=8\eta\Delta\eta+12|\nabla\eta|^2,
\quad\|C_\eta\|_2\le8M K_2+12G_1K_1,
\]

so the zero-set-safe observable `B=-nu C_eta/eta^2` (arbitrary finite value
on zeros) satisfies

\[
Q_4\le\frac{4M^2K_1^2}{z_*},\qquad
\operatorname{Var}_4(B)\le\frac{\nu^2(8MK_2+12G_1K_1)^2}{z_*}.\tag{11}
\]

The regular/singular zero-set argument of the merged zero-set extension
justifies the weighted second moment. No pointwise bound on `B` itself is
claimed or required.

Further, `|m|<=alpha`. Since H5 is an algebra and the Riesz multipliers are
bounded on H5, `p in C H5`, with norm controlled by the squared H5 velocity
norm. Axisymmetry gives `p_r(0,z)=0`, and therefore
`|Pi|=|p_r/r|<=||D^2p||infinity`. Hence
`|P|<=||Pi||infinity+M^2`. The retained square obeys
`R<=14alpha^2+Var4(B)/14`. All source terms in the full quartic identity are
bounded in time.

Finally, (1) supplies `eta_t` in L2/H1 and in Linfinity, and `A_t` in
Linfinity. This permits direct differentiation of `Z4`, `int A eta^4`, and
`int|grad(eta^2)|^2`; their derivatives are integrable. The positive
denominator (10) gives the asserted absolute continuity of `m`, `log Z4`,
`Q4`, and `a=m-(nu/2)Q4`.

The whole-space boundary fluxes are also justified: `eta^4`,
`eta^3 grad eta`, `A eta^3 grad eta`, and `eta^4 grad A` are integrable;
`U,A` and their needed derivatives are bounded. Standard cutoffs have
vanishing errors by these L1 tails. Regular Cartesian axis behavior makes
the R5 integration legitimate at `r=0`.

## 5. Limits and proof dependencies

The swirl-free case is intentionally excluded: a smooth solution with
`u_theta=0` has `Z4=0` and cannot use this normalized observer. Nonzero
initial swirl is essential. Finite physical energy alone does not imply
the coefficient bounds used in (8), the curvature bounds (11), or H5
continuation. No H5 bound is proved for an interval where regularity might
already fail.

The argument supplies the observer-regularity premise of the merged Q5
quartic/Picone results for one regular continuation. It does not transfer
source bounds between different initial conditions, observer powers,
spatial scalings, or time intervals. It does not prove the full-horizon
pressure/curvature estimates or construct a blow-up solution.

The scalar Dirichlet-quotient method is established energy methodology;
the repository already uses an analogous physical velocity/vorticity
quotient in `PHYSICAL_BKM_FREQUENCY_SPECTRAL_DEBT_20261205.md`. The new
application here is the sign-safe swirl nonextinction estimate and its
precise connection to the Q5 normalized continuation assumptions.

Dependencies at the base: the exact lifted equations in
`Q5_COVARIANCE_FISHER_EFFECTIVE_RANK_20261205.md`, and the quartic/zero-set
curvature notes. Norm intertwining, the quotient evolution, nonextinction,
regularity transfer and cutoff justification are derived above.

## 6. Reproduction

```sh
python3 -B research/test_q5_continuation.py -v
python3 -B -OO research/test_q5_continuation.py -v
```

The checker independently differentiates compact polynomial profiles under
the lifted scalar equation, including sign-changing profiles and the
`div U=2A` term. It compares the resulting E', D' and q' with (5)–(6),
checks conservative coefficient bounds, verifies the radial Laplacian
intertwining on monomials and Gaussian normalizations, and audits the
curvature/normalizer arithmetic. These are finite structural checks, not
a numerical NS solve or a proof that the needed PDE source bounds hold.

All six tests passed in normal Python and in `-OO` mode, including 16
independent polynomial derivative cases and 63 radial/axial monomial
intertwining checks; the suite took about 0.03 seconds locally.
`git diff --check` passed. The checker explicitly includes an extinguishing
scalar energy that satisfies the energy upper inequality but violates the
quotient equation, so forward energy uniqueness alone is not mistaken for
the nonextinction argument above.
