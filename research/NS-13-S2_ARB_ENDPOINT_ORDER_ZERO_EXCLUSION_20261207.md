# NS-13-S2: certified Arb endpoint ordering, zero exclusion and equality

**Date:** 2026-12-07
**Base:** 46d9228346a602ae710140950bcc5fce87e4e619
**Branch:** research/NS-13-S2-arb-endpoint-order-zero-20261207
**Evidence:** R1 interval-semantics lemma with R2 exact-rational regression tests.
**Scope:** reference arithmetic for auditing the external Alpöge–Buckmaster certificate verifier; not a replay of Appendix B.

## 1. Problem

The external verifier represents the lower and upper endpoints of a custom interval as separate Arb balls. Converting each endpoint ball to an exact rational enclosure is not enough: the implementation must also prove that every represented lower endpoint is no larger than every represented upper endpoint. Otherwise the certificate input may not describe an ordered interval.

The same distinction matters for the verifier's nonzero and equality predicates. An interval being unequal to the zero singleton does not prove that it excludes zero, and equality of two non-point enclosures does not prove equality of the enclosed real endpoints.

## 2. Ordered-endpoint hull lemma

Let the lower endpoint be enclosed by \(L=[\ell_-,\ell_+]\), and the upper endpoint by \(U=[u_-,u_+]\), with exact rational endpoints obtained from outward Arb bounds.

A represented interval is certified valid for every admissible endpoint pair only if
\[
\ell_+\le u_-.
\tag{1}
\]
If (1) fails, the endpoint balls overlap or admit a reversed pair; the adapter rejects them.

When (1) holds, the exact rational interval
\[
J=[\ell_-,u_+]
\tag{2}
\]
contains every point in every admissible interval \([\ell,u]\), where \(\ell\in L\), \(u\in U\). Indeed,
\[
\ell_-\le\ell\le x\le u\le u_+
\]
for every such \(x\). It is the smallest closed interval containing the union of all admissible intervals.

The implementation now enforces (1) in the private endpoint-order helper before constructing (2). Equality at the boundary \(\ell_+=u_-\) is permitted; overlapping endpoint enclosures are not.

## 3. Strict zero exclusion

For the hull \(J=[j_-,j_+]\), every represented value is strictly nonzero only if
\[
j_->0\quad\text{or}\quad j_+<0.
\tag{3}
\]
The new Arb interval nonzero helper returns true only under (3). Thus intervals such as \([-1,1]\), \([0,1]\), and \([-1,0]\) are not certified nonzero. This is the required logic for a condition such as \(d_j\ne0\); comparing an interval object to the zero singleton is insufficient.

## 4. Exact endpoint equality

The new exact-endpoint comparison helper first validates both interval endpoint pairs. It returns true only if all four endpoint enclosures are singletons and the corresponding exact rational endpoints agree.

If any endpoint ball has nonzero width, the helper returns false, even when two enclosures have identical bounds. This is intentionally conservative: equality of two enclosures does not imply equality of the unknown real values they contain. No binary64 conversion or midpoint comparison is used.

## 5. Regression coverage

The exact-rational interval test suite adds tests for:

- Touching endpoint enclosures, which are valid, and overlapping endpoint enclosures, which are rejected.
- Strict positive and negative intervals, zero-crossing intervals, and intervals touching zero.
- Uncertain endpoint balls whose complete hull is nevertheless strictly positive.
- Exact endpoint equality and a distinct dyadic endpoint \(1+2^{-100}\) that aliases \(1\) under binary64 conversion.
- Identical non-point enclosures failing to establish exact endpoint equality.

The tests use a deterministic exact-dyadic fake-Arb interface. They validate the adapter contract and rational reasoning, not the runtime behavior of a particular python-flint/FLINT build.

## 6. Evidence boundary and next obligations

This is a conservative reference-kernel improvement. It does not patch the external certificate verifier, does not implement all Appendix B conditions, and does not establish that the unpublished certificate satisfies any condition. python-flint is not installed in the current X48 environment, so a live Arb differential test remains outstanding. The genuine certificate and its serialization/manifest also remain unavailable in the upstream repository.

Next steps: compare the adapter against a pinned python-flint version; map the helpers to the external verifier's exact interval representation; and only then propose a narrowly scoped upstream verifier patch. No conclusion about the validity of the Alpöge–Buckmaster theorem follows from this reference adapter.
