# Navier–Stokes research checkpoint — 2026-12-07 09:02 UTC

## Mathematical work published

Branch: `research/dss-l1-borderline-log-tail-20261207-gpt62`

1. `d341794` — corrected the derivative in the borderline logarithmic-tail note. For
   `f=A r^-1+B r^-3 log(r)+C r^-3`, the leading term contributes a constant
   to `r f`, hence contributes zero to `(r f)'`. The earlier displayed
   `-A r^-1` term was an algebraic typo; the derived source and trace
   coefficients were already using the correct derivative. Added an exact
   rational regression assertion. Checker passes.
2. `316c801` — published the quantitative Cesaro convergence rate for
   rotating-DSS coefficients, including the fixed-axis projection and
   finite-order case. The deterministic matrix regression passes 3 tests.
   This is a finite-dimensional averaging lemma, not a PDE profile result.
3. `1cdb98f` — corrected the compact-core pressure multipole discussion.
   If (W_{core}) is compactly supported and (W_{tail}) is smooth on its
   support, then (W_{core}otimes W_{tail}+W_{tail}otimes W_{core}) is
   also compactly supported. Its double-divergence source has zero
   monopole and dipole moments. The noncompact tail-tail tensor remains
   the possible source of an exterior degree-one pressure multipole.

All three commits were pushed to the fork branch above. The branch tip was
verified on the remote as `1cdb98fc1ef67678a6668da954570b8ea94bda59`.

## Mathematical interpretation

These are exact conditional identities and corrections to research notes.
They do not construct a backward DSS profile, verify the Alpöge–Buckmaster
certificate, or establish finite-time blow-up. The next useful analytical
step is to apply the corrected compact-core/cross-term decomposition to an
actual candidate profile and bound the noncompact tail-tail pressure moments,
including cutoff-annulus and Floquet boundary errors.

## Moana and fleet status

- The connected X24 identities do not provide a complete fresh signed
  four-worker admission/lease/route receipt.
- One connected X24-class host reported root filesystem at 100% and load
  around 29; another host is not an admitted X24 worker.
- The X48 research checkout reported load around 60 and root filesystem
  around 93%, with numerous pre-existing Git/Java processes.
- The Moana V74 policy snapshot is explicitly scratch-only and leaves
  dispatch, enqueue, leases, reservations and policy mutation disabled.
- No worker dispatch, subagent launch, VPC transfer, lease, queue mutation,
  or live Moana deployment was performed. No Remote Desktop Commander
  subagent-spawn operation is available in this interface.
- Do not substitute the audit host for a canonical worker. Do not loosen
  admission gates to force a run.

## Publication boundary

The current branch has three narrow commits and is pushed. The main research
checkout still contains numerous unrelated modified/untracked research files,
including a modified research README. Those files were not staged, reset,
cleaned, or merged. No main-branch merge or PR is claimed. Do not force-push
or merge the dirty working tree.

## Next work

1. Obtain current authenticated Moana policy/worker identity, paired resource
   and private-route receipts for each canonical X24; only then consider
   bounded single-worker jobs.
2. Recheck X48 root disk/load and Git activity before more validation.
3. Continue the DSS tail-tail pressure moment audit and compare actual
   candidate coefficients against the (r^{-3}) logarithmic obstruction.
4. Obtain the actual Alpöge–Buckmaster certificate and independent verifier;
   the public paper/source correspondence remains the highest-value
   external verification target.
5. Use Python exact rationals for lightweight derivations. Port only a
   measured CPU-bound stable kernel to Zig after benchmarking; no workload
   here justified Zig or custom ARM assembly.
