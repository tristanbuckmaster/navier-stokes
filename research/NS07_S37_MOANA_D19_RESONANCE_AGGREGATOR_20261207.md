# NS-07-S37 — Moana Kernel pack for the D19 order-19 pressure resonance

**Date:** 2026-12-07
**Parent:** NS-07
**Evidence:** R2 exact-rational aggregation scaffold with synthetic fixture only
**Target:** \((k,\ell,|m|,n)=(19,39,38,0)\)

## Motivation

The repository's D19/Floquet analysis identifies the first candidate-compatible zero-frequency odd pressure resonance at \((19,39,38,0)\). A model pair of divergence-free modes \((19,19,1)\) and \((20,19,-1)\), at radial orders \(9\) and \(10\), has a nonzero exact angular coupling. That model result does not establish the complete order-19 source coefficient for the actual profile.

The new Moana Kernel pack `navier_stokes.d19-order19-pressure-resonance` provides a fail-closed exact-rational aggregator for a supplied list of already-derived, symmetrized mode-pair coupling coefficients and profile amplitudes.

## Pack contract

For each supplied pair, the verifier checks:
- radial orders add to 19;
- azimuthal indices add to 38;
- log-frequency indices add to zero;
- each mode satisfies \(m=19j\) and \(n\equiv j\pmod 2\);
- each angular mode satisfies \(\ell\ge |m|\);
- coupling and amplitudes are canonical Gaussian rationals.

It computes the exact complex sum \(S\), the squared modulus \(|S|^2\), and compares it with a supplied absolute tail-error bound \(E\). Conditional nonvanishing is reported only when the caller declares the finite mode list complete and \(|S|^2>E^2\).

## Fail-closed evidence boundary

The pack explicitly does not:
- derive the angular coupling integrals;
- validate profile coefficients or their hashes;
- independently prove that the mode-pair list is complete;
- validate the omitted-mode tail bound;
- verify a signature or the external Appendix B certificate;
- claim a Navier–Stokes blow-up theorem.

The bundled fixture is synthetic and uses the normalized target-harmonic model-pair coefficient \(J/N=6403/210\) only to test arithmetic. The separate unnormalized stress moment \(J=60474625179628676606590976/550302524703764553262917375\) is not used as the coefficient. Neither value is the complete candidate coefficient. The output always sets `blowup_claim=false` and all independent-evidence flags to false.

## Moana Kernel integration

The pack follows the existing M1 ABI:
- one Python reference backend;
- Zig accelerator declared but disabled until profiling and differential parity justify it;
- one CPU thread, low priority, bounded memory/runtime;
- no network, native build, runtime execution, or remote dispatch;
- unsigned-development trust state.

The M1 registry only validates the pack manifest and artifact hashes. It does not execute the pack. The existing Moana fleet remains observation-only; this change does not enable worker dispatch or alter X24 roles.

## Reproducibility

Run:
```bash
python3 -B -m unittest moana-kernel/tests/test_d19_order19_resonance.py -v
python3 -B moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py --self-test
python3 -B moana-kernel/registry.py moana-kernel/packs/navier_stokes/d19_order19_resonance
```

This is a reusable exact-arithmetic tool for the missing coefficient data, not a substitute for those data.
