# Alpöge–Buckmaster paper/formal statement correspondence: scope audit

Date: 2026-12-06
Status: source-level correspondence map from the authors' public repository; not an independent proof review and not certificate verification.

## 1. Pinned public source snapshot

Repository: https://github.com/tristanbuckmaster/navier-stokes
Files inspected on the public main branch:
- README.md
- lean/README.md
- lean/NOTICE
- lean/Challenge.lean
- lean/ExtendedCertificateChallenge.lean
- lean/CellLayerChallenge.lean
- lean/comparator.json
- lean/comparator-certificate.json
- lean/comparator-cell-layer.json
- lean/comparator-fractional-cell-system.json

The README identifies the paper snapshot as the 79-page 20 November 2026 version and Lean 4.33.1 with Mathlib. It explicitly says the certificate data and the 128-bit Arb/FLINT interval verifier are absent, and that the patched Lean package had not been rebuilt when that snapshot was assembled.

## 2. What the main formal conclusion actually says

In lean/Challenge.lean, BreakdownOnSpace quantifies over every positive viscosity and supplies smooth, compactly supported, divergence-free initial data for which there is no global smooth solution on [0,∞) with a uniform-in-time bounded kinetic-energy integral.

The IsSmoothSolution predicate explicitly encodes smooth velocity and pressure on the closed forward time half-line, the initial condition, the momentum equation for positive times, and incompressibility.

BreakdownOnTorus instead supplies smooth periodic divergence-free data and excludes a global smooth solution whose velocity retains the specified unit periodicity. The predicate does not impose a periodic pressure; this is deliberate in the statement.

These are global non-continuation conclusions. They are not themselves the paper's quantitative assertion of a (T-t)^(-1/4) gradient-L2 blow-up rate or convergence to a profile.

## 3. Theorem 1.1: smooth profile hypothesis versus weak-profile route

PeriodicSimilarityProfileExists requires:
- a nonzero smooth profile and smooth pressure;
- the exact self-similar profile PDE and divergence constraint;
- periodicity in similarity time modulo a linear isometry;
- decay of the profile and its first two spatial derivatives at rates (1+|y|)^(-1-j);
- pressure-gradient decay at rate (1+|y|)^(-3).

The formal breakdown_on_space and breakdown_on_torus theorems take this smooth-profile predicate.

The same file separately defines WeakPeriodicSimilarityProfileExists. It records measurable velocity/gradient/Hessian fields, weak-gradient identities, divergence-free structure, uniform L6 velocity and L2 gradient bounds, period-integrated L2 Hessian control, the distributional profile equation against compactly supported divergence-free spacetime tests, twisted periodicity, and nontriviality.

The formal theorem breakdown_on_space_of_weak derives BreakdownOnSpace directly from this weak-profile predicate. The README says the torus route first upgrades a weak profile to a profile using Breakdown.FarField.periodicLerayProfileExists_of_weak; the space route does not need to pass through that smooth-profile predicate to obtain the global breakdown conclusion.

## 4. Certificate chain and its exact limits

lean/comparator-certificate.json compares the statement module ExtendedCoerciveChallenge with Solution for nine named theorems, including certificate_orbit, extended_certificate_orbit, the multiplier-density and mode-weight statements, and the extended coercivity clause.

lean/comparator-cell-layer.json compares CellLayerTheorems with Solution for the three cell-layer breakdown theorems on space, torus, and both.

The authors' README explains that the formal certificate definitions impose thirteen additional or stronger requirements relative to the paper's Section 7 definitions. It also states that the formal extended_certificate_orbit conclusion records a weak profile, not the smoothness and closeness conclusions stated in paper Theorem 7.1. The paper obtains smoothness in Proposition 7.11 by regularity theory; the formal library separately contains a weak-to-profile route for the torus and a direct weak-to-breakdown route on space.

This is a difference in encoded intermediate conclusions, not by itself a demonstrated failure of the final global breakdown implication. The comparators are designed to check selected statement equivalences between challenge modules and Solution; they do not check paper-to-Lean semantic equivalence, certificate bytes, or the external interval verifier.

## 5. What is and is not formally represented

The public README explicitly distinguishes:
1. the formal global breakdown conclusions;
2. the paper's quantitative finite-time rate and profile convergence;
3. the finite certificate data and interval-arithmetic verification.

The formal theorem statements do not encode the quantitative (T-t)^(-1/4) rate or convergence to the profile. The certificate bytes and external verifier are not in the repository snapshot. A successful Lean build therefore cannot, on its own, certify the numerical certificate or those omitted quantitative conclusions.

## 6. Adversarial audit checklist

Before assigning a stronger evidence label, require:
- a pinned source commit and exact Lean/Mathlib toolchain;
- a clean rebuild of the patched package;
- comparator execution and axiom/dependency inspection;
- an explicit paper-to-formal map for each theorem used in the certificate chain;
- the released certificate bytes matching the published SHA-256;
- the complete Arb/FLINT verifier and reproducible outward-rounded interval checks;
- a proof that all paper-only quantitative conclusions follow from the formal statements plus the cited regularity and reconstruction results, if those conclusions are being claimed.

## 7. Conclusion

The formalization, as described by the authors, does encode a global breakdown consequence from a weak DSS profile on R3 and has a route to the torus conclusion. It does not encode every quantitative strengthening in Theorem 1.1, and it does not include the external numerical evidence required to instantiate the certificate hypothesis. The missing certificate/verifier remains the immediate reproducibility bottleneck.

No claim here validates or refutes the unforced blow-up theorem.
