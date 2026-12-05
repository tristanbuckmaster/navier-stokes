# Quantitative enstrophy concentration above a strain threshold

**Date:** 2026-12-05
**Status:** exact necessary inequality derived from the periodic vorticity-enstrophy identity.
**Scope:** same smooth, unforced, divergence-free periodic self-similar profile class as `PERIODIC_PROFILE_PEAK_STRAIN_EIGENVALUE_OBSTRUCTION.md`. This is not a profile construction or a blow-up theorem.

## 1. Setup

Let \(S=(\nabla W+\nabla W^{\mathsf T})/2\), \(\Omega=\nabla\times W\), and let the overbar denote the average over one similarity period and space-time integration over \(\mathbb R^3\). Set
\[
 A=\overline{\|\nabla\Omega\|_2^2},\qquad
 B=\overline{\|\Omega\|_2^2},\qquad
 \lambda(y,s)=\lambda_{\max}(S(y,s)).
\]
Assume \(A,B>0\), and that the averaged identity is justified:
\[
 \overline{\int \Omega\cdot S\Omega}
 =\nu A+\frac14 B.
\]
The Rayleigh quotient gives \(\Omega\cdot S\Omega\le\lambda|\Omega|^2\).

## 2. Threshold-excess inequality

For any real threshold \(c\), pointwise
\[
 (\lambda-c)|\Omega|^2\le(\lambda-c)_+|\Omega|^2.
\]
Combining the identity and Rayleigh bound yields
\[
 \boxed{
 \overline{\int (\lambda-c)_+|\Omega|^2}
 \ge \nu A+(\tfrac14-c)B.
 }
\]
In particular,
\[
 \boxed{
 \overline{\int (\lambda-\tfrac14)_+|\Omega|^2}\ge\nu A.
 }
\]
This is stronger in diagnostic content than merely asserting that the essential supremum of the principal strain exceeds \(1/4+\nu A/B\): it quantifies the enstrophy-weighted amount of strain excess required above every threshold.

## 3. A superlevel enstrophy-mass consequence

Suppose \(\lambda\le M\) almost everywhere, with \(M>c\), and define
\[
 E_c=\{(s,y):\lambda(s,y)>c\}.
\]
Then
\[
 \overline{\int_{E_c}|\Omega|^2}
 \ge \frac{\nu A+(\tfrac14-c)B}{M-c},
\]
whenever the numerator is positive. After division by \(B\), this gives a lower bound on the fraction of total period-averaged enstrophy that must lie in the superlevel region:
\[
 \frac{\overline{\int_{E_c}|\Omega|^2}}{B}
 \ge \frac{\nu A/B+\tfrac14-c}{M-c}.
\]
For \(c=1/4\), at least \(\nu A/[B(M-1/4)]\) of the averaged enstrophy must occur where the principal strain eigenvalue exceeds \(1/4\).

If the right side exceeds one, the proposed upper bound \(M\) is incompatible with the identity and the profile assumptions; this is a useful rejection certificate.

## 4. Candidate-profile use

A rigorous numerical enclosure of \(M\), together with rigorous enclosures of \(A/B\), can reject a candidate or force a minimum enstrophy mass above a chosen strain threshold. The calculation must enclose the full space-time domain or provide a justified tail bound. A finite-grid maximum alone is not an essential-supremum certificate.

## 5. Limitations

- The result is necessary, not sufficient, for a profile or singularity.
- It does not establish existence of any candidate profile.
- The space-time average and all integrations by parts require the same decay, regularity and period assumptions as the source identity.
- It does not resolve matching to smooth finite-energy initial data.
