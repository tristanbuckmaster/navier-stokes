# Floquet transverse-tail obstruction from the averaged momentum defect

**Date:** 2026-12-07
**Status:** exact conditional necessary condition; not a profile-existence or blow-up theorem.
**Parent:** `DSS_FLOQUET_PERIOD_AVERAGE_MOMENTUM_DEFECT_20261207_GPT62.md`.

## 1. Setup

Assume the degree-one averaged radial coefficient satisfies the Floquet-corrected identity
\[
(r\bar f)'=2\nu L_1\bar f-2(\bar n_1+\bar q_1')
-\frac2P(Q-I)f_0,
\qquad Q\in SO(3),\quad f(P,r)=Qf(0,r),
\]
and define the full-ball momentum defect with the normalization
\[
\bar M_R=-\frac{2\pi}{3}R^3(R\bar f(R))'.
\]
Then the exact decomposition is
\[
\bar M_R=-\frac{4\pi\nu}{3}R^3L_1\bar f(R)
+\frac{4\pi}{3}R^3(\bar n_1+\bar q_1')(R)
+\frac{4\pi}{3P}R^3(Q-I)f_0(R).
\tag{1}
\]

## 2. Necessary transverse-tail condition

Suppose, along the same radii tending to infinity, the following three limits hold:
\[
\bar M_R\to0,\qquad
R^3L_1\bar f(R)\to0,\qquad
R^3(\bar n_1+\bar q_1')(R)\to0.
\tag{2}
\]
Since \(P>0\) is fixed, (1) implies
\[
\boxed{R^3(Q-I)f_0(R)\longrightarrow0.}
\tag{3}
\]
This is a necessary condition for simultaneous decay of the total defect and the two non-Floquet channels; it is not obtained from a bound on \(\bar f\) alone.

Let \(e\) be the rotation axis and write
\[
f_0=f_\parallel e+f_\perp,\qquad f_\perp\cdot e=0.
\]
For a rotation through a fixed angle \(\theta\not\equiv0\pmod{2\pi}\),
\[
|(Q-I)f_0|=2|\sin(\theta/2)|\,|f_\perp|.
\]
Consequently (3) is equivalent to
\[
\boxed{|f_\perp(R)|=o(R^{-3}).}
\tag{4}
\]
There is no corresponding restriction on \(f_\parallel\) from this monodromy channel, because \(Qe=e\).

## 3. Quantitative residual form

Without assuming the limits in (2), rearranging (1) gives the exact identity
\[
\frac{4\pi}{3P}R^3(Q-I)f_0(R)
=\bar M_R+\frac{4\pi\nu}{3}R^3L_1\bar f(R)
-\frac{4\pi}{3}R^3(\bar n_1+\bar q_1')(R).
\tag{5}
\]
Thus any certified bounds on the three quantities on the right immediately give a certified bound on the transverse Floquet tail. Conversely, a lower bound on \(R^3|f_\perp|\) forces a nonzero contribution to at least one of the total defect, viscous channel, or nonlinear-plus-pressure channel. This is a three-channel alternative, not a claim that the individual terms cannot cancel.

## 4. Proof boundary and falsifiable use

- The result is conditional on the projected radial equation, its Floquet endpoint convention and the stated full-ball normalization.
- It does not establish (2) for any candidate profile.
- It does not allow the nonlinear and canonical-pressure terms to be estimated separately unless their actual definitions and tails are available.
- For a non-rotational orthogonal action, replace the axis decomposition by the orthogonal splitting into \(\ker(Q-I)\) and its complement; (3) controls only the component on which \(Q-I\) is injective.
- The actual candidate's symmetry matrix and phasewise coefficient must be recovered before applying (4).

**Conclusion:** a nontrivial rotational Floquet monodromy creates a sharp transverse far-field obligation: if the other two channels and the total momentum defect decay at the cubic scale, the phase-zero transverse degree-one coefficient must decay strictly faster than \(R^{-3}\). This is an auditable necessary condition that can be tested against a recovered certificate, without claiming profile existence or blow-up.
