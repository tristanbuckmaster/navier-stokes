# Exact degreewise Floquet-gap criterion for the DSS pressure-value resolvent

Date: 2026-12-07
Task: NS-69
Evidence: R1 exact diagonal multiplier theorem; R2 exact-rational regression.
Scope: abstract scalar pressure-resolvent theorem. This is not a Navier–Stokes profile or blow-up construction.

## 1. Setup

Let \(P>0\), \(\omega_1=2\pi/P\), and let \(\mathcal H_\ell\) be the degree-\(\ell\) spherical-harmonic eigenspace on \(S^2\). Set
\[
x_\ell=\ell(\ell+1),\qquad L_\ell=1+x_\ell,\qquad a_\ell=2\ell+1.
\]
For each \(\ell\), let \(U_\ell:\mathcal H_\ell\to\mathcal H_\ell\) be unitary. Choose an orthonormal eigenbasis with
\[
U_\ell e_{\ell j}=e^{2\pi i\alpha_{\ell j}}e_{\ell j},
\qquad \alpha_{\ell j}\in[0,1).
\]
A coefficient satisfying the twisted boundary condition \(Q(s+P)=U_\ell Q(s)\) has Floquet frequencies
\[
\lambda_{\ell j n}=\omega_1(n+\alpha_{\ell j}),\qquad n\in\mathbb Z.
\]
Consider the scalar pressure-value equation
\[
Q_{\ell j}''-a_\ell Q_{\ell j}'=-H_{\ell j}.
\]

At a zero Floquet frequency, \(\lambda_{\ell j n}=0\), the equation requires \(H_{\ell j n}=0\). Fix the homogeneous constant gauge by setting the corresponding coefficient of \(Q\) to zero. All inverse estimates below are on the remaining nonzero-frequency modes. This compatibility condition is an independent requirement on any actual Navier–Stokes source.

Define the phase distance
\[
d(\alpha)=\operatorname{dist}(\alpha,\mathbb Z).
\]
For an invariant phase \(\alpha=0\), the zero mode is removed and the nearest retained frequency has magnitude \(\omega_1\). For a non-invariant phase, the nearest frequency has magnitude \(\omega_1d(\alpha)\). Thus define the exact degreewise nonzero Floquet gap
\[
\widehat d(\alpha)=
\begin{cases}
1,&\alpha=0,\\
d(\alpha),&\alpha\ne0,
\end{cases}
\qquad
\delta_\ell=\omega_1\min_j\widehat d(\alpha_{\ell j}).
\]
Then \(0<\delta_\ell\le\omega_1\). If the nonlinear source is known to be supported only on a proper subset of the monodromy eigenspaces, the minimum is taken only over source-active eigenspaces; this can improve the bound but must be proved from the PDE.

Write \(L^2_F\) for normalized \(L^2\) over one twisted period, and use the standard spherical Sobolev norm with degree weight \(L_\ell^{s/2}\).

## 2. Exact operator-norm theorem

For every real \(s,\sigma\), the gauge-fixed inverse on the nonzero modes has exact operator norm
\[
\boxed{
C_\sigma(U)=
\sup_{\ell\ge0}
\frac{L_\ell^{\sigma/2}}
{\delta_\ell\sqrt{a_\ell^2+\delta_\ell^2}}
}
\]
from \(L^2_F H^s(S^2)\) to \(L^2_F H^{s+\sigma}(S^2)\). In particular,
\[
\|Q\|_{L^2_F H^{s+\sigma}}
\le C_\sigma(U)\|H\|_{L^2_F H^s},
\]
and no smaller constant works. If the displayed supremum is infinite, the map is unbounded.

