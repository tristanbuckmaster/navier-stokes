# NS-11-POWERFIELD: powered-swirl H2 curvature receiver

Date: 2026-12-07 UTC. Task: NS-11-POWERFIELD.

Source base: d2912b34335164a6d8a7e21a36b88b69a2819863.

Evidence: R1 conditional analytic reduction; R2 exact independent spatial checks.

Scope: a sufficient curvature-debt budget, with its same-trajectory premise open.

## 1. Result and attribution

Keep one observer power p>=2 and a positive lifted swirl quotient eta. Set
\[
\psi=\eta^{p/2},\qquad Z=\int_{\mathbb R^5}\psi^2=\int\eta^p>0,\qquad
Q=\frac{\|\Delta\psi\|_2^2}{Z},\qquad
I=\frac{\|\nabla\psi\|_2^2}{Z}.
\]
The quantity I is one quarter of the Fisher information of the probability
density rho=psi^2/Z. The full general-power viscous curvature satisfies
\[
\boxed{\operatorname{Var}_p(B_p)\le16\nu^2\left[
 \frac{(p+3)^2}{p^2}Q-
 \frac{3p^2+10p+3}{3p^2}I^2\right].}
\tag{1}
\]
Dropping the nonnegative subtraction gives the simpler bound
\[
\operatorname{Var}_p(B_p)\le16\nu^2(1+3/p)^2Q.
\tag{2}
\]
The scalar curvature debt is this variance divided by 4(2p-1), once.

The dimension-independent estimate underlying (1),
\(\int|\nabla\psi|^4/\psi^2\le9\int(\Delta\psi)^2\), is established on the
torus in **Alazard--Bresch, Proposition 2.8**, arXiv:2004.03440v1 (2020),
with its elementary proof. Their Remark 2.9 relates the estimate to a
one-dimensional inequality of Bernis. The constant 9 is existing mathematics.
The contribution here is its application to the powered swirl, the centered
Q/I^2 receiver, the whole-space cutoff justification, and an exact interface
for correctly directed time budgets. Primary source:
<https://arxiv.org/pdf/2004.03440>, Proposition 2.8 and Remark 2.9, pp. 11--12.
The author's [publication list](https://talazard.perso.math.cnrs.fr/) records
that the arXiv version contains results omitted from the published version.

Unlike the raw-eta Hessian receiver, this estimate takes the ordinary H2
seminorm of eta^(p/2). It does not infer that norm from an existing energy
bound, and its numerical coefficient cannot be compared with a coefficient
multiplying a different norm. No optimality of the Young coefficient is claimed.

## 2. Analytic hypotheses and whole-space integration

For the spatial statement, assume psi>0, psi belongs to C3(R^d) intersect H2(R^d),
and
\[
S=\int_{\mathbb R^d}\frac{|\nabla\psi|^4}{\psi^2}<\infty.
\]
These conditions hold in any integer dimension d>=1; the intended lift has
d=5. Positivity makes every local quotient classical. H2 and finite S are
explicit hypotheses, not consequences of arbitrary positive Navier--Stokes
data. An application to Q5 also needs the hypotheses of its moment identity
along the same solution and with the same observer.

Let M=(grad psi tensor grad psi)/psi and
V=psi^(-1)|grad psi|^2 grad psi. Then
\[
|M|_F^2=|\nabla\psi|^4/\psi^2,\qquad
\operatorname{div}V=-|\nabla\psi|^4/\psi^2
 +(\Delta\psi)|\nabla\psi|^2/\psi+2D^2\psi:M.
\tag{3}
\]
All three terms on the right are integrable: the latter two follow by
Cauchy--Schwarz from finite S and H2. Also
\[
\|V\|_1\le\sqrt S\,\|\nabla\psi\|_2<\infty.
\]
Take compact smooth cutoffs chi_R equal to one on the radius-R ball,
bounded by one, with |grad chi_R|<=C/R. Integrating chi_R div V yields
\(-\int\nabla\chi_R\cdot V\), whose absolute value is at most
C||V||_1/R and tends to zero. Dominated convergence therefore justifies
exhaustion of (3) without dropping an unexamined boundary flux:
\[
S=\int(\Delta\psi)|\nabla\psi|^2/\psi+2\int D^2\psi:M.
\tag{4}
\]
For a whole-space H2 scalar field, Plancherel gives
\[
\|D^2\psi\|_2^2=\|\Delta\psi\|_2^2,
\tag{5}
\]
since sum_(i,j) xi_i^2 xi_j^2=|xi|^4. Applying Cauchy--Schwarz to (4) gives
\[
S\le\sqrt S\|\Delta\psi\|_2+2\sqrt S\|D^2\psi\|_2
 =3\sqrt S\|\Delta\psi\|_2.
\]
The case S=0 is immediate; otherwise divide by sqrt S and square:
\[
\boxed{S\le9\|\Delta\psi\|_2^2.}
\tag{6}
\]
Likewise, psi grad psi is in L1 by H1, so cutoff integration gives
\(\int\psi\Delta\psi=-\int|\nabla\psi|^2\). This also follows from
the H2 weak integration-by-parts identity. Arbitrary finite spatial domains
would require their own boundary terms; (5) is used on the full Euclidean lift.

