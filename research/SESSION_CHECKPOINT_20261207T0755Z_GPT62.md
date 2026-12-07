# Navier–Stokes continuation checkpoint — 2026-12-07 07:55 UTC

## Objective
Continue the master programme toward finite-time blow-up for unforced classical 3D Navier–Stokes from smooth, divergence-free, finite-energy data. No blow-up theorem is claimed.

## Mathematical improvements published
Branch: \`research/dss-l1-resonance-cancellation-20261207\`

1. Commit \`615fdf0f0a943b1ff8872e192bcf0e6c1fb7a840\`: exact DSS degree-one cross-family resonance ladder.
   - Coefficient identity:
     \`C_lambda = lambda B_lambda/2 + nu(lambda-4)(lambda-1)B_(lambda-2) - 2 nu A 1_(lambda=2)\`.
   - Identifies cancellation between drift exponent lambda and viscous exponent lambda-2.
   - Exact-rational checker and prior finite-tail checker passed.
2. Commit \`2007036\`: finite-support rigidity for the isolated drift-viscosity operator.
   - Exact finite power tails can cancel this isolated linear operator only in the exceptional \`A/r + B_2/r^3\` case with \`B_2=2 nu A\`.
   - In the full projected Navier–Stokes equation, nonlinear-plus-pressure terms need not vanish; they must supply the exact coefficient matching. This is a necessary-condition lemma, not a no-go theorem for the full PDE.
   - Exact-rational checker, py_compile, prior resonance checker and git diff --check passed.
   - Both commits pushed successfully to the fork research branch.

## Repository safety
- Working checkout: \`/home/ubuntu/navier-stokes-upstream\`.
- Current branch: \`research/dss-l1-resonance-cancellation-20261207\`.
- Only the four named mathematical note/checker files were committed; unrelated pre-existing README modifications and untracked files remain untouched.
- Do not merge the dirty checkout into main. Branch was pushed; any integration should use a reviewed PR/clean worktree.

## Fleet observations at 07:46 UTC
- \`ip-10-75-48-97\`: auxiliary m8gd.16xlarge, not verified as canonical X48; load ~74, root 93% used (~7 GiB free), memory available ~85 GiB. Heavy unrelated Java/Git jobs already active.
- \`ip-10-74-16-72\`: unmapped X24 candidate; load ~23, root filesystem 100% full. No writes or compute launched.
- \`gary-i8g48\`: 1.5 TiB RAM but load ~202; not used as worker.
- \`lanai2\`: auxiliary host, not canonical X24; load ~2.5, but not a registered X24 worker.
- Canonical \`ip-10-74-16-152\` and \`ip-10-74-16-24\` registrations are offline.
- No authenticated Moana worker identities, signed leases, private endpoint/route receipts, or dispatch receipts were verified. No subagent dispatch or cross-VPC transfer was attempted.
- Moana documentation remains fail-closed: four worker identities/roles and authenticated route evidence are required; at most two active jobs initially; X48 is control-plane/integration only; direct cross-VPC artifact payload is zero; brokered S3/SQS mode is a source-level preflight and is not deployed.
- No Python workload belonging to this research slice was found at 100% CPU. The observed hot processes were unrelated Java/Git operations. No Zig conversion or kernel hot-swap is justified. Moana Kernel remains a user-space plugin runtime.

## Next falsifiable mathematical task
Apply the resonance ladder to the candidate's actual degree-one tail and canonical pressure:
1. Extract grouped coefficients and all exponents.
2. Compute the degree-one nonlinear and canonical-pressure coefficients at lambda and lambda-2.
3. Test the exact matching relation at every resonance.
4. Separately test the full-ball momentum trace and rotating-Floquet endpoint defect.
Do not infer profile existence from an algebraic coefficient recurrence.


## Moana admission regression at 07:58 UTC
- Ran `infra/moana-kernel/preflight.py --manifest infra/moana-kernel/workers.template.json`: returned `BLOCKED` (exit 2), with no work dispatched. The template correctly lacks authenticated worker IDs, private addresses/VPC/region, routes, signed identity references, fresh heartbeats and resource telemetry; coordinator PSI/D-state gates also fail.
- Ran `PYTHONPATH=infra/moana-kernel python3 -B -m unittest discover -s infra/moana-kernel -p 'test_*.py' -q`: 85 tests passed.
- The positive schema/unit tests are synthetic only and do not authorize a live worker lease. No subagent dispatch or cross-VPC artifact transfer occurred.


## Additional parity-restricted mathematical result
- Added `DSS_L1_INVERSION_PARITY_RESONANCE_LADDER_20261207_GPT62.md` and its exact-rational checker.
- Under the finite homogeneous parity expansion `U_j(-x)=(-1)^j U_j(x)`, the degree-one radial velocity projection vanishes for odd homogeneous degree j; only even j survive. In the `delta=j-1` tail notation, only odd positive delta occur and the `A/r` and `B_2 r^-3` exceptional modes are excluded.
- The resulting odd-index ladder has `C_1=B_1/2`, `C_3=3B_3/2-2 nu B_1`, `C_5=5B_5/2+4 nu B_3`, etc. The full nonlinear-plus-pressure coefficients must match these values; they are not freely prescribed.
- Exact-rational checker, py_compile, both earlier resonance checkers and git diff --check passed. Commit `20fff15` pushed successfully.
- This parity reduction applies only if the candidate's exact homogeneous expansion and co-rotating symmetry satisfy the hypotheses. It has not been established for the Alpöge–Buckmaster profile.
