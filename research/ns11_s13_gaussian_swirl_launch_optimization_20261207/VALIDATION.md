# Validation — NS-11-S13

- Seven exact-rational tests pass in normal, `-O`, and `-OO` Python modes.
- The checker uses only the standard library: `fractions.Fraction`, integer square roots, and directed interval arithmetic.
- The independent parameter checker reproduces the canonical PR #1630 launch-receipt intervals exactly.
- Python source compilation succeeds.
- Exact energy ratio, launch thresholds, and conditional Picone margins are checked without floating-point sign decisions.

Commands:

~~~bash
python3 -B research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
python3 -B -O research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
python3 -B -OO research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
~~~

The checks certify only the initial-data parameter optimization and scalar conditional receiver. They do not certify positive-time PDE persistence or blow-up.
