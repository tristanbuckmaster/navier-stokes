# NS-11: initial mean acceleration for pure swirl and radial profiles

Date: 2026-12-07 UTC. Task: `NS-11-RADIAL-SWIRL-INITIAL-20261207`.
Base: `5c0fbdf67dddd9b39efc228b3b663d763a3247d3`.
Evidence: R1 exact instantaneous identities for actual unforced NS,
with independent symbolic controls. No sign-persistence or blow-up claim.

## 1. Main statements and class

Let an axisymmetric classical solution of the unforced incompressible
Navier--Stokes equations in full `R^3`, of viscosity `nu>0`, start at
time zero from the nonzero pure-swirl velocity

\[
u_0=(-x_2,x_1,0)\eta_0(r,z),\qquad r^2=x_1^2+x_2^2.
\]

Assume the real profile has a smooth radial lift to `R^4 x R=R^5`
which is Schwartz, and the solution is smooth across the axis. For the
instantaneous differentiations, assume sufficient time regularity and
integrable majorants for the displayed quartic and quadratic moments
and their first derivatives at zero. These are explicit observer
hypotheses; no claim about their persistence is made. At zero all spatial
boundary terms in this proof vanish by the stated decay.

Define the physical meridional strain `A=u^r/r` through its smooth axis
extension and, for `p=2,4`, the **Eulerian global** lifted observer

\[
Z_p=\int_{\mathbb R^5}|\eta|^p>0,\qquad
m_p=-\frac1{Z_p}\int_{\mathbb R^5}A|\eta|^p.
\tag{1}
\]

This is not a transported, cutoff, or changing-frame observer. The choice
must be preserved when comparing with other Q5 notes.

Let `P` be the orthogonal Leray projection in `L^2(R^3)` onto
divergence-free vector fields, and put

\[
F=r\eta_0^2 e_r=(x_1,x_2,0)\eta_0^2,\qquad
G_p=r|\eta_0|^p e_r=(x_1,x_2,0)|\eta_0|^p.
\]

The general pure-swirl identities are

