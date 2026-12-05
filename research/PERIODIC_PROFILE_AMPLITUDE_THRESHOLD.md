# A necessary amplitude threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** conditional analytic consequence of the periodic profile enstrophy identity and the 3D Gagliardo–Nirenberg inequality  
**Scope:** smooth, unforced 3D Navier–Stokes profile on R^3; not a blow-up construction.

## 1. Hypotheses and notation

Let W(s,y) solve the backward self-similar profile equation

\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+
\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]

Assume W is smooth, periodic in s, and decays sufficiently rapidly in y for all integrations by parts below. Define

\[
X(s)=\|\nabla W(s)\|_{L^2(\mathbb R^3)},\qquad
Y(s)=\|\Delta W(s)\|_{L^2(\mathbb R^3)}.
\]

The already-derived exact enstrophy identity is

\[
\tfrac12\frac{d}{ds}X(s)^2+\nu Y(s)^2+
N(W(s))+\tfrac14X(s)^2=0,
\]

where

\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]

## 2. Estimate the stretching term

Pointwise in s,

\[
|N(W)|\leq \int |\nabla W|^3\,dy
=\|\nabla W\|_3^3.
\]

The 3D Gagliardo–Nirenberg inequality gives a constant C_GN, independent of W and s, such that

\[
\|\nabla W\|_3
\leq C_{GN}\|\nabla W\|_2^{1/2}
\|\nabla^2 W\|_2^{1/2}.
\]

For rapidly decaying fields, the Fourier identity
\(\|\nabla^2 W\|_2=\|\Delta W\|_2\) holds (with the full Hessian norm). Thus

\[
|N(W(s))|\leq C_{GN}^3 X(s)^{3/2}Y(s)^{3/2}.
\]

For notational convenience set C=C_GN^3.

## 3. Evaluate at the maximum of enstrophy over one period

Since X(s)^2 is smooth and periodic, it attains a maximum at some s_*. At this point its derivative vanishes. If W is nontrivial, X_*=X(s_*)>0; the identity also forces Y_*=Y(s_*)>0. Consequently,

\[
\nu Y_*^2+\tfrac14X_*^2
=-N(W(s_*))
\leq C X_*^{3/2}Y_*^{3/2}.
\]

Put r=Y_*/X_*>0 and divide by X_*^2:

\[
\nu r^2+\tfrac14\leq C X_* r^{3/2}.
\]

Therefore

\[
X_*\geq \frac1C
\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]

The expression in parentheses has its unique minimum at
\(r^2=3/(4\nu)\), as follows by differentiating with respect to r. Substitution yields

\[
\boxed{
\max_s\|\nabla W(s)\|_2
\geq
\frac{\nu^{3/4}}{C_{GN}^3}
\left[
\left(\frac34\right)^{1/4}
+\frac{1}{\sqrt2\,3^{3/4}}
\right].
}
\]

This is a necessary lower bound on the peak profile enstrophy amplitude, conditional on the stated profile hypotheses and the chosen Gagliardo–Nirenberg constant.

## 4. Interpretation and limitations

- The identity rules out a nonzero periodic profile whose maximum \(\|\nabla W\|_2\) lies below this threshold.
- It does **not** rule out large profiles, prove that any profile exists, or establish that a profile generates a solution from smooth finite-energy initial data.
- The constant C_GN must be stated for the exact vector/Hessian norm convention used. The displayed threshold is not a numerical certified constant until a rigorous value of C_GN is supplied.
- This is a pointwise-at-maximum argument. It does not infer a pointwise estimate from the period-averaged identity.
- The result is complementary to the period-averaged negative-stretching condition: a candidate profile must both have sufficiently strong negative stretching and reach a minimum peak gradient amplitude.

## 5. Falsification/reproduction checklist

For a candidate profile, rigorously bound X(s), Y(s), and the cubic N(W(s)) over a full period. Verify periodic closure and the exact enstrophy identity. A certified upper bound for max_s X(s) below the displayed threshold, using a certified upper bound for C_GN in the same norm convention, would contradict the assumed nontrivial profile hypotheses. A profile above the threshold is not thereby validated.
