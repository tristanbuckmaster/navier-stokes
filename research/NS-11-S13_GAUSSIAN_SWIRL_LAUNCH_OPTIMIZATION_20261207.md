# NS-11-S13 — Optimize the Gaussian Q5 Riccati launch over swirl amplitude

Date: 2026-12-07 UTC  
Task: **NS-11-S13**  
Parent: **NS-11**  
Dependency: merged PR #1630, *NS-11 Gaussian meridional positive launch*  
Related but distinct: merged PR #1655 establishes a separate finite-length pure-swirl launch; this task optimizes the Gaussian meridional-plus-swirl family.  
Base at task creation: **9a26de176d02084333c592380456c6b23a6eb36d**  
Evidence: R1 exact parameter optimization; R2 directed-rational regression. This is an initial-data refinement, not a positive-time PDE estimate.

## 1. The inherited launch family

For \(\nu,\beta,b,c>0\), set
\[
g=e^{-\beta(r^2+z^2)},\qquad
\eta=bg,\qquad
\psi=\frac c2r^2z g,
\]
\[
u^r=-\psi_z/r,\qquad u^z=\psi_r/r,\qquad u^\theta=brg.
\]
The Cartesian field is smooth, divergence-free, and Schwartz. In particular, the lifted quartic observer is nonzero:
\[
Z(0)=\int_{\mathbb R^5}\eta^4
=b^4\left(\frac{\pi}{4\beta}\right)^{5/2}>0.
\]

The canonical-pressure calculation in PR #1630 gives, with
\[
\alpha=\frac{64\sqrt5}{625},\qquad
\kappa=\left(\frac23\right)^{5/2}=\frac{4\sqrt6}{27},
\]
the initial normalized compression and Riccati excess
\[
m_0=\alpha c,
\]
\[
f_0:=m'_0-m_0^2
=\kappa\left(\frac{1063}{1008}c^2-\frac15b^2\right)
-7\alpha^2c^2-14\nu\beta\alpha c. \tag{1}
\]
The kinetic energy is
\[
E_0=\left(\frac{\pi}{2\beta}\right)^{3/2}
\frac1\beta\left(\frac7{64}c^2+\frac14b^2\right). \tag{2}
\]
All pressure and viscous contributions in (1) are those of the canonical unforced Navier–Stokes pressure and the full viscosity, as established in the dependency PR.

## 2. Exact optimization in the swirl amplitude

For fixed \(\nu,\beta,c\), the only \(b\)-dependent term in (1) is
\[
-\frac{\kappa}{5}b^2.
\]
Consequently
\[
\frac{\partial f_0}{\partial(b^2)}=-\frac{\kappa}{5}<0.
\]
Thus reducing the nonzero swirl amplitude strictly improves the initial Riccati excess. The limiting supremum as \(b\downarrow0\) is not attained: at \(b=0\), \(Z(0)=0\) and the quartic observer is undefined.

Writing \(\rho=b/c>0\), define
\[
K(\rho)=\kappa\left(\frac{1063}{1008}-\frac{\rho^2}{5}\right)-7\alpha^2.
\]
Then
\[
f_0=c^2K(\rho)-14\nu\beta\alpha c.
\]
Whenever \(K(\rho)>0\), positivity is equivalent to
\[
\frac{c}{\nu\beta}>\frac{14\alpha}{K(\rho)}. \tag{3}
\]
The threshold decreases strictly as \(\rho\downarrow0\). Its unattained limiting value is
\[
\frac{14\alpha}{K(0)}
=\frac{14\alpha}{1063\kappa/1008-7\alpha^2}
\approx 204.36006796.
\]
For comparison, the earlier choice \(\rho=1/4\) has threshold approximately \(287.49813989\). The explicit choice \(\rho=1/512\) has threshold approximately \(204.36367498\).

This is a parameter optimization of the initial launch only. It does not imply that the normalized excess remains positive after \(t=0\).

## 3. Improved explicit datum

Choose
\[
\nu=\beta=1,\qquad c=512,\qquad b=1.
\]
Using outward rational enclosures for \(\sqrt5\) and \(\sqrt6\), with no floating-point sign decisions, the checker proves
\[
117<m_0<118,
\]
\[
16214<m'_0<16215,
\]
\[
2470<f_0<2471.
\]
For the same meridional amplitude \(c=512\), the earlier \(b=128\) datum had \(1281<f_0<1282\). Hence the new nonzero-swirl datum has a certified initial excess whose lower bound is more than 1.9 times the earlier upper bound.

The energy prefactor in (2), after removing the common \((\pi/2)^{3/2}\), changes from
\[
32768
\quad\hbox{to}\quad
28672+\frac14=\frac{114689}{4}.
\]
The exact new/old energy ratio is \(114689/131072\), which is just above \(7/8\); the energy reduction is exactly \(16383/131072\), approximately 12.49924%. The swirl remains nonzero, and \(Z(0)=(\pi/4)^{5/2}>0\).

## 4. Stronger conditional persistence target

For \(h=1/120\), use the linear Picone test \(\phi(t)=1-120t\). If the actual same-solution excess satisfied
\[
m'(t)-m(t)^2\ge2470
\qquad (0\le t\le1/120), \tag{4}
\]
then finite continuation through \(h\) would imply
\[
m_0\le \int_0^h(\phi'^2-2470\phi^2)\,dt
=120-\frac{2470}{360}
=\frac{4073}{36}<117,
\]
contradicting \(m_0>117\). The strict margin is \(139/36\). The earlier floor \(1281\) gave margin \(67/120\).

Condition (4) is still unproved. The high-Sobolev continuity argument in PR #1630 supplies only some unspecified \(\delta>0\); it does not establish \(\delta\ge1/120\), nor any positive-time lower bound on the complete pressure/strain/viscous combination. The stronger initial datum makes the next persistence target less fragile but does not close it.

## 5. Validation and scope

Run the checker in all three interpreter modes:

~~~bash
python3 -B research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
python3 -B -O research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
python3 -B -OO research/check_ns11_s13_gaussian_swirl_launch_optimization_20261207.py
~~~

The checker uses only fractions, integer square roots, and directed interval arithmetic. Seven tests pass in normal, -O, and -OO modes. It checks the radical brackets, parameter threshold, both launch receipts, exact energy ratio, and conditional Picone margin; it also reproduces the merged PR #1630 launch-receipt intervals exactly.

**What this does not prove:** positive-time persistence of (4), a common-interval pressure/Fisher/curvature budget, a finite-time singularity, or global regularity. The Q5 same-trajectory source, gradient/H2, normalizer and continuation obligations remain open.