\[
\boxed{m_p(0)=0,\qquad
m_p'(0)=-\frac\pi{Z_p(0)}\langle PF,G_p\rangle_{L^2(\mathbb R^3)}.}
\tag{2}
\]

In particular `G_2=F`, so

\[
\boxed{m_2'(0)=-\frac\pi{Z_2(0)}\|PF\|_2^2<0.}
\tag{3}
\]

If the initial lifted scalar is spherically radial,
`eta_0(X)=f(|X|^2)` with smooth real `f` giving a nonzero Schwartz lift,
then for both `p=2,4`,

\[
\boxed{m_p'(0)=-\frac{Z_{p+2}(0)}{5Z_p(0)}<0.}
\tag{4}
\]

Thus a spherically radial pure-swirl seed initially drives this compressive
mean in the negative direction. This is an instantaneous direction test.
It does not exclude later sign reversal, later blow-up, anisotropic
profiles, or data with an initial meridional component. For general
nonradial profiles, (2) at p=4 is a mixed projection pairing; the
projection-square proof of (3) does not give it a sign.

## 2. Initial projected acceleration

For pure swirl, Cartesian differentiation gives

\[
(u_0\cdot\nabla)u_0=-r\eta_0^2e_r=-F.
\]

Project the actual NS equation onto divergence-free vector fields:

\[
\partial_tu(0)=PF+\nu\Delta u_0.
\tag{5}
\]

The vector Laplacian of an axisymmetric swirl is a swirl:
`Delta u_0=(-x_2,x_1,0) Delta_5 eta_0`, as proved in the physical
enstrophy bridge [2]. The projection of the meridional axisymmetric field
`F` remains meridional. One way to see this is that its pressure correction
is the gradient of an axisymmetric scalar and hence has no azimuthal
component. Consequently

\[
\partial_t A(0)=\frac{(PF)_r}{r}.
\]

Since `A(0)=0`, every differentiated-weight and denominator term in
`m_p'` vanishes at zero. The two angular measures are `2pi^2` for the
radial `R^4` lift and `2pi` in physical cylindrical coordinates. Therefore

\[
\int_{\mathbb R^5}\frac{(PF)_r}{r}|\eta_0|^p
=2\pi^2\int (PF)_r r^2|\eta_0|^p\,dr\,dz
=\pi\langle PF,G_p\rangle_{L^2(\mathbb R^3)}.
\]

This proves (2), including its sign and the factor pi. Viscosity disappears
from this first meridional acceleration because its initial Laplacian is
azimuthal, not because the evolution is inviscid.

Self-adjointness and idempotence of the Leray projection prove (3) with
`<=0`. In this decaying nonzero class the inequality is strict. Indeed,
`PF=0` would make `F` a gradient and hence force
`curl F=r partial_z(eta_0^2)e_theta=0`. For every r>0, `eta_0^2` would
be independent of z. Its decay as |z| tends to infinity then forces it
to vanish; smoothness extends that conclusion to the axis, contrary to
`Z_2>0`.

## 3. The exact radial Leray factor

For any two real radial Schwartz scalar functions `h(|x|)` and `j(|x|)`
on `R^3`, set

\[
V=(x_1,x_2,0)h(|x|),\qquad
W=(x_1,x_2,0)j(|x|).
\]

Their unitary Fourier transforms have the forms
`V_hat=i xi_h a(|xi|)` and `W_hat=i xi_h b(|xi|)`, where
`xi_h=(xi_1,xi_2,0)` and a,b are real radial functions. The multiplier
of `P` is `I-xi tensor xi/|xi|^2`. Hence, away from the measure-zero
origin,

\[
\xi_h\cdot P(\xi)\xi_h
=\frac{|\xi_h|^2\xi_3^2}{|\xi|^2}.
\]

Writing `mu=xi_3/|xi|`, the angular factor in the projected pairing is
`(1-mu^2)mu^2`, while the unprojected one is `1-mu^2`. Their ratio is

\[
\frac{\int_{-1}^{1}(1-\mu^2)\mu^2\,d\mu}
     {\int_{-1}^{1}(1-\mu^2)\,d\mu}
=\frac{4/15}{4/3}=\frac15.
\]

The radial Fourier factors are identical in the two pairings, so
Plancherel gives the exact identity

\[
\boxed{\langle PV,W\rangle=\frac15\langle V,W\rangle.}
\tag{6}
\]

No sign of `a b` is needed; it is the same radial integral on both sides.
Apply (6) to `h=eta_0^2`, `j=|eta_0|^p` for p=2,4. Since

\[
\pi\langle F,G_p\rangle
=\pi\int_{\mathbb R^3}r^2|\eta_0|^{p+2}
=\int_{\mathbb R^5}|\eta_0|^{p+2}=Z_{p+2},
\]

(2) becomes (4). This last change of measure holds for any axisymmetric
profile; spherical radiality is needed for (6).

## 4. Gaussian actual-NS benchmark

For `eta_0(X)=c exp(-alpha |X|^2/2)`, c nonzero and alpha positive,

\[
Z_p=|c|^p\left(\frac{2\pi}{p\alpha}\right)^{5/2},\qquad
\boxed{m_p'(0)=-\frac{c^2}{5}\left(\frac p{p+2}\right)^{5/2}.}
\tag{7}
\]

In particular the p=2 value is `-c^2/(20 sqrt(2))`, and the p=4 value
is `-(c^2/5)(2/3)^(5/2)`. The result is independent of alpha and nu,
with the precise meanings fixed above. Under NS scaling, c has degree
two, so the derivative scales by degree four as required.

The same proof applies to other p>1 if the weighted moments are
differentiable at zero and `|eta_0|^p` has the smooth radial decay needed
in (6). The main result uses even p=2,4 to avoid any unmentioned
regularity at zeros of a sign-changing profile.

### Independent pressure-harmonic check of the radial sign

An independent derivation uses the actual initial pressure. Write
`rho=|x|`, `mu=z/rho`, `g(rho)=eta_0(rho)^2`, and
`L_2(mu)=(3mu^2-1)/2`. Since `Delta p=div F`, its radial harmonic
components satisfy

\[
p=p_0(\rho)+p_2(\rho)L_2(\mu),\qquad
p_0'=\frac23\rho g,\qquad
p_2=-\frac{2}{3\rho^3}\int_0^\rho s^4g(s)\,ds.
\]

The formulas are regular at zero and give a decaying pressure after
choosing the additive constant in `p_0`. Substitution yields respectively
`p_0''+2p_0'/rho=2g+(2/3)rho g'` and
`p_2''+2p_2'/rho-6p_2/rho^2=-(2/3)rho g'`, exactly the degree-zero
and degree-two parts of `div F`.

At fixed physical z, `partial_r p/r=p_rho/rho-mu p_mu/rho^2`.
On each lifted five-dimensional sphere, the angular means are
`mean(mu^2)=1/5` and `mean(L_2)=-1/5`. Therefore

\[
\operatorname{mean}_{S^4}\frac{\partial_rp}{r}
=\frac23g-\frac{p_2'}{5\rho}-\frac{3p_2}{5\rho^2}
=\frac45g.
\]

The initial strain acceleration is `A_t=eta_0^2-partial_r p/r`, whose
lifted angular mean is `g/5`. Integration against the radial weight
`|eta_0|^p` recovers (4). This is an independent coordinate derivation of
the factor `1/5`, not a separate trajectory or persistence result.

## 5. Validation, dependencies, and next obligation

```bash
python3 -B research/check_q5_radial_swirl_initial.py
python3 -B -OO research/check_q5_radial_swirl_initial.py
git diff --check
```

Seven optional SymPy checks independently verify the Leray multiplier,
spherical factor, pure-swirl nonlinear acceleration and curl, smooth
axis extension fixtures, Gaussian spatial/Fourier constants and
scaling, and the independent pressure-harmonic ODEs and angular average.
No rounded pressure solver or numerical sign fit is used. The
checker validates these identities, not a full trajectory.

Dependencies at the pinned base:

1. `Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md` and
   `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`: the Eulerian global
   observer and its actual-system definitions; centered receiver merged
   at `05a46ad3aa8c991742006fda0529161370c42d1b`.
2. `NS-11_PHYSICAL_ENSTROPHY_CURVATURE_BRIDGE_20261207.md`, PR #1581,
   merge `49d364a3d03ff65257a266aa91ae5e022dc8b983`: exact vector Laplacian
   and full/reduced angular normalization.

The next question for this initial mechanism is the mixed pairing in
(2) for nonradial p=4 profiles, or the additional terms introduced by
nonzero initial meridional strain. A favorable instantaneous derivative
would itself still need a propagated pressure/curvature budget and a
strict finite-time witness. Negative initial slope in the radial class
does not settle any of those later-time questions.
