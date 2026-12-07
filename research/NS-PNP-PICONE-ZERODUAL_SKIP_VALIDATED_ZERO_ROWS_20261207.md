# NS-PNP-PICONE-ZERODUAL: skip validated zero dual contributions

Date: 2026-12-07 UTC. Task assigned by the master chat.

Base: `49d364a3d03ff65257a266aa91ae5e022dc8b983`.

Evidence: finite exact software regressions and bounded local performance
measurements. No change to the conditional scalar theorem or its PDE premises.

## Change and preservation argument

The joint source checker computes cell prices
`d_i = sum_j lambda_j C_ji` with exact `Fraction` arithmetic. When an exact
multiplier is zero, every product and accumulation from that row is zero.
The checker now skips that row only in this price-accumulation loop.

All sparse rows are parsed and validated first, including inactive rows.
They still count against the entry limit. All multipliers are parsed and
checked for nonnegativity before the skip. The optional primal allocation
still has to satisfy **every** budget row, regardless of its multiplier.
The dual formula, feasibility domain, exact receipt fields, problem digest,
and false trajectory/blowup flags are unchanged. The test is exact zero;
there is no numerical tolerance or conversion to floating point.

At 4,096 cells and 16 full rows, with one active multiplier, the change removes
61,440 exact multiplications and 61,440 exact additions. It does not remove
input validation or primal-feasibility arithmetic. An initial `cProfile` run
identified the price loop as a concrete target; profiled timings are not used
as the before/after comparison.

## Validation

Run from the repository root:

```sh
PYTHONPATH=research OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest research.test_signed_picone_joint_budget -v
PYTHONPATH=research OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B research/check_joint_budget_vertex_audit.py
```

The 17 focused tests passed in 0.254 seconds. Four new regressions cover
unchanged exact receipts, all-zero valid multipliers, malformed inactive rows
and sparse-entry limits, a primal allocation violating an inactive row, and
a tiny nonzero multiplier whose large coefficient still contributes one.
The existing independent LP-vertex audit checked 40 synthetic cases and 480
dual certificates, retaining exact finite-optimum agreement and result digest
`3548d4f6ba16a0f4046690ff90f893137258c91352020aaf967b1ae985b3b2c3`.

## Bounded before/after measurement

Environment: CPython 3.12.16, Linux 6.18.64, x86_64, local development host.
No AWS worker or native library was used. Each case has 4,096 cells, 16 rows,
and 65,536 sparse entries. One warm-up per implementation is excluded, then
five calls per implementation alternate order. Every returned dictionary is
checked for exact equality with the pinned original implementation outside
the timed region. Times are seconds; they are observations, not test thresholds.

| Case | Before median | After median | Before / after |
|---|---:|---:|---:|
| One active dual, no primal | 0.193393 | 0.127277 | 1.519 |
| All 16 duals active, no primal | 0.188111 | 0.195447 | 0.962 |
| One active dual, primal supplied | 0.312357 | 0.211003 | 1.480 |

The benefit is specific to sparse dual certificates. The all-active control
did not improve in this bounded run; no general speedup is claimed. Repeated
measurements can vary with host scheduling, interpreter and rational bit sizes.
The unchanged parser and primal checks remain significant costs.

Replay after ensuring the pinned base object is available locally:

```sh
PYTHONPATH=research OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B - <<'PY'
from fractions import Fraction as F
import json, signal, statistics, subprocess, sys, time, types
import signed_picone_joint_budget as current
signal.alarm(30)
base = '49d364a3d03ff65257a266aa91ae5e022dc8b983'
source = subprocess.check_output(
    ['git', 'show', base + ':research/signed_picone_joint_budget.py'], text=True)
baseline = types.ModuleType('zerodual_baseline')
sys.modules[baseline.__name__] = baseline
exec(compile(source, '<pinned-baseline>', 'exec'), baseline.__dict__)
functions = {'before': baseline.check_joint_source_bound,
             'after': current.check_joint_source_bound}
n, row_count, repeats = 4096, 16, 5
rows = [{'weights': [[i, 1] for i in range(n)], 'upper': 1}
        for _ in range(row_count)]
for name, multipliers, negative in (
    ('one_active_dual', [1] + [0]*15, None),
    ('all_active_duals', [F(1, 16)]*16, None),
    ('one_active_with_primal', [1] + [0]*15, [0]*n),
):
    args = ([0]*n, [1]*n, [1]*n, rows, multipliers, negative)
    expected = functions['before'](*args).as_dict()
    if functions['after'](*args).as_dict() != expected:
        raise ArithmeticError('warm-up receipts disagree')
    timings = {key: [] for key in functions}
    for repeat in range(repeats):
        order = ('before', 'after') if repeat % 2 == 0 else ('after', 'before')
        for key in order:
            start = time.perf_counter()
            actual = functions[key](*args)
            timings[key].append(time.perf_counter() - start)
            if actual.as_dict() != expected:
                raise ArithmeticError('exact benchmark receipts disagree')
    medians = {key: statistics.median(values) for key, values in timings.items()}
    print(json.dumps({'case': name, 'cells': n, 'entries': n*row_count,
                      'repeats': repeats, 'wall_median_seconds': medians,
                      'before_over_after': medians['before']/medians['after'],
                      'exact_receipts_equal': True}, sort_keys=True))
PY
```

The original checker is Git blob
`8ea2d485cd4e9b21c1eda70e2476c88ce3027c3a` at the pinned base. This change
retains exact Python arithmetic rather than introducing a native numerical
replacement. It does not establish any actual-trajectory source budget,
resolve P versus NP, accelerate an AWS job, or prove Navier--Stokes blowup.
