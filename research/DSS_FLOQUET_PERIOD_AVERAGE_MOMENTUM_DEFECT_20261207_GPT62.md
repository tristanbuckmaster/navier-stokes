# Floquet-periodic correction to the period-averaged l=1 source identity

**Date:** 2026-12-07  
**Status:** exact conditional identity; no profile construction or blow-up conclusion.  
**Parent:** `DSS_L1_PERIOD_AVERAGED_PROFILE_SOURCE_IDENTITY_20261207_GPT62.md`.

## 1. Why ordinary period averaging is insufficient

The parent identity assumes ordinary periodicity, so that
\[
P^{-1}\int_0^P \partial_s f\,ds=0.
\]
For a profile periodic only up to a fixed orthogonal action, the degree-one coefficient instead obeys the Floquet boundary condition
\[
f(P,r)=Qf(0,r),\qquad Q\in SO(3).
\]
The time derivative therefore has the exact average
\[
\frac1P\int_0^P\partial_s f(s,r)\,ds
=\frac{(Q-I)f(0,r)}P.
\]
It is not legitimate to discard this term or to average in the laboratory frame as if the coefficient were periodic.

## 2. Corrected vector mode identity

Let the degree-one poloidal coefficient be vector-valued, with the radial mode equation (componentwise in a fixed laboratory basis)
\[
\partial_s f-\nu L_1f+n_1+\frac12(rf)_r+q_{1,r}=0,
\qquad L_1f=f_{rr}+\frac4r f_r.
\]
Assume the coefficients are integrable on one Floquet period and satisfy the boundary condition above. Define ordinary one-period averages by an overbar. Integrating exactly gives
\[
\frac{(Q-I)f(0,r)}P-\nu L_1\bar f+\bar n_1
+\frac12(r\bar f)' +\bar q_1'=0.
\]
Hence
\[
\boxed{
(r\bar f)'=2\nu L_1\bar f
-2(\bar n_1+\bar q_1')
-\frac2P(Q-I)f(0,r).
}
\tag{F}
\]
The last term is the Floquet boundary contribution. It vanishes precisely when the initial coefficient lies in the fixed subspace of Q (or when Q=I); it need not vanish merely because the profile is recurrent.

## 3. Full-ball momentum defect

For the same normalization as the parent note,
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))'.
\]
Substitution of (F) yields
\[
\boxed{
\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3L_1\bar f(R)
+\frac{4\pi}{3}R^3(\bar n_1+\bar q_1')
+\frac{4\pi}{3P}R^3(Q-I)f(0,R).
}
\tag{M}
\]
Thus there are three separate asymptotic gates: viscous, nonlinear-plus-pressure, and Floquet-monodromy. A tail estimate on the averaged profile alone cannot control the third term.

For a fixed rotation through angle \(\theta\) about axis e, write
\[
f(0,R)=f_\parallel(R)e+f_\perp(R),\qquad f_\perp\cdot e=0.
\]
Then
\[
|(Q-I)f(0,R)|=2|\sin(\theta/2)|\,|f_\perp(R)|.
\]
For fixed nonidentity Q, the Floquet contribution in (M) vanishes only if
\[
R^3|f_\perp(R)|\longrightarrow0.
\]
The axis component is invisible to this monodromy term. This is consistent with, and sharpens the scope of, the angle-dependent finite-dimensional criterion.

## 4. Co-rotating frame interpretation

If Q is a rotation with a chosen skew generator A satisfying \(e^{PA}=Q\), set
\[
F(s,r)=e^{-sA}f(s,r).
\]
Then F is P-periodic, but
\[
e^{-sA}\partial_s f=\partial_sF+AF.
\]
Consequently co-rotating averaging replaces the endpoint term by the averaged generator term \(A\bar F\) (with the other equation terms transformed consistently). It does not erase the Floquet contribution. For a general Q, the choice of logarithm A is not canonical; the endpoint formula (F) is canonical and avoids that ambiguity.

## 5. Scope and falsifiable use

- This is an exact integration identity conditional on the stated projected equation and Floquet boundary condition.
- It does not prove that a candidate profile has such a monodromy law, nor that its canonical pressure has the required tail.
- If the actual DSS symmetry convention uses Q^{-1}, a transpose, or an active/passive spatial action, derive the induced coefficient boundary condition from that convention before inserting Q in (F).
- The candidate's phasewise transverse coefficient must be measured at the same radius as the full-ball defect.
- The remaining decisive task is to compute the nonlinear-plus-canonical-pressure r^{-3} coefficient and the Floquet transverse r^{-3} coefficient together. Cancellation is possible algebraically but must be established from the PDE and profile constraints, not imposed.

**Conclusion:** ordinary periodic averaging is not a valid shortcut for a profile periodic only up to rotation. The exact Floquet endpoint term is a separate momentum-defect channel and must be included in any blow-up certificate audit.
