# Counterexample: global H1 does not control the full-ball defect

Date: 2026-12-07
Status: explicit smooth divergence-free functional counterexample; not a DSS profile or NS solution.

There is no constant C for which every smooth divergence-free Z on R^3 obeys
\[
\sup_{R>0}|M_R[Z]|\le C\|Z\|_{H^1},\qquad
M_R=\int_{B_R}Z-\frac R2\int_{\partial B_R}Z.
\]

Choose \(\phi\in C_c^\infty((-1/4,1/4))\) with \(\phi(0)=0\), \(\phi'(0)=1\), and nonzero \(a\in\mathbb R^3\). Let
\[
R_n=4^n,\quad A_n=2^{-n}R_n^{-2},\quad
f_n(r)=A_n\phi(r-R_n),\quad
g_n(r)=\frac{(r^2f_n(r))'}{2r}.
\]
Set
\[
Z_n=f_n(r)(a\cdot\omega)\omega+
g_n(r)\nabla_{S^2}(a\cdot\omega).
\]
The degree-one divergence identity makes each field divergence-free. Supports lie in disjoint annuli \((R_n-1/4,R_n+1/4)\).

At \(r=R_n\), \(f_n=0\) and \(f_n'=A_n\). The exact boundary formula gives
\[
M_{R_n}[Z_n]=-\frac{2\pi}{3}A_nR_n^4a
=-\frac{2\pi}{3}8^n a.
\]
For \(Z^{(N)}=\sum_{n=1}^N Z_n\), earlier shells do not affect the boundary trace at \(R_N\), so \(|M_{R_N}[Z^{(N)}]|=(2\pi/3)8^N|a|\).

On each shell \(r\asymp R_n\). Bounds on \(\phi\) and its first two derivatives imply \(|Z_n|+|\nabla Z_n|\le C A_nR_n\), with C independent of n. Since shell volume is \(O(R_n^2)\),
\[
\|Z_n\|_{H^1}^2\le C A_n^2R_n^4=C4^{-n}.
\]
Disjoint supports imply \(\|Z^{(N)}\|_{H^1}^2\le C\sum_{n\ge1}4^{-n}\), uniformly in N, while the defect diverges.

Therefore global energy/H1 control alone cannot bound the radial derivative trace in the full-ball identity. Additional PDE/profile structure is indispensable: a scale-uniform trace estimate, annular regularity, monotonicity, or cancellation in the complete stress flux.

This does not refute an actual DSS profile construction. The fields above are not claimed to solve the profile equation; the result only blocks an invalid inference from a global H1 bound alone.
