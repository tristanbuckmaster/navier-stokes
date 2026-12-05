# Audit: period-RMS enstrophy bound does not follow from the available moments

**Date:** 2026-12-05
**Status:** negative result; proposed Hölder step rejected before publication
**Scope:** time-integrability obstruction in an attempted strengthening of the periodic-profile amplitude estimate.

## 1. Proposed estimate under audit

The period-averaged profile identity gives
\[
\nu B+\frac14A=-\langle N(W)\rangle,
\quad A=\langle X^2\rangle,\quad B=\langle Y^2\rangle,
\]
with \(X=\|\nabla W\|_2\), \(Y=\|\Delta W\|_2\). Spatial interpolation gives
\[
|N(W(s))|\le C X(s)^{3/2}Y(s)^{3/2}.
\]

An attempted improvement was to infer
\[
\langle X^{3/2}Y^{3/2}\rangle
\stackrel{?}{\le} A^{3/4}B^{3/4}.
\]
This inference is false in general. Hölder with exponents 4/3 and 4 does not yield the right-hand side: the second factor becomes a sixth time moment of Y, not its second moment.

## 2. Concentration counterexample to the moment inequality

On a unit time interval, let X=Y=M on a measurable set of measure epsilon and X=Y=0 elsewhere. Then
\[
A=B=\epsilon M^2,
\qquad
\langle X^{3/2}Y^{3/2}\rangle=\epsilon M^3,
\]
whereas
\[
A^{3/4}B^{3/4}=\epsilon^{3/2}M^3.
\]
The ratio is \(\epsilon^{-1/2}\), which is unbounded as epsilon tends to zero. Thus no universal constant-one estimate of the proposed form follows from the two time-L2 moments alone. Smooth periodic approximations to these concentrated functions retain the unbounded ratio.

This is a time-concentration obstruction to the proposed inference, not a Navier–Stokes profile or a counterexample to the PDE theorem.

## 3. What remains valid

The pointwise-in-time spatial estimate remains valid under its stated smoothness and decay hypotheses. If \(X_* = \sup_s X(s)\), then
\[
\langle X^{3/2}Y^{3/2}\rangle
\le X_*^{3/2}\langle Y^{3/2}\rangle
\le X_*^{3/2}B^{3/4},
\]
where the last inequality is Jensen on normalized period measure. This uses the peak norm and does not yield the proposed RMS-only bound.

The previously derived peak-amplitude estimate in `PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md` is unaffected: it evaluates the exact pointwise identity at a time where X reaches its maximum, so no invalid time-Hölder step is involved.

## 4. Research implication

To obtain a genuine RMS estimate one needs additional time regularity or integrability, for example a justified bound on a higher time moment of X or Y, or a differential inequality controlling time concentration. Such an estimate must be derived from the profile equation rather than silently assumed.

The proposed RMS theorem is therefore withdrawn. The accompanying script records the elementary concentration obstruction as a regression check.
