# NS-11-PRESSURE-ACTION: pressure debt from physical swirl dissipation

Date: 2026-12-07 UTC. Base: `1e4e64c424c7edeb0d1678af175ac9dd579f98fa`.
Master-coordinated task. Evidence: R1 conditional same-solution estimate
with exact finite controls. No numerical trajectory budget or blow-up proof.

## 1. Scope and prior results

The physical pressure duality
`NS-11_PRESSURE_TEST_STRESS_DUALITY_20261207.md`, version
`f2cc52390c41451897d647f98416431f33cf8a69`, already gives

\[
\langle\Pi\rangle_4=-\frac\pi Z\int_{\mathbb R^3}pF_\eta,
\quad F_\eta=(2+r\partial_r)\eta^4,
\quad Z=\int_{\mathbb R^5}\eta^4,\quad\Pi=p_r/r.\tag{1}
\]

Its receiver uses an infinity norm of the Riesz transform of the test
shape. The separate `RIESZ_PRESSURE_HMINUS1_SHARP_CONSTANT_AUDIT.md`,
version `eac1bed756998bf19679bdbd7c2f7745050a37e1`, already proves
`||p||_2<=||u||_4^2` for canonical pressure, with constant one.

The additional observation here is a physical swirl-gradient bound for
`||F_eta||_2`, including a radial orthogonality that improves a direct
triangle bound. Combining it with the physical energy law gives a
time-integrated pressure budget. The pressure identity and Riesz estimate
are reused, not claimed as new. This alternative requires a physical L4
velocity budget; it is not asserted to dominate the earlier receiver.

## 2. Precise setting and result

Let u be a real, smooth-through-the-axis, divergence-free axisymmetric
solution of unforced incompressible NS on R3, with viscosity `nu>0`, on
the compact time cell `[s,t]`, `h=t-s>0`. Let

\[
v=u^\theta,\qquad w=v e_\theta,\qquad\eta=v/r,\qquad
P=\langle\Pi-\eta^2\rangle_4.
\]

All norms below are physical R3 norms, except the explicitly lifted Z.
Use the canonical L2 pressure
`p=sum R_i R_j(u_i u_j)`, allowing an additional spatial constant only
when it is removed before using its L2 norm. A nonconstant harmonic
pressure addition is not included. One concrete sufficient regularity
class is `u in C([s,t];H5(R3)) intersect C1([s,t];H3(R3))`, with nonzero
swirl; the lift and pressure regularity are supplied by the reviewed
CONTINUATION source `c749d77d22252b49b374e3250595a7a5b9418d18`.
The estimates below need fewer derivatives, but no blanket extension to
arbitrary weak solutions is asserted.

Suppose numerical bounds, valid on this same cell and solution, give

\[
\|\eta(\tau)\|_\infty\le M,\qquad Z(\tau)\ge z>0,
\qquad \|u(s)\|_2^2\le K_0,
\qquad \int_s^t\|u(\tau)\|_4^4\,d\tau\le A_4.
\]

Here `K0` is the squared velocity norm, **twice** the usual kinetic
energy. Then

\[
\boxed{|\langle\Pi\rangle_4|
\le\frac{4\pi M^3}{z}\|u\|_4^2\|\nabla w\|_2,}\tag{2}
\]

and the pressure/swirl negative-part action obeys

\[
\boxed{\int_s^t P_-(\tau)\,d\tau
\le\frac{4\pi M^3}{z}\sqrt{\frac{A_4K_0}{2\nu}}+hM^2.}\tag{3}
\]

In particular, an independently supplied uniform bound
`||u(tau)||_4<=U4` gives the explicit cap

\[
\boxed{\int_s^t P_-
\le\frac{4\pi M^3 U_4^2}{z}
\sqrt{\frac{hK_0}{2\nu}}+hM^2.}\tag{4}
\]

These are upper bounds for an unfavorable source, not positive pressure
credits. A fixed source cap can be used as a lower signed mass by
`integral P>=-cap`. The actual pressure, swirl, normalizer, and energy
must belong to one trajectory throughout the chosen cell.

## 3. Physical norm identity and the factor four

For an axisymmetric swirl vector, angular differentiation gives

\[
\|\nabla w\|_2^2
=\int_{\mathbb R^3}[(\partial_rv)^2+(\partial_zv)^2+\eta^2].\tag{5}
\]

The radial cross term vanishes:

\[
\int_{\mathbb R^3}(\partial_rv)\eta
=2\pi\int_{\mathbb R}\int_0^\infty v_r v\,dr\,dz=0.\tag{6}
\]

For a smooth compact swirl this follows by integrating `(v^2)_r/2`;
`v(0,z)=0` is the regular-axis condition. General w in the stated class
follows by smooth compact axisymmetric approximation in H1. Both factors
`v_r` and `v/r` converge in L2 by (5), so the cross pairing converges.
Equivalently, one may use radial and axial cutoffs and then the finite
L2 quantities in (5). No boundary value at infinity is assumed from
pointwise decay alone.

As `r eta_r=v_r-eta`, the pressure test is

\[
F_\eta=\eta^3(4v_r-2\eta).
\]

Equations (5)--(6) therefore prove

\[
\begin{aligned}
\|F_\eta\|_2^2
&\le M^6\|4v_r-2\eta\|_2^2\\
&=M^6(16\|v_r\|_2^2+4\|\eta\|_2^2)
\le16M^6\|\nabla w\|_2^2.\tag{7}
\end{aligned}
\]

