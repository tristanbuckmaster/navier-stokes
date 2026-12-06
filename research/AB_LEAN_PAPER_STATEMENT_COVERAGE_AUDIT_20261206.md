# Alpöge–Buckmaster paper-to-Lean statement coverage audit

**Date:** 2026-12-06  
**Status:** source-level correspondence audit; not a refutation or independent verification of the blow-up claim.

## Scope and pinned source

Audited the public main-branch source files:

- README.md
- lean/README.md
- lean/NOTICE
- lean/Challenge.lean
- lean/CertificateChallenge.lean
- lean/ExtendedCertificateChallenge.lean
- lean/comparator.json
- lean/comparator-certificate.json
- lean/Solution.lean

The authors' README identifies Lean v4.33.1 with Mathlib, and says the patched package had not been rebuilt when the repository snapshot was assembled. The certificate data and the 128-bit Arb/FLINT interval verifier are not present in the repository.

## 1. What the formal profile-to-breakdown theorem states

Breakdown.PeriodicSimilarityProfileExists in lean/Challenge.lean assumes a smooth nonzero divergence-free profile solving the self-similar equation, periodic up to a linear isometry, with decay bounds through two spatial derivatives and a pressure-gradient decay bound.

BreakdownOnSpace states that for every positive viscosity there exists smooth compactly supported divergence-free initial data for which no solution can be both globally smooth on [0, infinity) x R^3 and uniformly bounded in kinetic energy.

The formal conclusion does not encode the paper's more quantitative description of its constructed solution: a finite blow-up time, the rate (T-t)^(-1/4), or convergence to the profile in similarity variables. Those are stronger descriptions in Theorem 1.1 of the paper, not fields of the BreakdownOnSpace proposition.

This is a statement-strength distinction, not by itself a defect in the central regularity implication: nonexistence of a global smooth bounded-energy solution is already a breakdown conclusion.

## 2. What the certificate-to-profile theorem states

extended_certificate_orbit in lean/ExtendedCertificateChallenge.lean concludes WeakPeriodicSimilarityProfileExists.

The weak-profile definition in lean/Challenge.lean records:
- a uniform-in-similarity-time L^6 bound on the velocity;
- a uniform-in-time L^2 bound on its weak gradient;
- a period-integrated L^2 bound on the weak second derivative;
- divergence-free and distributional profile-equation identities against compactly supported divergence-free test fields;
- discretely self-similar recurrence up to an isometry;
- nontriviality.

The paper's Theorem 7.1 describes a smooth profile close to the approximate profile, with explicit distance bounds and prescribed symmetries. The authors' lean/README.md explicitly notes that the formal statement stops at a weak profile and does not record closeness to the candidate or smoothness as a separate conclusion. The paper's Proposition 7.11 supplies the smoothness upgrade using regularity theory.

The formal proof routes differ by domain: the library has a weak-to-profile result for the torus, while the space conclusion is derived directly from a weak profile through breakdown_on_space_of_weak.

**Audit question:** independently inspect the weak-profile-to-breakdown proof and its uniqueness/energy hypotheses. Do not silently replace its actual assumptions by the paper's stronger smooth-profile statement.

## 3. Certificate assumptions and external computation

The certificate statement files define finite-dimensional parameter data, approximate profiles, pressure information, actuator fields, coercivity inequalities, residual bounds, and smallness conditions. The comparator-certificate.json names the theorem statements compared against Solution.lean and restricts permitted axioms to propext, Quot.sound, and Classical.choice.

The authors' lean/README.md reports thirteen differences between the formal certificate definition and the paper's Sections 7.1–7.3 definition. The README characterizes the formal definition as asking at least as much, but explicitly says this is a human comparison of definitions, not a formal statement. It also describes two Appendix B results proved in Lean but not named as Lean declarations in the paper: the multiplier inequality (Proposition B.1) and one-cell inequalities (Proposition B.4).

Crucially, Lean checks the formal proof objects and theorem statements. It does not check the absent numerical data. The Appendix B interval-arithmetic verification is external to Lean and is absent from the repository. Thus a successful lake build would not, by itself, establish that the unpublished certificate satisfies the numerical hypotheses.

## 4. Comparator boundary

lean/comparator.json compares:
- Breakdown.breakdown_on_space
- Breakdown.breakdown_on_torus
- Breakdown.breakdown_on_space_of_weak

lean/comparator-certificate.json compares the certificate orbit, multiplier density, azimuthal gain, stretch mean, multiplier inequalities, extended certificate orbit, and extended coercive clause.

The comparators' permitted-axiom lists are useful reproducibility controls, but they do not compare the paper PDF against the formal source, validate external interval arithmetic, or establish that a numerical artifact matches its published hash.

## 5. Required next checks

1. Pin the exact upstream Git commit and all Lean/Mathlib revisions.
2. Rebuild the patched package in a clean, resource-admitted environment; preserve complete logs and #print axioms/comparator outputs.
3. Independently read the proof of breakdown_on_space_of_weak and trace every use of weak profile bounds, local uniqueness, and energy control.
4. Produce a line-by-line table for Theorem 1.1, Theorem 7.1, Corollary 7.2, Proposition 7.11, and Appendix B, distinguishing theorem hypotheses, intermediate conclusions, and final conclusions.
5. When the numerical certificate and verifier are released, verify the published SHA-256, then independently reproduce all interval checks with outward-rounded arithmetic.
6. Keep the finite-time rate and similarity-profile convergence as paper-only conclusions unless a formal theorem is added or an independent derivation is recorded.

## Conclusion

The public Lean package documents a formal proof of a global smooth bounded-energy breakdown implication from a weak DSS profile, and a formal certificate-to-weak-profile implication. It does not formalize the external numerical certificate, its interval verifier, or every quantitative feature of the paper's finite-time construction. These boundaries are explicit in the authors' own documentation and should be preserved in all research claims.

This audit does not determine whether the certificate is valid or invalid and does not establish or refute Navier–Stokes blow-up.
