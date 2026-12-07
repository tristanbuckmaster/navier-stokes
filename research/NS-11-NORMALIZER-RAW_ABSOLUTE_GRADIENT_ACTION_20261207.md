# NS-11-NORMALIZER-RAW: a mass floor from absolute gradient action

Date: 2026-12-07 UTC. Task: NS-11-NORMALIZER-RAW.

Source base: d4e4cc281f44940605fd8f547c0077a91be75665.

Evidence: R1 conditional integrating-factor implication; R2 exact scalar checks.

## 1. Result and purpose

NS-11-NORMALIZER-ACTION assumes a normalized Fisher-action upper bound to
obtain a uniform lower normalizer. If that Fisher bound were itself obtained
only by assuming the same lower normalizer, the reasoning would be circular.
This alternative takes the **unnormalized** powered-gradient action as input.
It requires a positive remaining mass after an explicit dissipation allowance.

Fix p>=2, constant nu>=0 and J=[s,T]. In the canonical five-dimensional lift,
write
\[
\psi=\eta^{p/2},\quad Z=\|\psi\|_2^2,\quad
K_1(t)=\|\nabla\psi(t)\|_2^2,\quad m=-\langle u^r/r\rangle_p,
\quad a=2(p-1),\quad b=4\nu(p-1)/p.
\]
Assume the existing mass identity is valid,
\[
Z'=a mZ-bK_1,
\tag{1}
\]
with Z absolutely continuous on [s,T] and (1) holding almost everywhere.
Also assume Z(s)>=z0>0, m integrable, K_1 nonnegative and integrable, and
\[
\int_s^t m(r)dr\ge C\quad\text{for every }t\in[s,T],\qquad
\int_s^T K_1(t)dt\le G.
\tag{2}
\]
Thus C<=0 and G>=0. If
\[
\boxed{\tau\le z0 e^{aC},\qquad z_*:=\tau-bG>0,}
\tag{3}
\]
then
\[
\boxed{Z(t)\ge z_*\quad\text{throughout }[s,T].}
\tag{4}
\]
No normalized Fisher upper appears in this premise. The raw gradient action
G must still be established independently along the same trajectory.

## 2. Integrating factor and the positive-bracket condition

Let Theta(t)=a integral_s^t m. The absolutely continuous solution of (1) obeys
\[
Z(t)=e^{\Theta(t)}\left[Z(s)-b\int_s^t e^{-\Theta(r)}K_1(r)dr\right].
\tag{5}
\]
By (2), Theta(r)>=aC, so
\[
Z(s)-b\int_s^t e^{-\Theta(r)}K_1(r)dr
\ge z0-b e^{-aC}G
=e^{-aC}(z0e^{aC}-bG)>0.
\tag{6}
\]
The last strict inequality follows from both parts of (3). **Only after
establishing this sign** may the lower bound e^{Theta(t)}>=e^{aC} be multiplied
by the bracket lower bound. Equations (5)--(6) then give
\[
Z(t)\ge e^{aC}(z0-b e^{-aC}G)=z0e^{aC}-bG\ge\tau-bG=z_*.
\]
This proves (4). It does not use a naive H1 dissipation/coercivity estimate
for the powered equation at p=365.

If tau-bG<=0, this argument supplies no positive floor. The code rejects
such proposals even if the exponential certificate is valid. For example,
the scalar mass ODE with p=2, nu=1, m=0, K_1=1/2, Z(0)=1 has Z(t)=1-t.
At T=1 its dissipation allowance exactly exhausts its mass. This finite
scalar control explains the strict sign requirement; it is not asserted to
be a Navier--Stokes trajectory.

The all-prefix quantifier in (2) remains necessary. For m=-2 on [0,1/2]
and m=2 on [1/2,1], p=2 and K_1=0, the endpoint compression integral is
zero, but its minimum prefix is -1 and Z(1/2)=Z(0)e^{-2}. An endpoint-only
bound cannot be substituted for C. The existing hierarchy and
NORMALIZER-ACTION document the sign convention and PDE regularity obligations.

## 3. Exact rational certificate