The intermediate equality uses physical R3 measure. The corresponding
cross term in R5 does not vanish and cannot replace (6).

For completeness, at each nonzero Fourier frequency the matrix
`xi tensor xi/|xi|^2` has Frobenius norm one. Tensor Cauchy--Schwarz and
Plancherel yield

\[
\|p\|_2\le\|u\otimes u\|_2=\|u\|_4^2.
\]

Combining this existing estimate, (1), and (7) proves (2). No derivative
norm of pressure has been introduced.

## 4. Pairing and boundary justification without a Schwartz hypothesis

The physical test `V=(x1 eta^4,x2 eta^4,0)=r eta^4 e_r` satisfies
`div V=F_eta` and

\[
\|V\|_2\le M^3\|w\|_2.
\]

In cylindrical components its radial, axial, and angular derivatives
are respectively `eta^3(4v_r-3eta)`, `4eta^3 v_z`, and `eta^4`.
Thus V is in H1 whenever w is in H1 and eta is bounded. Pairing the
distributional pressure gradient with this H1 test gives
`<grad p,V>=-integral pF_eta`; compact cutoff limits hold in H1 and L2.
In the stated H5 continuation class the pairing agrees with the ordinary
lifted integral: Pi is bounded, Z is finite, and

\[
\int_{\mathbb R^5}\Pi\eta^4
=2\pi^2\int r^2 p_r\eta^4\,dr\,dz
=\pi\int_{\mathbb R^3}\nabla p\cdot V.
\]

This records the factor pi rather than silently identifying the two
spatial measures. The test is regular at the axis and its H1 cutoff
argument needs no weighted spatial moment. The source remains unchanged
by a spatial pressure constant; the canonical representative is used for
the norm estimate. More explicitly, eta is in physical L2 by (5), so
bounded eta gives eta cubed in L2. Thus V and F_eta are also in L1 by
Cauchy--Schwarz, and a compact cutoff in `integral div V` gives
`integral F_eta=0`, justifying the constant-pressure cancellation.

## 5. Time integration and physical energy

The swirl projection is bounded on H1. For example, reflection through
a meridional plane defines an H1 isometry S with `w=(u-Su)/2`; it is
the orthogonal swirl projection on axisymmetric vectors. Consequently
`||grad w||_2<=||grad u||_2`. The unforced energy law gives

\[
\|u(t)\|_2^2+2\nu\int_s^t\|\nabla u\|_2^2
=\|u(s)\|_2^2,
\qquad \int_s^t\|\nabla w\|_2^2\le\frac{K_0}{2\nu}.\tag{8}
\]

Since `P_-<=|<Pi>_4|+<eta^2>_4<=|<Pi>_4|+M^2`, temporal
Cauchy--Schwarz in (2) proves (3). The uniform L4 bound implies
`A4<=h U4^4`, proving (4). If an independent terminal lower bound for
`||u(t)||_2^2` is available, it may be subtracted from K0 in (8).

A nonnegative temporal weight psi also gives directly

\[
\int_s^t\psi P_-
\le\frac{4\pi M^3}{z}
\sqrt{\frac{K_0}{2\nu}\int_s^t\psi^2\|u\|_4^4}
+M^2\int_s^t\psi.\tag{9}
\]

This version may retain more of a Picone or moment-ceiling weight than
its maximum times the unweighted cap. It still requires the indicated
weighted velocity action. No independent square-root implementation or
generic source adapter is added here.

## 6. Sharpness, scaling, tests, and remaining gap

Equality in the tensor contraction is a rank-one Fourier condition; no
nonzero divergence-free finite-energy velocity extremizer is claimed.
The final inequality in (7) discards `12||eta||_2^2+16||v_z||_2^2`, so
it is strict for nonzero regular swirl. The constant four is a convenient
proved coefficient, not an asserted sharp global constant. Temporal
Cauchy--Schwarz is exact only when its two time factors are proportional.

Physical NS scaling gives degrees `M:2`, `z:3`, `K0:-1`, `A4:-1`,
`h:-2`, `U4:1/4`. Both terms of (3) consequently have degree two,
matching the time integral of P. The five-dimensional mass cannot be
replaced by a physical mass or an angular-reduced mass without restoring
its factor. The denominator degenerates as z approaches zero, and the
energy bound in this form degenerates as viscosity approaches zero.

```sh
python3 -B research/test_q5_pressure_action.py -v
python3 -B -OO research/test_q5_pressure_action.py -v
```

The exact tests independently integrate compact axisymmetric polynomial
fields, including sign-changing swirl, to check the zero radial cross
term, full vector-gradient norm and test-shape inequality. They also
check the physical/lifted pressure factor, tensor contraction, temporal
energy/Cauchy--Schwarz accounting and scaling. These finite controls are
not simulated NS solutions or independently enclosed trajectory budgets.
All five tests pass in normal and optimized Python (about 0.06 seconds
per suite); `git diff --check` is clean.

The energy law supplies the dissipation factor, but it does not by itself
supply M, z, or A4. Qualitative H5 continuation makes relevant quantities
finite and the normalizer positive; it does not certify useful numerical
values. This estimate closes an explicit pressure-debt interface only
conditionally. Compatible curvature, growth/compression, normalizer,
and horizon data are still needed for a strict Picone contradiction and
then a valid same-solution breakdown argument. No blow-up follows here.
