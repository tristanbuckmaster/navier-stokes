# Near-critical asymptotics of the minimum gradient-cap obstruction

**Date:** 2026-12-05  
**Status:** asymptotic consequence of the exact normalized envelope; necessary condition only.

Let \(\rho\in(0,1/3)\) be the normalized required moment ratio and let
\(Q_{\min}(c,\rho)\) solve \(\alpha(c,Q_{\min})=\rho\). From the exact
large-\(Q\) expansion,
\[
\alpha(c,Q)=\frac13\left(1-\frac{2\sqrt3\,c}{\sqrt Q}
+O(c^2/Q)\right),
\]
we obtain, as \(\varepsilon=1/3-\rho\downarrow0\),
\[
\varepsilon=\frac{2\sqrt3\,c}{3\sqrt{Q_{\min}}}
+O(c^2/Q_{\min}),
\]
and therefore
\[
\boxed{\displaystyle
Q_{\min}(c,\rho)\sim
\frac{4c^2}{3(1/3-\rho)^2}.}
\]
Equivalently,
\[
\lim_{\rho\uparrow1/3}
\frac{Q_{\min}(c,\rho)(1/3-\rho)^2}{c^2}
=\frac43.
\]

This shows a severe conditioning effect: when the required ratio \(\rho\)
approaches the limiting coefficient \(1/3\), the necessary peak-gradient
cap grows quadratically in \((1/3-\rho)^{-1}\). A numerical certificate
whose required \(\rho\) is close to \(1/3\) must therefore resolve a very
large global gradient cap; a modest cap would be incompatible with the
moment inequality.

For \(c=1/4\), representative inversion values are:
| \(\rho\) | \(Q_{\min}\) | \(\sqrt{Q_{\min}}\) |
|---:|---:|---:|
| 0.001 | 0.125975 | 0.354929 |
| 0.01 | 0.190544 | 0.436513 |
| 0.05 | 0.401668 | 0.633772 |
| 0.10 | 0.794186 | 0.891171 |
| 0.20 | 3.46613 | 1.86176 |
| 0.30 | 70.2722 | 8.38285 |
| 0.32 | 456.992 | 21.3774 |

These are dimensionless examples of the scalar inequality, not measured
Navier–Stokes profile data. The lower moment is established at the fixed
threshold \(c=1/4\); no other threshold is substituted.

Run research/check_gradient_cap_inversion_asymptotic.py for regression
checks of the asymptotic coefficient.
