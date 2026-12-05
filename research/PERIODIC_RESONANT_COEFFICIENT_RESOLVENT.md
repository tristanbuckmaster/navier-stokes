# Periodic resolvent for the resonant cubic far-field coefficient

**Date:** 2026-12-05  
**Status:** coefficient-level lemma under a differentiated two-term far-field expansion; not a profile-existence or blow-up theorem.  
**Purpose:** remove an unnecessary stationarity assumption on the resonant pressure mode and solve the cubic coefficient equation for relative-periodic forcing.

## 1. Setup

Use the unforced backward similarity profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W,
\qquad \nabla\cdot W=0.
\]

Write \(r=|y|\), \(\theta=y/r\), and suppose, with differentiated remainders strong enough to match coefficients,
\[
W(s,r\theta)=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}),
\]
\[
q(s,r\theta)=r^{-2}Q(s,\theta)+o(r^{-2}).
\]
The leading \(r^{-1}\) coefficient equation gives \(\partial_s A=0\). The pressure coefficient is not automatically independent of \(s\); see Section 2.

All statements below are conditional on these expansions and on enough angular regularity to justify the coefficient equations. The known upper decay bounds alone do not imply the expansions.

## 2. The leading pressure equation leaves a time-dependent kernel

Taking the divergence of the velocity equation gives
\[
-\Delta q=\partial_iW_j\,\partial_jW_i.
\]
At order \(r^{-4}\), the homogeneous pressure coefficient satisfies
\[
-(\Delta_{S^2}+2)Q(s,\cdot)=G_A,\qquad
G_A=r^4\partial_i a_j\,\partial_j a_i,\quad a=r^{-1}A(\theta).
\]
Since \(A\) is independent of \(s\), the source \(G_A\) is independent of \(s\).

On spherical harmonics of degree \(\ell\), the operator has eigenvalue
\[
\ell(\ell+1)-2.
\]
Its kernel is exactly the degree-one space. Thus the non-kernel part of \(Q\) is fixed by \(A\), but the leading angular Poisson equation alone permits
\[
Q(s,\theta)=Q_\perp(\theta)+h(s)\cdot\theta,
\]
where \(h(s)\in\mathbb R^3\). The term \(r^{-2}h(s)\cdot\theta\) is harmonic for \(r>0\), and its gradient contributes at order \(r^{-3}\).

The global pressure representation and matching to the interior may determine \(h(s)\). It must not be declared time-independent solely from the leading angular Poisson equation. For a homogeneous divergence-free \(A\), the degree-one source compatibility follows from an annular flux identity. Write \(N=(a\cdot\nabla)a=\nabla\cdot(a\otimes a)=r^{-3}B(\theta)\). The boundary flux of \(N\) across a sphere is independent of its radius, so its integral over any annulus vanishes; radial integration then gives \(\int_{S^2}B\,d\theta=0\). This is the degree-one projection of \(G_A\), up to sign. It removes the Fredholm obstruction but does not remove the degree-one kernel.

## 3. The resonant cubic coefficient equation

The similarity-drift operator acts on a degree-\(-3\) term by
\[
\left(\frac12+\frac12y\cdot\nabla\right)(r^{-3}C)=-r^{-3}C.
\]
Matching the degree-\(-3\) terms gives
\[
\partial_s C-C+(a\cdot\nabla)a
=-\nabla(r^{-2}Q(s,\theta))+\nu\Delta a.
\]
Equivalently,
\[
(\partial_s-1)C=F(s,\theta),
\]
where the vector field \(F\), interpreted homogeneously with degree \(-3\), is
\[
F=-\nabla(r^{-2}Q(s,\theta))+\nu\Delta a-(a\cdot\nabla)a.
\]
All terms have the same homogeneity. If the resonant pressure coefficient \(h(s)\) varies, then \(F\) is time-dependent even though \(A\) is stationary.

The pressure Poisson equation makes \(F\) divergence-free. Indeed,
\[
\nabla\cdot F=-\Delta(r^{-2}Q)
-\partial_i(a_j\partial_j a_i)=0,
\]
using \(\nabla\cdot a=0\), the leading pressure equation, and \(\nabla\cdot\Delta a=0\).

## 4. Unique periodic resolvent

For a \(P\)-periodic forcing \(F\), the unique \(P\)-periodic solution of
\[
(\partial_s-1)C=F
\]
is
\[
\boxed{\displaystyle
C(s,\theta)=-\int_0^\infty e^{-\tau}F(s+\tau,\theta)\,d\tau.}
\]
Differentiating under the integral and integrating by parts gives
\[
C'(s)=F(s)+C(s),
\]
so \(C'-C=F\). The difference of any two solutions is \(e^sK(\theta)\), which cannot be periodic unless \(K=0\).

The same formula preserves discrete equivariance. If \(R\) is an isometry and
\[
F(s+P,y)=R F(s,R^{-1}y),
\]
then
\[
C(s+P,y)=R C(s,R^{-1}y).
\]
The homogeneous mode is again excluded because its norm grows by \(e^P\), whereas the isometry preserves the norm.

If \(F\) is independent of \(s\), the formula reduces to \(C=-F\), recovering the stationary-pressure special case. In general, replacing \(C\) by \(-F(s)\) is incorrect: it omits the \(\partial_s C\) term.

## 5. Consequences for estimates and verification

First suppose \(F\) is strictly \(P\)-periodic in a fixed coordinate frame. Periodicity then gives
\[
\boxed{\langle C\rangle_s=-\langle F\rangle_s.}
\]
For a Fourier mode \(F_n e^{i\omega_n s}\), the coefficient is
\[
C_n=\frac{F_n}{i\omega_n-1},\qquad
\left|\frac{1}{i\omega_n-1}\right|
=\frac{1}{\sqrt{1+\omega_n^2}}\leq1.
\]
Thus the resolvent is a contraction on periodic Bochner \(L^p_s\) spaces for \(1\leq p\leq\infty\), and on \(H^k_s\) when the angular coefficient space is Hilbert. It also preserves divergence-free fields because it acts only in \(s\).

If the profile is only relative-periodic, the ordinary period-average and Fourier statements require a compatible co-rotating frame or an invariant component. The equivariant integral formula in Section 4 remains valid without that identification.

The exact-rational companion checks the Fourier multiplier for integer modes, its norm bound, and the zero-mode identity. It verifies the scalar resolvent algebra only; it does not verify a Navier–Stokes profile, the pressure matching, or the assumed asymptotic expansion.

## 6. What remains to be proved

1. Derive a leading angular trace \(A\) and the differentiated \(r^{-3}\) expansion from the actual profile hypotheses or certificate.
2. Determine the degree-one pressure coefficient \(h(s)\) from the global pressure representation and interior matching.
3. Verify the required uniformity in similarity time and angle, including the differentiated little-o remainders.
4. Check the resulting \(C\) against discrete equivariance and the global matching conditions.
5. Only then insert the expansion into the renormalized cutoff-energy identity.

This resolves the coefficient ODE for time-dependent pressure forcing. It neither proves that a profile exists nor excludes one, and it does not establish finite-time blow-up.