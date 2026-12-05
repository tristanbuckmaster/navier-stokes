# Bounded energy and enstrophy do not close the subcritical Lp gap

**Status:** exact scaling obstruction at the level of smooth divergence-free test fields; not a Navier–Stokes solution.

Let phi be a nonzero smooth compactly supported divergence-free vector field on R3, normalized by ||phi||_6=1. Define

\[
f_r(x)=r^{-1/2}\phi(x/r),\qquad 0<r<1.
\]

Direct change of variables gives

\[
\|f_r\|_6=1,\qquad
\|f_r\|_2=r\|\phi\|_2,\qquad
\|\nabla f_r\|_2=\|\nabla\phi\|_2.
\]

For every finite p,

\[
\|f_r\|_p=r^{3/p-1/2}\|\phi\|_p.
\]

Hence for 3<p<6, the Lp norm tends to zero even though the L6 norm is fixed, the kinetic energy tends to zero, and the homogeneous H1 seminorm remains fixed.

This shows that a local L6 lower bound cannot be converted into a local Lp lower bound for 3<p<6 merely by adding uniform upper bounds on kinetic energy or enstrophy. Any extension along the remaining finite Serrin curve requires genuinely new anti-concentration information from the PDE/profile equation, not just the energy inequality or the homogeneous Sobolev bound.

The example is a family of test fields, not a family of Navier–Stokes solutions. It does not contradict the DSS construction and does not establish blow-up.

**Classification:** exact functional-analytic scaling obstruction.
