# Rotating-DSS degree-one momentum trace: Floquet correction

**Date:** 2026-12-07
**Status:** exact conditional identity; no profile, certificate, or blow-up solution is constructed.
**Parent:** `DSS_L1_PERIOD_AVERAGED_PROFILE_SOURCE_IDENTITY_20261207_GPT62.md`.

## 1. Why ordinary period averaging is insufficient

The degree-one poloidal identity in the parent note assumes ordinary periodicity in similarity time. A discretely self-similar profile may instead recur up to a fixed spatial rotation. In that case its vector-valued degree-one coefficient is not periodic in the laboratory frame, and the averaged time derivative does not vanish.

Assume (Q\in SO(3)), (P>0), and the rotating recurrence
\[
W(s+P,y)=QW(s,Q^Ty),\qquad q(s+P,y)=q(s,Q^Ty).
\tag{1}
\]
For a fixed angular degree-one scalar harmonic (Y_a(\omega)=a\cdot\omega), define the radial coefficient vector
\[
f(s,r)=\frac{3}{4\pi}\int_{S^2}
       (W(s,r\omega)\cdot\omega)\,\omega\,d\omega.
\tag{2}
\]
The normalization follows from
\(\int_{S^2}(a\cdot\omega)\omega\,d\omega=(4\pi/3)a\).
Changing variables \(\omega=Q\eta\) in (2) gives the exact monodromy
\[
f(s+P,r)=Qf(s,r).
\tag{3}
\]
The corresponding degree-one coefficients of the radial nonlinear term and scalar pressure obey the same covariance, denoted (n(s+P,r)=Qn(s,r)) and (q_1(s+P,r)=Qq_1(s,r)).

## 2. Corrected one-period identity

Assume the smooth divergence-free degree-one poloidal projection is
\[
W_{1p}=f(s,r)(a\cdot\omega)\omega
       +g(s,r)\nabla_S(a\cdot\omega),
\qquad g=f+\frac r2\partial_rf,
\]
where vector notation means linearity in the coefficient vector. The projected radial equation is
\[
\partial_sf-\nu\left(f_{rr}+\frac4r f_r\right)
+n+\frac12(rf)_r+\partial_rq_1=0.
\tag{4}
\]
Define one-period averages by
\[
\bar f(r)=P^{-1}\int_0^P f(s,r)\,ds
\]
and similarly \(\bar n,\bar q_1\). Integrating (4) over exactly one period and using (3), not periodicity, yields
\[
\boxed{
(r\bar f)'=2\nu\left(\bar f''+\frac4r\bar f'\right)
-2(\bar n+\bar q_1')
-\frac2P(Q-I)f(0,r).
}
\tag{5}
\]
The last term is the Floquet boundary defect. It vanishes in the ordinary-periodic case (Q=I), recovering the parent identity. It must not be discarded for a general rotating-DSS profile.

For the full-ball degree-one poloidal defect
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))',
\]
equation (5) gives
\[
\boxed{
\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3\left(\bar f''+\frac4R\bar f'\right)
+\frac{4\pi}{3}R^3(\bar n+\bar q_1')
+\frac{4\pi}{3P}R^3(Q-I)f(0,R).
}
\tag{6}
\]
Thus decay of the nonlinear-plus-pressure source alone does not close the momentum-trace gate: the monodromy term needs its own asymptotic estimate.

## 3. What laboratory-frame Cesàro averaging detects

For a fixed radius, the values at successive recurrence phases are (Q^k f(s,r)). The finite Cesàro average is
\[
\frac1N\sum_{k=0}^{N-1}Q^k f
\longrightarrow \Pi_{\mathrm{Fix}(Q)}f,
\tag{7}
\]
where \(\Pi_{\mathrm{Fix}(Q)}\) is orthogonal projection onto the fixed subspace of (Q). This is the finite-dimensional mean-ergodic theorem for an orthogonal matrix (diagonalize over \(\mathbb C\); eigenvalues have unit modulus, and the Cesàro mean of \(\lambda^k\) tends to zero unless \(\lambda=1\)).

For a nonidentity rotation in three dimensions, the fixed subspace is its rotation axis. Therefore laboratory-frame averaging erases the transverse degree-one component, even when that component is nonzero at every phase. A vanishing averaged vector is not evidence that the phasewise momentum defect vanishes.

If the rotation has finite order (m), then (Q^m=I) and the profile is ordinarily periodic over (mP); averaging over that full period is legitimate. For an infinite-order rotation, (7) retains only the axis component.

## 4. Consequences and proof obligations

1. Determine whether the candidate recurrence is (W(s+P,y)=W(s,y)) or the rotated form (1). Do not conflate them.
2. In the rotated case, retain the explicit boundary term in (5), or formulate the equation in a co-rotating frame and include the induced angular-generator term.
3. Estimate (R^3(Q-I)f(0,R)) at the exact decay order required by (6); a bound (f=O(R^{-1})) is nowhere near enough by itself.
4. Compute the pressure in the same rotated frame and verify its covariance and gauge.
5. If using an (mP) superperiod, verify (Q^m=I) exactly rather than numerically approximating the angle.
6. Treat the result as a conditional mode identity, not as evidence that the authors' candidate profile satisfies the recurrence or tail hypotheses.

**Falsifiable next task.** Extract the precise symmetry action from the candidate profile theorem/certificate interface. If its recurrence is rotational, evaluate the monodromy coefficient in (6) from the stated tail data. If the theorem only establishes ordinary periodicity, record that and use the simpler parent identity.
