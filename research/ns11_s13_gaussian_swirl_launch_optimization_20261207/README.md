# NS-11-S13 task pack

Optimizes the nonzero swirl amplitude in the explicit finite-energy Gaussian Q5 launch inherited from merged PR #1630.

For fixed meridional strain, the initial Riccati excess decreases strictly with the square of the swirl amplitude. The datum `nu=beta=b=1, c=512` has (m_0>117) and (m'_0-m_0^2>2470), compared with the previous lower excess bound 1281. Its energy coefficient is (114689/4), compared with 32768.

The limiting zero-swirl optimizer is not admissible because the quartic observer mass vanishes. The selected datum retains nonzero swirl and positive observer mass.

The remaining key obligation is to prove the source floor on the same unforced Navier–Stokes trajectory over a positive interval. No blow-up theorem is claimed.
