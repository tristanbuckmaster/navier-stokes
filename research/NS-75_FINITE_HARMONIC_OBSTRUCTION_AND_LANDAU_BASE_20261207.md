# NS-75 — Finite-harmonic obstruction and the Landau homogeneous base

**Status:** analytical derivation with exact-rational regression passed (normal, `-O`, `-OO`)
**Scope:** stationary, homogeneous degree -1, axisymmetric Navier–Stokes profiles on \(\mathbb R^3\setminus\{0\}\).
**Classification:** rigorous obstruction for finite angular-polynomial ansätze; not a smooth-data blowup construction.

## 1. Coordinates and homogeneous ansatz

Let \(r=|x|\), \(c=\cos\theta=z/r\), and \(s=\sin\theta=\sqrt{1-c^2}\). Write an axisymmetric velocity as
\[
u=\frac1r\big(F(c)e_r+G(c)e_\theta+K(c)e_\phi\big).
\]
Incompressibility is
\[
F(c)=\frac{d}{dc}\big(sG(c)\big).
\]
Set \(H(c)=sG(c)\), so \(H'=F\).

The angular momentum is \(\Gamma=\rho u_\phi=sK(c)\). The standard axisymmetric equations for \(\Gamma\) and \(\eta=\omega_\phi/\rho\) are
\[
(u_\rho\partial_\rho+u_z\partial_z)\Gamma
=\nu(\partial_\rho^2-\rho^{-1}\partial_\rho+\partial_z^2)\Gamma,
\]
\[
(u_\rho\partial_\rho+u_z\partial_z)\eta
=\rho^{-4}\partial_z(\Gamma^2)
+\nu(\partial_\rho^2+3\rho^{-1}\partial_\rho+\partial_z^2)\eta.
\]

## 2. Homogeneous swirl is forced to vanish

For \(\Gamma=\Gamma(c)\),
\[
u_p\cdot\nabla\Gamma=-\frac{Gs}{r^2}\Gamma',
\qquad
(\partial_\rho^2-\rho^{-1}\partial_\rho+\partial_z^2)\Gamma
=\frac{s^2}{r^2}\Gamma''.
\]
Consequently
\[
\nu\Gamma''+\frac{G}{s}\Gamma'=0.
\]
Its general solution has
\[
\Gamma'(c)=C\exp\!\left(-\frac1\nu\int_0^c\frac{G(\xi)}{\sqrt{1-\xi^2}}\,d\xi\right).
\]
The exponential is strictly positive. Smoothness on the symmetry axis gives \(\Gamma(1)=\Gamma(-1)=0\). A nonzero \(C\) would make \(\Gamma\) strictly monotone, contradicting these equal endpoint values. Hence \(C=0\) and
\[
\boxed{\Gamma\equiv0.}
\]
This applies to every smooth homogeneous degree -1 axisymmetric stationary profile, not just a finite-mode truncation.

## 3. Meridional vorticity equation

With zero swirl,
\[
\omega_\phi=\frac{sF'(c)}{r^2},\qquad
\eta=\frac{F'(c)}{r^3}.
\]
The meridional transport term is
\[
u_p\cdot\nabla\eta
=-\frac{3FF'+HF''}{r^5}.
\]
The operator \(\partial_\rho^2+3\rho^{-1}\partial_\rho+\partial_z^2\) is the axisymmetric five-dimensional Laplacian. On \(r^{-3}F'(c)\), it gives
\[
\frac{(1-c^2)F'''-4cF''}{r^5}.
\]
Thus every smooth homogeneous no-swirl stationary profile must satisfy
\[
\boxed{
-3FF'-HF''
=\nu\big((1-c^2)F'''-4cF''\big),\qquad H'=F.
}
\]

## 4. Finite-harmonic obstruction

Suppose \(F\) is a polynomial of degree \(N\ge1\), with leading term \(a c^N\), \(a\ne0\). Then \(H\) has leading term \(a c^{N+1}/(N+1)\). The left side of the boxed equation has degree \(2N-1\), with leading coefficient
\[
-a^2N\left(3+\frac{N-1}{N+1}\right)
=-\frac{2a^2N(2N+1)}{N+1}\ne0.
\]
The right side has degree at most \(N-1\). Since \(2N-1>N-1\), equality is impossible. If \(N=0\), then \(F\) is constant and \(H'=F\); regularity of \(G=H/s\) at both axes requires \(H(1)=H(-1)=0\), which forces \(F=0\).

Therefore:
\[
\boxed{\text{No nonzero finite Legendre/polynomial angular expansion solves this homogeneous stationary class.}}
\]
The conclusion is stronger than the specific \(P_2\) witness audit: increasing a finite angular cutoff cannot produce an exact homogeneous stationary solution.

## 5. Exact infinite-mode comparison: Landau family

For \(A>1\), define
\[
F_A(c)=2\nu\left(\frac{A^2-1}{(A-c)^2}-1\right),
\qquad
G_A(c)=-\frac{2\nu\sqrt{1-c^2}}{A-c}.
\]
Then \(H_A=sG_A=-2\nu(1-c^2)/(A-c)\) and direct differentiation gives \(H_A'=F_A\). Moreover,
\[
F_A'=\frac{4\nu(A^2-1)}{(A-c)^3},\quad
F_A''=\frac{12\nu(A^2-1)}{(A-c)^4},\quad
F_A'''=\frac{48\nu(A^2-1)}{(A-c)^5}.
\]
Substitution yields the exact identity
\[
-3F_AF_A'-H_AF_A''
=\nu\big((1-c^2)F_A'''-4cF_A''\big)
=\frac{48\nu^2(A^2-1)(1-Ac)}{(A-c)^5}.
\]
This is the classical Landau homogeneous stationary profile on the punctured space. Its angular dependence is rational rather than polynomial.

For \(|c|\le1\) and \(A>1\),
\[
F_A(c)=2\nu\left[
\frac{A^2-1}{A^2}\sum_{n=0}^{\infty}(n+1)\left(\frac cA\right)^n-1
\right],
\]
so infinitely many angular coefficients are nonzero. This supplies an exact example explaining why finite polynomial truncations fail.

## 6. Interpretation and next mathematical step

- NS-65/66 finite-mode pressure-resonance cancellation is not a stationary Navier–Stokes profile construction.
- The stationary homogeneous axisymmetric class forces swirl to zero; its no-swirl meridional equation has no nonzero finite polynomial solution.
- The Landau family supplies an infinite-mode exact base, but it is singular at the origin, has a \(1/r\) tail and infinite kinetic energy. Distributionally it carries a point force at the origin. It is **not** an admissible smooth finite-energy unforced blowup solution.
- The next viable question is whether a Landau-like infinite-mode profile can be used only as an inner asymptotic, with a smooth core and finite-energy outer matching, or whether non-axisymmetric/time-dependent dynamics are essential.

No claim of finite-time blowup follows from this note. The result is a rigorous ansatz obstruction and a guide for choosing a better profile class.

## 7. Validation and literature context

The accompanying checker `research/test_ns75_landau_profile_harmonic_obstruction.py` passed all five tests under `python3 -B -W error -m unittest`, `python3 -B -O -W error -m unittest`, and `python3 -B -OO -W error -m unittest`. These are exact-rational pointwise/degree regressions; the leading-degree proof above supplies the all-degree argument.

The distributional point-force interpretation and the explicit Landau family are classical; see Korolev–Šverák, *On the large-distance asymptotics of steady state solutions of the Navier–Stokes equations in 3D exterior domains*, especially equations (3.1)–(3.5), https://doi.org/10.1016/j.anihpc.2011.01.003. In their normalization, `-Delta U + div(U tensor U) + grad P = beta(A) e_3 delta_0`. The present note uses viscosity-scaled velocity `nu U`, so the point-force coefficient scales by `nu^2`.