For the axisymmetric lift, use
\[
\Delta_5\psi=\psi_{rr}+3\psi_r/r+\psi_{zz},\qquad
|D_5^2\psi|_F^2=\psi_{rr}^2+3(\psi_r/r)^2+2\psi_{rz}^2+\psi_{zz}^2,
\]
and dY=2*pi^2*r^3 dr dz. Smooth radial extension supplies the axis limits.
A physical three-dimensional Hessian substituted here would be the wrong norm.

## 3. Powered curvature and centered completion

With expectation taken against rho=psi^2/Z, define
\[
R=\Delta\psi/\psi,\qquad G=|\nabla\psi|^2/\psi^2.
\]
Direct chain rules, with no PDE substitution, give
\[
R=\frac p2\frac{\Delta\eta}{\eta}
 +\frac{p(p-2)}4\frac{|\nabla\eta|^2}{\eta^2},\qquad
G=\frac{p^2}4\frac{|\nabla\eta|^2}{\eta^2}.
\]
Therefore the full curvature in the existing general-power receiver becomes
\[
B_p=-\nu\left[2p\frac{\Delta\eta}{\eta}
 +p(p-1)\frac{|\nabla\eta|^2}{\eta^2}\right]
 =-4\nu(R+G/p).
\tag{7}
\]
The normalized moments obey
\[
\mathbb ER=-I,\quad\mathbb EG=I,\quad
\operatorname{Var}(R)=Q-I^2,\quad
\operatorname{Var}(G)=S/Z-I^2\le9Q-I^2.
\tag{8}
\]
In particular, I^2<=Q is a necessary consistency condition on supplied moments.
For centered variables R_c and G_c, Young's inequality gives
\[
\mathbb E(R_c+G_c/p)^2\le
(1+\theta)\operatorname{Var}(R)
 +\frac{1+1/\theta}{p^2}\operatorname{Var}(G).
\]
Choose theta=3/p. Substitution of (8) gives exactly (1), because
\[
(1+3/p)+9(1+p/3)/p^2=(p+3)^2/p^2,
\]
\[
(1+3/p)+(1+p/3)/p^2=(3p^2+10p+3)/(3p^2).
\]
The subtraction is legitimate because it uses the same spatial normalizer
and the same I in both centered variances. The bracket remains nonnegative
for 0<=I^2<=Q: its Q coefficient exceeds its I^2 coefficient by
8(p+3)/(3p^2)>0. No gradient alignment, pressure sign, or dynamical persistence
has been inferred from these spatial identities.

## 4. A correctly normalized interval receiver

Let J=[s,T] be one common time interval, nu be constant, and the preceding
spatial hypotheses hold for almost every time on one solution. Suppose
\[
\int_J Q(t)\,dt\le K,\qquad
\int_J I(t)^2\,dt\ge L\ge0.
\tag{9}
\]
Then
\[
\boxed{\int_J\frac{\operatorname{Var}_p(B_p(t))}{4(2p-1)}\,dt
\le\frac{4\nu^2}{2p-1}
\left[\frac{(p+3)^2}{p^2}K-
\frac{3p^2+10p+3}{3p^2}L\right].}
\tag{10}
\]
Setting L=0 gives a valid simpler receiver. If only
\(\int_J I(t)dt\ge F\ge0\) is known, Cauchy--Schwarz in time yields
\[
L=F^2/(T-s).
\tag{11}
\]
The width divisor in (11) is essential. An upper bound on integral I^2
cannot be subtracted in (10). The required quantity is integral I(t)^2,
not the square of integral I; (11) supplies only a generally smaller lower bound.

