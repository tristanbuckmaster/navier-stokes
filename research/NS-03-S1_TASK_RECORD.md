# Task record — NS-03-S1

- **Parent:** NS-03, Lean theorem / manifest audit
- **Branch:** `research/NS-03-S1-time-periodic-profile-scaling-20261207`
- **Status:** `AUDIT_INCOMPLETE`; the conditional change-of-variables derivation is complete from the published Lean README, while exact source-line matching and the paper-to-Lean correspondence remain to be checked
- **Priority:** P0 (theorem-scope correctness)
- **Owner:** master research integration

## Objective

Translate the actual Lean hypothesis (W(s+P,y)=R W(s,R^{-1}y)) into physical variables and derive the exact time-space DSS law and norm exponents. Prevent the fixed-time spatial-DSS (L^p) obstruction from being applied to the similarity profile without an additional hypothesis.

## Acceptance criteria

1. State the precise similarity variables and the period-to-scale conversion.
2. Prove the physical time-space DSS identity by direct substitution.
3. Derive the (L^p) norm and gradient (L^2) scaling under the time shift.
4. Record the (L^p) tail integrability consequence of the (1/(1+|y|)) envelope for (p>3).
5. State the non-applicability of fixed-time spatial-DSS shell arguments to (W(s,cdot)).
6. Keep the energy-class and uniform lower-bound questions explicit.

## Evidence

- `NS-03-S1_TIME_PERIODIC_PROFILE_PHYSICAL_SCALING.md`
- `test_ns03_s1_similarity_scaling.py`

The test checks exact rational exponents and beta-integral factors only. It is not a proof of profile existence, the nonlinear fixed point, or the computer-assisted certificate.

## Next obligation

Compare this derivation line-by-line with the exact theorem statement and physical reconstruction in the paper and Lean files. In particular, determine whether the paper proves a uniform positive lower bound for (|
abla W(s)|_2), and audit the precise energy class of the reconstructed physical solution.
