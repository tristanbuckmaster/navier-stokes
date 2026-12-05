# Periodic resolvent hierarchy for far-field coefficients

**Date:** 2026-12-05  
**Status:** coefficient-level lemma under a differentiated asymptotic expansion; not an existence or blow-up theorem.  
**Purpose:** extend the cubic periodic resolvent to every higher homogeneous velocity coefficient.

## 1. Expansion and similarity drift

Suppose a profile admits a differentiated expansion
\[
W(s,r\theta)\sim\sum_{m\geq1}r^{-m}U_m(s,\theta),
\qquad
q(s,r\theta)\sim\sum_{j\geq1}r^{-j}Q_j(s,\theta).
\]
For a coefficient \(r^{-m}U_m(s,\theta)\),
\[
\left(\frac12+\frac12y\cdot\nabla\right)(r^{-m}U_m)
=\frac{1-m}{2}r^{-m}U_m.
\]
The leading coefficient \(U_1\) is therefore drift-resonant: its order equation is \(\partial_sU_1=0\) when no other order-\(r^{-1}\) term is present. This recovers stationarity of the leading \(r^{-1}\) tail.

## 2. Higher-order coefficient equation

At order \(r^{-m}\), collect all pressure, viscosity, and nonlinear terms other than the similarity drift into a forcing \(F_m(s,\theta)\). For the standard power expansion, its structure is
\[
F_m=-\nabla(r^{-(m-1)}Q_{m-1})
+\nu\Delta(r^{-(m-2)}U_{m-2})
-\sum_{a+b+1=m}(r^{-a}U_a\cdot\nabla)(r^{-b}U_b),
\]
with absent or inadmissible lower-index terms omitted. Then
\[
(\partial_s-\lambda_m)U_m=F_m,\qquad
\lambda_m=\frac{m-1}{2}>0,\quad m\geq2.
\]
The displayed forcing is homogeneous of degree \(-m\). In particular, for \(m=3\), \(U_1=a=r^{-1}A\), and \(q_2=r^{-2}Q\),
\[
F_3=-\nabla(r^{-2}Q)+\nu\Delta a-(a\cdot\nabla)a,
\]
which is the cubic coefficient equation audited separately.

For \(m=2\), if the global pressure decay excludes an \(r^{-1}\) pressure monopole and there is no order-\(r^{-2}\) forcing, then \(F_2=0\). The relative-periodic equation \((\partial_s-\tfrac12)U_2=0\) has no nonzero admissible solution, so \(U_2=0\).

## 3. Unique periodic resolvent

For strictly \(P\)-periodic \(F_m\), the unique \(P\)-periodic solution is
\[
\boxed{\displaystyle
U_m(s)=-\int_0^\infty e^{-\lambda_m\tau}F_m(s+\tau)\,d\tau.}
\]
Indeed, differentiation and integration by parts give
\[
\partial_sU_m=F_m+\lambda_mU_m,
\]
hence \((\partial_s-\lambda_m)U_m=F_m\). The homogeneous difference is \(e^{\lambda_ms}K\), which cannot be periodic unless \(K=0\).

If \(R\) is a spatial isometry and
\[
F_m(s+P,y)=R F_m(s,R^{-1}y),
\]
the same integral preserves this relative-periodicity. The homogeneous mode is excluded because its norm grows by \(e^{\lambda_mP}\), while \(R\) preserves the norm.

For strict periodicity, the resolvent has the estimates
\[
\|U_m\|_{L^p_s(X)}
\leq\frac{1}{\lambda_m}\|F_m\|_{L^p_s(X)}
=\frac{2}{m-1}\|F_m\|_{L^p_s(X)},\quad 1\leq p\leq\infty,
\]
for a Banach coefficient space \(X\). In a Hilbert coefficient space its Fourier multiplier is
\[
\frac{1}{i\omega_n-\lambda_m},\qquad
\left|\frac{1}{i\omega_n-\lambda_m}\right|
=\frac{1}{\sqrt{\omega_n^2+\lambda_m^2}}
\leq\frac{2}{m-1}.
\]
The period mean satisfies \(\langle U_m\rangle_s=-2\langle F_m\rangle_s/(m-1)\).

## 4. Pressure angular resonances are handled by the same resolvent

For a pressure term \(r^{-(m-1)}Q_{m-1}(\theta)\),
\[
\Delta(r^{-(m-1)}Q)
=r^{-(m+1)}
\left[\Delta_{S^2}+(m-1)(m-2)\right]Q.
\]
The angular pressure operator therefore has a harmonic kernel at degree
\(\ell=m-2\), since \(\ell(\ell+1)=(m-1)(m-2)\). The first cases are the monopole at \(m=2\), dipole at \(m=3\), quadrupole at \(m=4\), and octupole at \(m=5\).

These pressure modes may require global matching and can make \(F_m\) time-dependent. They do not create a kernel for the velocity coefficient operator \(\partial_s-\lambda_m\) when \(m\geq2\). Once the pressure coefficient and lower-order fields are fixed, the relative-periodic velocity coefficient is uniquely determined by the resolvent.

## 5. Scope and remaining obligations

This is a triangular coefficient-solving lemma, conditional on the existence of a differentiated expansion and on a correctly determined pressure coefficient at each order. It does not prove that the expansion exists, that the pressure matching conditions hold, or that any candidate profile exists.

The exact-rational companion checks the Fourier multiplier and norm bound for integer similarity frequencies and orders \(m=2,\ldots,16\). It verifies scalar resolvent algebra only, not the Navier–Stokes coefficient equations or a blow-up construction.