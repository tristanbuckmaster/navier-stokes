# Q5 pressure-pump finite-energy front obstruction

This package records an exact necessary condition on a pressure-pump front that maintains one-sided radial strain over an annular cylinder.

- Q5_PRESSURE_PUMP_FINITE_ENERGY_FRONT_OBSTRUCTION_20261207_GPT62.md — theorem and proof.
- check_q5_pressure_pump_energy_front_obstruction.py — exact Fraction algebra checker.
- RESULT.json — machine-readable result and scope.
- SOURCE_PINS.tsv — local SHA-256 pins.
- SHA256SUMS — package source manifest.
- VALIDATION.txt — normal/-O/-OO validation summary.

The checker passes under normal, optimized, and extra-optimized Python with byte-identical output. The obstruction follows from the finite-energy inequality and does not use the pressure-pump approximation.

This does not rule out shrinking multiscale/DSS cores and is not a blow-up theorem.