Spatial normalization precedes time integration:
\[
K\ge\int_J\frac{\|\Delta\psi(t)\|_2^2}{Z(t)}dt.
\]
Pooling the numerators and normalizers over time can understate this integral.
One sufficient conversion, when separately proved, is
\(Z(t)\ge z_*>0\) and \(\int_J\|\Delta\psi(t)\|_2^2dt\le H_*\),
which gives K=H_*/z_*. It does not supply a Fisher lower bound.

For p=365, the bracket in (10) is
\[
\frac{135424}{133225}K-\frac{403328}{399675}L,
\]
and the prefactor is 4 nu^2/729. The variance/debt denominator is 2916.
Under eta_lambda(Y)=lambda^2 eta(lambda Y), Q scales by lambda^4 and I by
lambda^2; the instantaneous debt has the same lambda^4 scaling as m_p^2.
Multiplying psi by any positive constant leaves Q and I unchanged.

The module exposes exact-rational `powerfield_snapshot_bound`,
`powerfield_time_budget`, and `powerfield_time_budget_from_fisher_mass`.
The interval receipt has separate `curvature_variance_mass_upper` and
`curvature_debt_mass_upper` keys. Pass the **variance** key to the existing
`power_source_mass_inputs`; that receiver divides by 4(2p-1). Pass the
already divided debt only to an interface explicitly requesting debt.
If such budgets are established on overlapping intervals, the resulting
negative-source caps can be used in the joint Picone mass-budget certificate.
The interval geometry, observer identity and analytic premises still need
verification outside this arithmetic module.

## 5. Independent finite checks and remaining work

Run from the canonical repository root:

~~~sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_q5_powerfield_budget.py' -v
~~~

Six tests passed in 0.015 seconds in the local development environment.
The spatial checks integrate two explicit families independently:

1. An anisotropic five-dimensional Gaussian, using exact product moments
   of Cartesian gradient, Laplacian and Hessian polynomials. At p=2,4,19/2,365
   the checks verify (4)--(8), the transformed full curvature against its
   original eta formula, and the variance bound against the existing exact
   Gaussian curvature API. No Gaussian persistence is assumed.
2. psi=(1-x^2)^m on [-1,1], zero outside, at m=4,5. Direct polynomial
   differentiation and monomial integration verify the gradient identity,
   S=3*integral psi''*(psi')^2/psi, the constant-9 inequality, zero endpoint
   flux, and the centered curvature bound. These C3/H2 compact profiles are
   positive only in the interior. They audit finite identities with explicitly
   vanishing flux; they do not extend the positive-field PDE theorem to zeros.

Further checks cover p=365 coefficients, common-interval integration,
the width direction in (11), rejection of inconsistent I^2/Q budgets,
amplitude and parabolic scaling, the danger of pooled normalization,
the source receiver's single division, and false PDE-verification flags.
The tests are small exact checks; no expensive search or native acceleration
is required to replay them.

The needed K, L or F, positive normalizer control, and the pressure/swirl
source budgets have **not** been established along a fixed unforced solution.
The observer p=365 remains subject to the actual-input reconciliation recorded
in NS-11-CURVATURE-P. This receiver supplies a checkable sufficient condition;
it does not construct a singular solution or prove Navier--Stokes blowup.

## Pinned repository dependencies

- `research/q5_power_curvature.py`, Git blob
  3a6dedc75692c7ef0e6d8981d6869a926e06b2a9: general-power covariance receiver
  and exact Gaussian curvature, merged through PR #1548.
- `research/signed_picone.py`, Git blob
  0e800f22ceb5c033582cf45e6f5eae0008131025: exact rational parser only.
- Source tree:
  <https://github.com/MatthewUtzig/navier-stokes/tree/d2912b34335164a6d8a7e21a36b88b69a2819863/research>.
