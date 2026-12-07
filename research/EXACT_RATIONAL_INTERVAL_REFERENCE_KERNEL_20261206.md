# Exact-rational reference interval kernel for certificate verification

**Status:** R1 reference arithmetic component; not a complete certificate verifier.
**Updated:** 2026-12-07.

## Supported semantics

- Closed intervals with exact `Fraction` endpoints; floats and booleans are rejected.
- Exact rational addition, subtraction, multiplication, division and integer powers.
- Three-valued interval ordering; ambiguous equality and truthiness fail closed.
- Outward-rounded square-root enclosures using integer square roots.
- Exact Arb endpoint conversion from dyadic mantissa/exponent pairs.
- Exact interval-product hulls for Arb endpoint balls.
- Exact-rational determinant enclosures for small interval matrices.
- P-significant-bit outward dyadic rounding and exact midpoint-radius ball encoding (`DyadicContext`, `RationalBall`).

The p-bit operations are an independent reference model. They are not a bit-for-bit reproduction of Arb's internal midpoint-radius rounding algorithm.

## Validation

The test suite contains **34 deterministic tests**. Direct execution and unittest module discovery run the same complete suite. Normal, optimized (`-O`) and docstring-stripped (`-OO`) runs are required. Tests include exact arithmetic, zero-crossing rejection, float-collision protection, Arb endpoint adapters, determinant enclosures, outward p-bit rounding, ties-to-even, square-root bounds and midpoint-radius containment.

## Scope limitations

This is not a replacement for Arb/FLINT and does not implement the full Arb API, transcendental functions, interval quadrature, eigenvalue isolation or the complete analytic inequalities in Appendix B. The exact determinant enclosure can be conservative because interval dependency is not removed. A determinant enclosure containing zero is inconclusive, not a proof of singularity.

The reference does **not** ingest or replay the Alpöge–Buckmaster certificate. It does not establish that the paper's published 128-bit computation has been reproduced. Before certificate replay, pin the exact FLINT/Arb version, inspect its endpoint and midpoint-radius rounding semantics, and differential-test each operation against that version.

## Related audit

`NS-41_INDEPENDENT_CERTIFICATE_VERIFIER_SOUNDNESS_AUDIT_20261207.md` records the binary64 endpoint-equality defect in the public verifier and its incomplete predicate coverage. The rational reference is intended to provide independent exact-endpoint checks; it does not itself repair the external verifier.

## References

- Arb documentation: https://flintlib.org/doc/arb.html
- Arf documentation: https://flintlib.org/doc/arf.html
- Fredrik Johansson, “Arb: efficient arbitrary-precision midpoint-radius interval arithmetic,” ACM Transactions on Mathematical Software (2017), https://doi.org/10.1145/3110260.3110270
- Alpöge–Buckmaster source repository: https://github.com/tristanbuckmaster/navier-stokes
