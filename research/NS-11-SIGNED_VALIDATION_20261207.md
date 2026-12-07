# NS-11-SIGNED validation — 2026-12-07 UTC

Source base: eac072c6536f7c567d8b5c12815bd68cc04f792a.
Publication base: 5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae.

- Twelve exact-rational unit tests pass in normal Python, -O, and -OO (0.003–0.005 seconds per run in the local review environment).
- The independent reviewer assembled dense matrices by polarization of the witness functional for 140 deterministic rational fixtures (seed 1205, 2–8 cells). All 10 positive-definite cases matched the dense Gaussian-elimination solution; all 130 other cases were rejected by the exact LDL gate.
- Independent review corrected a qualification: the explicit variable-coefficient H1 optimizer is attained under a in L2, including the piecewise-constant fixtures. The main scalar theorem needs only a in L1 bounded below by a positive constant.
- Published source/code tests were reviewed independently. The demonstration gives cost 343/528 and strict margin 53/528, and retains both PDE-verification flags as false.

These checks validate finite scalar arithmetic and the stated conditional proof. They do not validate Q5 source data, a PDE trajectory, or blow-up. X48 installation ran in the isolated task worktree; remote validation-log retrieval timed out, so no additional X48 test result is asserted here. Publication uses the GitHub connector while preserving the X48 work.
