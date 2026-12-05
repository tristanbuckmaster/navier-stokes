# Navier–Stokes research session handoff — 2026-12-05

## Mathematical progress

- Added a derivative-order trace to `INTERFACE_JUMP_AUDIT_STATUS.md`.
- Confirmed `PieceWeights.wtGrad` is exactly `‖fderiv ℝ f y‖` (`lean/CoerciveChallenge.lean:771`).
- `IsWeightValues` assigns `IsJoinedScalar 0` to epsilon/mu weights and `IsJoinedScalar 2` to strain/vorticity weights (`lean/CellLayerChallenge.lean`, `IsWeightValues`).
- The inspected cell-layer bounds use epsilon/mu weight derivatives through `wtGrad`, i.e. first derivatives. The second-derivative fields `convD`/`convZ` have separate global `ContDiff ℝ 2` assumptions in `ExtendedCoerciveChallenge.lean`.
- This narrows the interface-jump objection for auxiliary weights; it is not a proof of the blow-up theorem and does not replace the paper/certificate audit.

## Git state

- Commit `ed25aa9` adds the derivative-order analysis.
- Merged remote commit `6e91830` (independent verifier coverage audit) and pushed merge commit `af2c95b` to `origin/main` of `MatthewUtzig/navier-stokes`.
- The repository was clean and tracking `origin/main` after the push.

## Verification limitations

- `git diff --check` passed for the documentation change.
- `ns-cert-verifier` tests could not run: `pytest` and `python-flint` are absent from the x48 system Python. `unittest discover` failed at import because tests depend on pytest. No actual certificate bytes are present in the Navier–Stokes repository.
- Do not report the external certificate as verified. The verifier audit in `INDEPENDENT_VERIFIER_AUDIT.md` remains a static audit only.

## Fleet / Moana status

- x48 candidate `ip-10-75-48-125` is online and contains `/home/ubuntu/navier-stokes`, `/home/ubuntu/navier-stokes-upstream`, and `/home/ubuntu/ns-cert-verifier`.
- Online x24 candidates `ip-10-74-16-123` (64 vCPU), `ip-10-74-16-24` (96 vCPU), and `ip-10-74-16-152` (96 vCPU) were reachable.
- `ip-10-74-16-152` has the pinned Kūkülü wrapper, but `kukulu-fleet health` and `workers` fail because `/home/ubuntu/.config/kukulu-fleet/worker.json` is absent. The documented `~/.config/moana-fleet/worker.json` is also absent. The other two x24 candidates showed no Kūkülü/Moana worker config or wrapper.
- The Kūkülü pilot is hash-pinned and should not be bypassed with arbitrary compiler commands or guessed configuration. Restore/confirm the authorized worker configuration and coordinator role before submitting fleet jobs.
- One x24 host and the x48 hub showed unrelated high-CPU/background Git/Python processes during inspection. Do not kill or repurpose them without identifying their owners and task manifests.
- `gary-i8g48` identity/config inspection timed out; `mainpc` is intake-only and does not provide shell execution.

## Next work

1. Restore the correct Moana worker/coordinator configuration on the pinned x24 roster; confirm host identities before dispatch.
2. Obtain the real certificate, exact hash/serialization manifest, and verifier release artifacts.
3. Continue tracing each Appendix B hypothesis to the exact Lean predicate and certificate field.
4. Improve the independent verifier only with Arb-supported outward-rounded operations and tests; avoid unverified interval endpoint comparisons.
5. Run the Lean comparator/build on a properly admitted x24 worker, respecting Moana CPU admission and VPC-only artifact transfer.
6. Keep forced and unforced blow-up claims separate; no result in this handoff establishes an unforced singularity.