Choose a rational 0<tau<=z0 and C<=0. The first condition in (3) is equivalent to
\[
\log(z0/\tau)\ge-aC.
\]
The existing `q5_good_start.log_interval` gives a rigorous rational lower
enclosure L for this logarithm, whose argument is at least one. The checker
accepts the exponential comparison when
\[
L+aC\ge0.
\tag{7}
\]
It separately checks tau-bG>0 with exact rational arithmetic. An insufficient
logarithm precision yields an unaccepted proposal; the H2 transfer refuses
to proceed until both conditions hold. No floating-point logarithm or
exponential is used for acceptance.

`raw_gradient_action_upper` is explicitly unnormalized. It is not the action
integral K_1/Z used by NORMALIZER-ACTION or the normalized density's Fisher
information. Confusing these quantities changes scaling and invalidates the
mass-loss allowance. At p=365 and nu=1/20, b is exactly 364/1825.

## 4. Noncircular normalized-action and H2 transfer

Once (4) is proved, the normalized Fisher action can safely be bounded by
\[
\boxed{\int_J\frac{K_1(t)}{Z(t)}dt\le G/z_*.}
\tag{8}
\]
The returned `normalized_fisher_action_upper` is therefore computed only
after acceptance. This is a consequence of the independently established
raw-action floor; it was not assumed to prove that same floor. Any later
Picone/Good-Start application still requires its separate scalar source and
same-interval hypotheses.

If the same powered field also satisfies
\[
\int_J\|\Delta_5\psi(t)\|_2^2dt\le H_*,
\]
then
\[
\boxed{\int_J\frac{\|\Delta_5\psi(t)\|_2^2}{Z(t)}dt\le H_*/z_*.}
\tag{9}
\]
The `raw_action_powerfield_h2_budget` adapter returns this upper bound for
the existing POWERFIELD receiver. There is no ratio of time integrals and
no additional interval-width factor. Without an independent lower bound on
the squared normalized Fisher quantity, the valid debt cap is
\[
\int_J\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}dt
\le\frac{4\nu^2}{2p-1}\frac{(p+3)^2}{p^2}\frac{H_*}{z_*}.
\]
The upper bound (8) must not be squared and used as a lower Fisher subtraction.

Under psi->c psi, the values z0,tau,G,H_* and z_* all scale by c^2.
The normalized actions G/z_* and H_*/z_* are unchanged. In contrast, the raw
action G itself is not amplitude-invariant. This provides a direct units check
on the distinction between the two normalizer receivers.

## 5. Verification and scope

Run from the canonical repository root:

~~~sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_q5_normalizer_raw_action.py' -v
~~~

Seven tests pass. An independent scalar control Z(t)=2/(1+t)^2, m=0,
p=4 and nu=3/7 has K_1=-Z'/b and exact raw action 7/6 on [0,1]. The
certificate obtains the exact endpoint floor 1/2 without an input normalized
Fisher action. Further checks cover logarithm direction/refinement, rejection
at and beyond the zero-bracket threshold, endpoint/prefix confusion,
raw-versus-normalized amplitude scaling, the p=365 coefficient, composition
with POWERFIELD, rejected malformed data and false analytic flags.

The tests verify scalar implications and arithmetic; they do not construct
eta or a velocity field realizing the fixtures. The original data/observer
identity, the all-prefix compression bound C, the raw gradient action G,
the H2 action H_*, pressure/source control and the finite-energy continuation
implication remain unproved for the canonical unforced solution. Neither
normalizer receiver closes those estimates or proves Navier--Stokes blowup.

## Dependencies

- `Q5_POWER_DENSITY_FISHER_FLOW_JACOBIAN_HIERARCHY_20261206.md`: the existing
  normalizer ODE, with the unnormalized form independently derived in
  NS-11-NORMALIZER-ACTION.
- NORMALIZER-ACTION, submitted exact head
  e1356a405f3948970d99c448cc645f3b82b8e85b, PR #1603: companion normalized-action
  receiver. This module does not import or modify that implementation.
- `q5_good_start.py`, Git blob 64fcc73e03314d40a4c4d66e891ba2de76921096:
  existing directed logarithm enclosure.
- POWERFIELD, merge PR #1586 at 722e99dbe95991c3586bc8729f71b5b928ecc7b2:
  same-observer normalized H2 curvature-debt receiver.
- Canonical source tree:
  <https://github.com/MatthewUtzig/navier-stokes/tree/d4e4cc281f44940605fd8f547c0077a91be75665/research>.
