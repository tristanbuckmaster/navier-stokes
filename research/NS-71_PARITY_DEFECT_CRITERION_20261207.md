# NS-71 — Exact parity-selection criterion for homogeneous pressure resonances

**Date:** 2026-12-07 UTC  
**Classification:** algebraic selection rule for arbitrary antipodal parity components; not a Navier–Stokes profile or blow-up construction.

## Statement

Let a pair of smooth homogeneous vector fields on the punctured exterior be
\[
U_j(r\omega)=r^{-j}a_j(\omega),\qquad
U_k(r\omega)=r^{-k}a_k(\omega),
\]
with integer indices \(j,k\ge1\). Do not assume either angular field has a definite antipodal parity. Decompose each Cartesian component into even and odd parts:
\[
a_j=a_j^++a_j^-,\qquad a_j^\pm(-\omega)=\pm a_j^\pm(\omega),
\]
and similarly for \(a_k\).

Set \(n=j+k\) and let
\[
S_{jk}=\partial_a\partial_b((U_j)_a(U_k)_b).
\]
The source is homogeneous of degree \(-n-2\). The radial Poisson resonance for a pressure term of degree \(-n\) occurs at spherical-harmonic degree \(L=n-1\), whose antipodal parity is \((-1)^{n-1}\).

Because two Cartesian derivatives preserve antipodal parity, a product of parity \(\epsilon\) and \(\eta\) can contribute to this resonant projection only if
\[
\epsilon\eta=(-1)^{n-1}.
\]
Thus:
- for even \(n\), only even/odd and odd/even pairings can contribute;
- for odd \(n\), only even/even and odd/odd pairings can contribute.

Writing \(\Pi_{n-1}\) for projection onto degree \(n-1\), the exact identity is
\[
\Pi_{n-1}S_{jk}
=\Pi_{n-1}\partial_a\partial_b
\sum_{\epsilon\eta=(-1)^{n-1}}
(U_j^\epsilon)_a(U_k^\eta)_b.
\]
All other parity products project to zero.

## Consequence and correction to interpretation

The NS-67 hypothesis \(a_j(-\omega)=(-1)^j a_j(\omega)\) is a sufficient structural condition that kills every resonant projection: the product parity is \((-1)^{j+k}=(-1)^n\), opposite to the resonant parity. It is not a consequence of homogeneity or incompressibility alone. A general homogeneous field has both parity sectors, and the resonance-compatible sector must be evaluated rather than discarded.

This criterion sharpens the audit: a proposed DSS/asymptotic expansion can be screened by computing only the resonance-compatible parity sector of each quadratic source before the full radial pressure inversion. If that sector vanishes for additional geometric reasons, the resonance is absent; if it does not, a logarithmic radial pressure correction may be required.

## Proof

Antipodal reflection sends each angular component to its reflected value. A product of parity \(\epsilon\) and \(\eta\) has parity \(\epsilon\eta\). Each Cartesian derivative reverses parity, so two derivatives preserve it. Spherical harmonics of degree \(L\) have parity \((-1)^L\). Orthogonality therefore annihilates every source component whose parity differs from \((-1)^{n-1}\). The identity follows by decomposing both factors into their even and odd parts. This argument is exact and independent of axisymmetry.

## Scope

- The statement is about the canonical quadratic pressure source on the punctured exterior.
- It identifies which parity sector can force the radial logarithmic resonance; it does not assert that the surviving projection is nonzero.
- Divergence-free constraints may further reduce or eliminate the surviving sector, but do not follow from parity bookkeeping.
- It does not solve the momentum equation, establish convergence of an infinite expansion, match a smooth finite-energy core, or prove blow-up.

## Exact regression

Run `python3 -B research/test_ns71_parity_defect_criterion.py`. The test checks all parity combinations and resonance degrees over an integer grid.

