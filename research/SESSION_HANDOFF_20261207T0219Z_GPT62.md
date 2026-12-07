# Navier–Stokes research session handoff

UTC: 2026-12-07 02:19
Base main: `a885cd813d92125a8cf2b14d939a5bd40d5ee59e`

## Merged improvements

| Task | PR | Merge commit | Result |
|---|---:|---|---|
| NS-33 | #1305 | `8c1ece2d9d35cf71b9bd4e3fc7c262f04a783464` | Moana X48 control-plane / four-X24 ARM64 worker role contract; exact four IDs and role map; 12-slot aggregate cap; dispatch remains disabled |
| NS-50 | #1308 | `9552bb887a199a2109d121915df7338c68234f6a` | Global degree-one pressure Green formula, core/tail moment, finite-energy zero-dipole theorem, and exterior matching debt |
| NS-51 | #1315 | `ad1cad5ac8e3edea8e44decbfc95b410aeee08e7` | Compact-stress pressure far field begins with traceless integrated-stress quadrupole |
| NS-52 | #1322 | `0792cc3b6c5a9a015e1e3fe59924fecc284b5e49` | Sharp PSD stress bound for quadrupole amplitude: `|p2| <= E/(pi r^3)` |
| NS-53 | #1324 | `a885cd813d92125a8cf2b14d939a5bd40d5ee59e` | Sharp far-field quadrupole gradient bound: `|grad p2| <= 3E/(pi r^4)` |

## Validation

- Brokered admission tests: 17 passed (included in the full Moana suite).
- Full Moana suite: 95 passed.
- Moana Kernel suite: 190 passed.
- NS-50 exact-rational pressure matching suite: 7 passed.
- NS-51 compact-stress quadrupole suite: 4 passed.
- NS-52 energy quadrupole suite: 4 passed.
- NS-53 gradient energy-bound suite: 4 passed.
- Total distinct tests across these suites: 304.

## Fleet and execution state

- X48 hub is `i8g.48xlarge`, us-east-2b, VPC `vpc-0b7cc71d868be429b`.
- One X24 worker candidate is `m8gd.24xlarge`, us-east-2b, VPC `vpc-0cab561576fe835b1`; it is in a different VPC from the hub.
- `ip-10-75-48-97` is `m8gd.16xlarge`, not the X48.
- Only one of the four requested X24 workers was verified online. Other connected hosts were not verified as X24 Graviton workers.
- No research jobs were dispatched by this session. No cross-VPC data transfer was performed. The Moana brokered manifest remains preflight-only with `dispatch_permitted=false`, zero active jobs, and no public fallback.
- X48 and X24 showed elevated I/O PSI; CPU PSI was low. No Python-to-Zig rewrite or custom assembly was justified by CPU saturation.
- No subagent-spawn action was exposed by the connected tool environment. Existing independent low-priority research/validation sessions were left untouched.

## Next proof obligations

1. Obtain and hash the exact external interval certificate and audit its proposition correspondence.
2. Evaluate the actual candidate DSS profile's degree-one core moment; determine whether it is nonzero.
3. Test whether the required outer cancellation can be realized by a divergence-free finite-energy gluing while preserving the PDE and stability estimates.
4. Extend the compact-stress quadrupole expansion to noncompact positive-time solutions under explicit differentiated weighted-tail hypotheses.
5. Connect far-field pressure bounds to localized energy/enstrophy inequalities without claiming control of the singular core.
6. Admit additional X24 workers only after signed identity, same-region private endpoints, VPC route evidence, resource quotas, and operator approval are verified.
