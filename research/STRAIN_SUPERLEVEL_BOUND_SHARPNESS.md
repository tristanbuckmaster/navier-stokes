# Sharpness of the strain-superlevel enstrophy bound

**Date:** 2026-12-05  
**Status:** exact consequence and sharpness limitation of the averaged vorticity identity; not a profile construction or blow-up theorem.

## Setup

Let
\[
d\mu(s,y)=\frac{|\Omega(s,y)|^2\,ds\,dy}{S B},
\quad B=\overline{\|\Omega\|_2^2}>0,
\quad A=\overline{\|\nabla\Omega\|_2^2}>0,
\]
where the bar denotes average over one similarity period and spatial integration. Put
\[
X=\lambda_{\max}(S)-\frac14,\qquad
\mu_0=\nu A/B.
\]
The averaged vorticity identity and Rayleigh's inequality imply
\[
\mathbb E_\mu[X]\ge\mu_0.
\]
Suppose a certified global bound gives \(X\le D=M-1/4\) almost everywhere.

## Tail-mass bound

For any \(0\le a<D\), let \(p=\mu\{X>a\}\). On the complement, \(X\le a\); on the event, \(X\le D\). Hence
\[
\mathbb E_\mu[X]\le a(1-p)+Dp.
\]
Combining with the lower mean yields
\[
\boxed{\quad
\mu\{\lambda_{\max}(S)>\tfrac14+a\}
\ge \frac{\mu_0-a}{D-a},
\quad 0\le a<\mu_0<D.
\quad}
\]
If \(a\ge\mu_0\), this argument gives no positive lower bound. If \(\mu_0\ge D\), the assumed profile and global cap are incompatible (strictly so when \(\mu_0>D\)); the equality endpoint needs separate equality-case analysis.

## Sharpness from information available

The bound is optimal among all probability distributions satisfying only \(\mathbb E X\ge\mu_0\) and \(X\le D\): the two-point distribution
\[
\mathbb P(X=a)=1-p_*,\qquad
\mathbb P(X=D)=p_*,
\qquad p_*=(\mu_0-a)/(D-a)
\]
has mean exactly \(\mu_0\) and attains equality. This is a measure-theoretic sharpness example, not a realizable Navier–Stokes profile.

Consequently, the first-moment superlevel estimate cannot be improved using only the averaged vorticity identity and a global principal-strain cap. A stronger profile-specific estimate must use additional structure: spatial regularity of strain, vorticity/strain alignment, differential constraints, pressure nonlocality, or a certified spatial/temporal profile.

## Why the higher-moment hierarchy does not automatically improve it

The supporting-line hierarchy gives
\[
\mathbb E_\mu[(X_+)^q]\ge \mu_0^q,\qquad q\ge1.
\]
The elementary upper bound from the same event split is
\[
\mathbb E_\mu[(X_+)^q]\le a^q(1-p)+D^q p.
\]
It therefore yields
\[
p\ge\frac{\mu_0^q-a^q}{D^q-a^q}.
\]
For \(q>1\) and \(0\le a<\mu_0<D\), convexity implies
\[
\frac{\mu_0^q-a^q}{D^q-a^q}
\le\frac{\mu_0-a}{D-a}.
\]
Thus this moment-only route is weaker than the sharp first-moment bound. The hierarchy remains useful for excluding a candidate when a certified upper bound on a particular moment is available, but it does not by itself strengthen the mass fraction estimate.

## Research consequence

The next useful target is not to increase the moment order again. It is to obtain an independent, rigorously justified relation between strain excess and spatial derivatives or vorticity geometry. Candidate routes include a Sobolev bound on \(\lambda_{\max}(S)\), a localized enstrophy flux inequality, or a quantitative alignment estimate. Any proposed estimate must retain the correct scaling and include pressure and cutoff errors.

## Verification

Run:
```bash
python3 research/check_strain_superlevel_sharpness.py
```
The companion script uses exact rational arithmetic to verify the two-point equality case and that the q-moment mass estimate is no stronger than the first-moment estimate for rational test inputs. It verifies algebra only, not profile existence.
