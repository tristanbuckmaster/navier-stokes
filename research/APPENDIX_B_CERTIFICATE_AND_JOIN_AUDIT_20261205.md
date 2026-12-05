# Appendix B certificate and proof-to-formalization audit — 2026-12-05

**Target:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026), especially Appendix B.
**Classification:** open verification objections and reproducibility gaps. This note does not establish that the claimed theorem is false.

## 1. Load-bearing dependency

The unforced blow-up claim proceeds through a nonzero periodic self-similar profile. The Appendix B cell-system data are the numerical/certificate input intended to establish the extended-certificate hypotheses. The Lean package proves conditional implications from CellSystemCondition to breakdown, but its own README and NOTICE say no certificate data are included and the interval-arithmetic verification is outside the formalization.

Therefore a Lean build alone cannot discharge the numerical hypothesis. Independent reproduction needs the actual certificate bytes, a complete manifest, and the Arb/FLINT interval verifier.

## 2. Certificate release and identity remain unresolved

The upstream repository README states that:
- the certificate is not included;
- only a hash is printed in the paper;
- the 128-bit Arb/FLINT interval computation is not included;
- the source of the paper is not included;
- the patched Lean package was not rebuilt when the repository was assembled.

As of 2026-12-05, upstream issues #8 and #9 remain open. Issue #8 asks for the hash algorithm, exact byte serialization, and complete file list. Without those, a later release cannot be unambiguously matched to the printed digest. Issue #9 reports that an independent 128-bit Arb/FLINT verifier with a controlled failure probe is ready, but the certificate is still not public and no release timeline is given.

Required release bundle:
1. Certificate file(s) and complete file manifest.
2. Named digest algorithm (e.g. SHA-256), exact serialization, canonical ordering, and per-file hashes.
3. Versioned schema and units for every field.
4. The independent interval-arithmetic verifier and exact python-flint/FLINT/Arb versions.
5. A clean reproducibility command and expected per-condition evidence output.
6. Rebuild of the patched Lean package from a clean checkout and comparator statement checks.

## 3. Appendix B.1 interface-join objection

Upstream issue #3 gives an axisymmetric test of the D term in (B.20). It takes, near the circle \(r=1,z=0\),
\[
D=\frac12+\frac{|z|}{4|y|},
\qquad [\partial_zD]_{z=0}=\frac1{2r}.
\]
The proposed integration by parts then has a plane contribution
\[
\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS.
\]
The issue describes a stream-function test
\[
\psi_\varepsilon=\varepsilon z\,
a((r-1)/\varepsilon)\,a(z/\varepsilon),
\]
with \(a\) an even bump and \(a(0)=1\). The asserted scaling is a positive surface contribution of order \(\varepsilon\) against bulk error \(O(\varepsilon^2)\), making the right side of (B.20) exceed the left for sufficiently small \(\varepsilon\).

This is an author/community issue report, not an independently reproduced proof in this repository. It is nevertheless a concrete counterexample candidate that must be resolved before accepting the Appendix B.1 multiplier inequality.

### Formal side

In lean/CellLayerChallenge.lean, the structure IsJoinedScalar imposes:
- matching time breaks for upper and lower spline pieces;
- plane_joins: equality across the plane for every derivative order o ≤ a.

This is stronger than merely having piecewise-defined upper/lower splines. The issue #3 author specifically notes that the order-one plane_joins condition rules out the displayed D. The audit question is whether the paper's certificate definition and Appendix B.1 hypotheses explicitly require the same join regularity, or whether the formal statement silently adds a condition that the written proposition needs but does not state.

### Required resolution

1. Locate every use of D and Z in the paper's (B.20) integration-by-parts identity.
2. Derive the distributional interface term for the actual spline chart and all upper/lower joins.
3. Verify whether the certificate schema forces matching first/second normal derivatives at every interface, especially y3=0.
4. Reproduce the axisymmetric test with interval arithmetic and a public bump specification.
5. Compare paper hypotheses, certificate fields, IsJoinedScalar, plane_joins, and the Lean theorem statement line by line.
6. If the paper already assumes the joins, document the exact passage and add a certificate-level test. If not, mark the proposition/certificate implication as unresolved pending correction.

## 4. Broader proof/formalization distinctions

The Lean README records several additional differences:
- The formal PeriodicSimilarityProfileExists hypothesis includes derivative and pressure-gradient decay bounds beyond the displayed paper assumption, justified there by an interior estimate and pressure recovery.
- The formal certificate definition is described as asking for at least as much as the paper's Sections 7.1–7.3, with thirteen definition-level differences.
- The formal statement of Theorem 7.1 stops at a weak profile and omits the closeness/smoothness conclusion stated in the paper; the formal route instead derives breakdown directly from a weak profile.
- The rate and convergence to the profile in Theorem 1.1 are not part of the formal statements.
- Appendix B.1 and B.4 statements are proved in the formalization but are not named as Lean declarations in the paper.

These differences may be mathematically reconcilable, as the README argues, but they need an explicit proof-to-formal correspondence table and independent review.

## 5. Current status and next decisive action

The certificate is still absent from the upstream repository; the independent verifier is ready but cannot be run on the real data. The D-term join objection is open and concrete. No full Lean build or certificate verification was run in this session because the certificate is missing and Moana/Kukulu admission is unavailable.

**Priority:** resolve the Appendix B.1 interface-join condition and obtain the actual certificate/manifest. Do not treat the unforced blow-up claim as independently verified until both are addressed.
