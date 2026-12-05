# Quantitative strain-excess moment hierarchy

**Date:** 2026-12-05  
**Status:** conditional necessary inequalities derived from the periodic-profile vorticity identity; not a profile construction or blow-up theorem.  
**Scope:** smooth, decaying, similarity-time-periodic unforced 3D profiles satisfying `VORTICITY_PROFILE_ENSTROPHY_BALANCE.md`.

## 1. Exact weighted mean constraint

Let `Omega = curl W`, `S = (grad W + grad W^T)/2`, and let the overbar denote the average over one similarity period. The vorticity identity is

\[
\overline{\int \Omega\cdot S\Omega\,dy}
=\nu A+\frac14 B,
\qquad A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}>0.
\]

Write `lambda(s,y) = lambda_max(S(s,y))`. The Rayleigh quotient gives
`Omega . S Omega <= lambda |Omega|^2`, hence

\[
\overline{\int (\lambda-\tfrac14)|\Omega|^2\,dy}\ge \nu A.
\]

This is a weighted integral statement. It does not imply a pointwise lower bound on `lambda`, nor that the positive strain excess occupies a set of prescribed volume.

## 2. A hierarchy of positive-part moments

For every real `q >= 1` and every `delta > 0`, convexity of `x -> (x_+)^q` gives the supporting-line inequality

\[
(x_+)^q\ge q\,\delta^{q-1}x-(q-1)\delta^q
\quad (x\in\mathbb R).
\]

Apply this with `x=lambda-1/4`, multiply by `|Omega|^2`, integrate over space and one period, and use the weighted mean constraint. The result is

\[
\boxed{\quad
\overline{\int (\lambda-\tfrac14)_+^q|\Omega|^2\,dy}
\ge q\nu A\,\delta^{q-1}-(q-1)B\,\delta^q.
\quad}
\]

For `q>1`, the right side is maximized at `delta=nu A/B`. Therefore

\[
\boxed{\quad
\overline{\int (\lambda-\tfrac14)_+^q|\Omega|^2\,dy}
\ge \frac{\nu^q A^q}{B^{q-1}}.
\quad}
\]

The same optimized inequality for `q=1` is simply the original first-moment constraint. Equivalently, under the probability measure `|Omega|^2 ds dy /(SB)`, Jensen gives

\[
\mathbb E[(\lambda-\tfrac14)_+^q]
\ge \left(\frac{\nu A}{B}\right)^q.
\]

The supporting-line derivation is useful computationally because it yields a family of rational lower bounds at any chosen positive `delta`, without evaluating fractional powers.

## 3. Interpretation

- Every admissible profile must carry a quantitatively nonzero vorticity-weighted high-strain tail at every moment order `q >= 1`.
- Increasing `q` increasingly penalizes concentration into high positive strain values, but the lower bound also depends on the profile's ratio `A/B`.
- A certified upper bound for any one of these positive-part moments below its lower bound excludes that candidate from this profile class.
- The estimate does not bound the unweighted spatial measure of the high-strain set; vorticity may concentrate where strain is large.
- The inequality is necessary only. It neither constructs a profile nor establishes the profile-to-initial-data implication.

## 4. Exact-rational companion

`check_periodic_profile_strain_excess_moments.py` checks the supporting-line bound, its optimizer, homogeneity under common scaling of `A` and `B`, and invalid inputs using exact rational arithmetic. These checks validate the algebraic implementation, not the analytic profile hypotheses or any numerical certificate.

Run:

```bash
python3 research/check_periodic_profile_strain_excess_moments.py
```