The derivative companion has exact norm
\[
\boxed{
C_\sigma^{D}(U)=
\sup_{\ell\ge0}
\frac{L_\ell^{\sigma/2}}
{\sqrt{a_\ell^2+\delta_\ell^2}}
}
\]
for \(H\mapsto Q'\).

### Proof

On a nonzero Floquet mode \(e^{i\lambda s}e_{\ell j}\), substitution gives
\[
Q_{\ell j n}=
\frac{H_{\ell j n}}{\lambda^2+i a_\ell\lambda},
\qquad
Q'_{\ell j n}=
\frac{H_{\ell j n}}{a_\ell-i\lambda}.
\]
Consequently
\[
\frac{|Q_{\ell j n}|}{|H_{\ell j n}|}
=\frac{1}{|\lambda|\sqrt{a_\ell^2+\lambda^2}},
\qquad
\frac{|Q'_{\ell j n}|}{|H_{\ell j n}|}
=\frac{1}{\sqrt{a_\ell^2+\lambda^2}}.
\]
The angular Sobolev gain contributes \(L_\ell^{\sigma/2}\). For fixed \(\ell\), both displayed multipliers are decreasing functions of \(|\lambda|>0\). By construction, the smallest retained frequency in that degree is exactly \(\delta_\ell\), and it is attained by an eigenphase and Fourier index. Parseval over the orthogonal Floquet and spherical-harmonic modes therefore gives the upper bounds. A single minimizing mode gives equality in each degree; taking the supremum over \(\ell\) gives the exact operator norms.

Since \(\delta_\ell\le\omega_1\), \(a_\ell\asymp 1+\ell\), and \(L_\ell^{\sigma/2}\asymp_\sigma(1+\ell)^\sigma\), with comparison constants depending only on \(P,\sigma\),
\[
\boxed{
C_\sigma(U)<\infty
\quad\Longleftrightarrow\quad
\sup_{\ell\ge0}
\frac{(1+\ell)^{\sigma-1}}{\delta_\ell}<\infty.
}
\]
Thus:
- No uniform gain sigma>1 is possible for any unitary monodromy, since delta_l<=omega_1 and the high-degree denominator grows only like 1+l.
- A full one-angular-derivative gain for \(Q\) is equivalent to \(\inf_\ell\delta_\ell>0\).
- Zero angular loss for \(Q\) is equivalent to \(\inf_\ell(1+\ell)\delta_\ell>0\).
- If \(\delta_\ell\gtrsim(1+\ell)^{-\tau}\), then the criterion permits gains \(\sigma\le1-\tau\).
- Super-polynomially small gaps can force losses larger than every fixed finite number of angular derivatives.

This is a necessary-and-sufficient criterion for the abstract scalar resolvent, not a claim that a particular Navier–Stokes profile realizes a specified gap sequence.

## 3. Recovery of the periodic, rational and irrational cases

### Periodic monodromy

If \(U_\ell=I\) for every degree, then every \(\delta_\ell=\omega_1\), after deleting the invariant \(n=0\) mode. For \(\sigma=1\), maximizing over \(x=\ell(\ell+1)\ge0\) gives
\[
C_1=
\max\left\{
\frac{1}{\omega_1\sqrt{1+\omega_1^2}},
\frac{1}{2\omega_1}
\right\}.
\]
This is the all-degree periodic pressure-value constant. The first endpoint is the degree-zero first temporal harmonic; the second is the high-degree limit.

### Rational spatial rotation

For rotation by \(2\pi p/q\), with \(p,q\) coprime, the degree-\(\ell\) phases are
\[
\alpha_{\ell m}=mp/q\pmod 1,\qquad -\ell\le m\le\ell.
\]
For \(q>1\),
\[
\delta_0=\omega_1,\qquad
\delta_\ell=
\omega_1\min\left\{
1,\min_{1\le m\le\ell}\|mp/q\|_{\mathbb R/\mathbb Z}
\right\}
\ge\frac{\omega_1}{q}\quad(\ell\ge1).
\]
Equality holds once \(\ell\ge q-1\), because a residue \(m\) inverse to \(p\) modulo \(q\) then occurs in the degree block. For \(q=1\), the monodromy is the identity and \(\delta_\ell=\omega_1\). The criterion therefore recovers the full one-derivative pressure-value gain for rational rotations, subject to compatibility on every exact invariant zero-frequency source mode.

### Irrational spatial rotation

For an irrational rotation number \(\rho\), the phases are \(m\rho\pmod1\). Define
\[
D_\ell(\rho)=\min_{1\le m\le\ell}\|m\rho\|_{\mathbb R/\mathbb Z}.
\]
Then
\[
\delta_0=\omega_1,\qquad
\delta_\ell=\omega_1D_\ell(\rho)\quad(\ell\ge1).
\]
Substitution into the exact norm formula gives
\[
C_\sigma(\rho)=
\max\left\{
\frac{1}{\omega_1\sqrt{1+\omega_1^2}},
\sup_{\ell\ge1}
\frac{(1+\ell(\ell+1))^{\sigma/2}}
{\omega_1D_\ell(\rho)
\sqrt{(2\ell+1)^2+\omega_1^2D_\ell(\rho)^2}}
\right\}.
\]
This is precisely the NS-59 small-divisor formula. Dirichlet approximation rules out every positive angular gain for \(Q\) under irrational rotation; zero-loss boundedness is equivalent to bad approximability.

## 4. Degree-zero phase: the constant-mode hypothesis is essential

For a general unitary \(U_0\), its degree-zero eigenphase need not be zero. If \(\alpha_0\ne0\), then
\[
\delta_0=\omega_1\operatorname{dist}(\alpha_0,\mathbb Z),
\]
not \(\omega_1\). The degree-zero contributions to the derivative and value norms are respectively
\[
\frac{1}{\sqrt{1+\delta_0^2}},
\qquad
\frac{1}{\delta_0\sqrt{1+\delta_0^2}}.
\]
As \(\alpha_0\to0\) through nonzero phases, the first tends to one and the second diverges. Hence a claimed uniform constant smaller than one for \(Q'\), or a uniform pressure-value bound for \(Q\), cannot hold over arbitrary degree-zero unitary phases.

For example, with \(\omega_1=1\) and \(\alpha_0=1/1000\), the squared degree-zero derivative multiplier is
\[
\frac{1}{1+10^{-6}}>\frac12.
\]
This exceeds the squared constant \(\max\{1/(1+\omega_1^2),1/3\}=1/2\) that applies when the degree-zero twist fixes constants. The pressure-value multiplier is approximately \(1000\).

A physical spatial orthogonal rotation fixes constant spherical harmonics, so \(U_0=I\). In that case \(\delta_0=\omega_1\), and the NS-57 derivative estimate is recovered. The general theorem makes this hypothesis explicit rather than silently extending the physical-rotation conclusion to every unitary in the commutant.

## 5. Navier–Stokes implications and remaining obligations

This theorem unifies the scalar spectral information needed for periodic, rationally twisted and irrationally twisted DSS pressure reconstruction. It also identifies the exact datum a candidate profile must supply: its degreewise nonzero Floquet gap sequence \((\delta_\ell)\), together with source compatibility on every invariant zero-frequency mode.

The next proof obligations are:

1. Determine the actual monodromy spectrum of the candidate profile, with certified phase or gap bounds.
2. Prove that the nonlinear pressure source vanishes on every exact invariant zero-frequency mode.
3. Establish the required angular Sobolev regularity of the source in the same profile and coordinate frame.
4. Combine the scalar estimate with global Riesz-pressure reconstruction and core/outer matching.
5. Establish profile existence, stability, and smooth finite-energy initial-data reconstruction.

The exact operator norm does not establish any of these PDE obligations. It does not construct a profile, verify the Alpöge–Buckmaster certificate, or prove finite-time blow-up.

## 6. Validation

Run:
- python3 -B -W error -m unittest research.test_ns69_unitary_monodromy_gap_profile -v
- python3 -B -O research/test_ns69_unitary_monodromy_gap_profile.py
- python3 -B -OO research/test_ns69_unitary_monodromy_gap_profile.py

The checker uses exact rational arithmetic for finite phase lists, exact degreewise gap selection, modewise domination and sharpness, periodic and rational-rotation reductions, and the degree-zero counterexample. The all-degree norm and necessary-and-sufficient criterion follow from the analytic monotonicity and asymptotic comparison in the proof above.
