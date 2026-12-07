# Sharp energy bound for the finite-energy pressure quadrupole

Date: 2026-12-07  
Task: NS-52  
Evidence: R1 algebraic bound with exact-rational regression. The far-field expansion itself remains conditional on the compact-support (or stronger weighted-tail) hypotheses of NS-51.

## Statement

Let \(u\in L^2(\mathbb R^3;\mathbb R^3)\), and define the integrated quadratic stress
\[
S=\int_{\mathbb R^3}u(x)\otimes u(x)\,dx,\qquad
E=\frac12\|u\|_2^2=\frac12\operatorname{tr}S.
\]
Then \(S\) is positive semidefinite. For every unit vector \(\omega\),
\[
0\le \omega^TS\omega\le\operatorname{tr}S=2E.
\]
Consequently the degree-two angular numerator satisfies the sharp PSD-tensor bound
\[
\boxed{|3\omega^TS\omega-\operatorname{tr}S|\le 2\operatorname{tr}S=4E.}
\]
Under the compact-stress far-field expansion of NS-51, this gives
\[
\boxed{|p_2(r\omega)|\le\frac{E}{\pi r^3}}
\]
for the leading quadrupole term. For a smooth finite-energy Navier–Stokes solution, the energy inequality \(E(t)\le E(0)\) makes this coefficient bound uniform in time wherever the corresponding multipole expansion is justified.

## Proof

For any \(\omega\in S^2\),
\[
\omega^TS\omega=\int (u(x)\cdot\omega)^2dx\ge0.
\]
Extend \(\omega\) to an orthonormal basis \((\omega,e_2,e_3)\). Then
\[
\operatorname{tr}S=\omega^TS\omega+e_2^TSe_2+e_3^TSe_3,
\]
and the last two terms are nonnegative. Thus \(\lambda:=\omega^TS\omega\in[0,\operatorname{tr}S]\). The affine function \(3\lambda-\operatorname{tr}S\) ranges from \(-\operatorname{tr}S\) to \(2\operatorname{tr}S\), proving the bound. Since \(\operatorname{tr}S=2E\), the right side is \(4E\). Dividing by \(4\pi r^3\) gives \(E/(\pi r^3)\).

The bound is optimal over the cone of positive-semidefinite tensors: a rank-one tensor \(S=\operatorname{diag}(m,0,0)\) and \(\omega=e_1\) attain \(2m\). This equality statement is an algebraic PSD extremizer; it is not asserted to be attained by a nonzero smooth compactly supported divergence-free velocity. Indeed, exact rank-one integrated stress would force the velocity to be parallel to one fixed direction almost everywhere, which is incompatible with nonzero compact support and incompressibility.

## Navier–Stokes consequence and limitation

For compactly supported stress, NS-51 identifies
\[
p_2(r\omega)=\frac{3\omega^TS^\circ\omega}{4\pi r^3},
\qquad S^\circ=S-\frac{\operatorname{tr}S}{3}I,
\]
up to an \(O(r^{-4})\) remainder. The estimate above controls this leading term solely by total kinetic energy and is uniform along any energy-bounded trajectory. It is a far-field pressure constraint, not a bound on the local pressure gradient or vortex stretching near a possible singularity.

Viscosity instantly destroys compact support in general. Therefore NS-51's compact-support remainder cannot be silently applied at positive times to arbitrary Navier–Stokes solutions. Extending the full multipole expansion requires explicit weighted-tail and local regularity assumptions; the energy bound on \(S\) itself needs only \(u\in L^2\).

## Validation

Run `python3 research/test_ns52_energy_bound_pressure_quadrupole.py -v`. The checker verifies the exact rational extremal and isotropic cases and tests the inequality on rational PSD diagonal tensors and rational unit directions.
