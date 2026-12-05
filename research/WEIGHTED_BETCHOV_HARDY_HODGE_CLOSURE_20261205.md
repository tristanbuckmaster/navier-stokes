# Closing the weighted Betchov tail-flux error by Hardy–Hodge coercivity

**Date:** 2026-12-05
**Status:** conditional profile estimate with a closed, explicit coercivity constant.
**Scope:** necessary condition for smooth decaying unforced DSS profiles; not a profile construction or a finite-time blow-up theorem.

## 1. Setup and the open error moment

Let \(W(s,y)\) be a smooth divergence-free three-dimensional backward DSS profile, periodic in \(s\) up to a fixed orthogonal rotation. Write
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
C_W=\sup_{s,y}|y|\,|W(s,y)|<\infty.
\]
Assume uniformly in \(s\) that
\[
W=O(r^{-1}),\quad \nabla W=O(r^{-2}),\quad
\nabla^2W=O(r^{-3}),\quad
\Omega=O(r^{-2}),\quad \nabla\Omega=O(r^{-3}),
\]
with enough smoothness for the integrations by parts below. For \(0<\alpha<1\), put \(w_\alpha=r^{-\alpha}\) and use the period-averaged quantities
\[
\begin{aligned}
\mathcal B_\alpha&=\overline{\int w_\alpha|\Omega|^2},&
\mathcal A_\alpha&=\overline{\int w_\alpha|\nabla\Omega|^2},\\
\mathcal E_\alpha&=\overline{\int w_\alpha r^{-2}|\Omega|^2},&
\mathcal H_\alpha&=\overline{\int w_\alpha r^{-2}|\nabla W|_F^2}.
\end{aligned}
\]
The weighted Betchov calculation gives
\[
\overline{\int w_\alpha |S|_F^3}
\geq \sqrt6\left[
\frac{3(1+\alpha)}{16}\mathcal B_\alpha
+\frac{3\nu}{4}\mathcal A_\alpha
+\frac{3\alpha}{8}\bigl(\nu(1-\alpha)-C_W\bigr)\mathcal E_\alpha
-\frac{3\alpha}{2}C_W\mathcal H_\alpha
\right]_+.
\tag{1}
\]
The last term was previously uncontrolled. The purpose here is to close it using only \(\mathcal A_\alpha\), \(\mathcal E_\alpha\), and the finite tail coefficient \(C_W\).

## 2. Weighted Hardy inequality

For a smooth scalar or tensor field \(F\) with the stated decay,
\[
\nabla\cdot(r^{-\alpha-2}y)=(1-\alpha)r^{-\alpha-2}.
\]
Integration by parts and Cauchy–Schwarz give
\[
(1-\alpha)\int r^{-\alpha-2}|F|^2
=-2\int r^{-\alpha-2}F\,(y\cdot\nabla F)
\]
and hence
\[
\boxed{
\int r^{-\alpha-2}|F|^2
\leq \frac{4}{(1-\alpha)^2}
\int r^{-\alpha}|\nabla F|^2.
}
\tag{2}
\]
The identity is applied componentwise and then period-averaged. For \(F=\nabla W\),
\[
\mathcal H_\alpha
\leq \frac{4}{(1-\alpha)^2}
\overline{\int w_\alpha|\nabla^2W|_F^2}.
\tag{3}
\]
For \(F=\Omega\), it also gives
\[
\boxed{
\mathcal E_\alpha\leq
\frac{4}{(1-\alpha)^2}\mathcal A_\alpha.
}
\tag{4}
\]

## 3. Weighted Hodge identity for the differentiated velocity

For each coordinate direction \(k\), define \(V_k=\partial_k W\). Incompressibility implies \(\nabla\cdot V_k=0\), and
\[
\nabla\times V_k=\partial_k\Omega.
\]
For any smooth decaying divergence-free vector field \(V\),
\[
\int w_\alpha\bigl(|\nabla V|^2-|\nabla\times V|^2\bigr)
=\int \nabla^2w_\alpha[V,V].
\tag{5}
\]
Indeed, \(|\nabla V|^2-|\nabla\times V|^2
=\partial_iV_j\,\partial_jV_i\); two integrations by parts use
\(\nabla\cdot V=0\) and leave the Hessian of the weight.

The radial and tangential eigenvalues of the Hessian are
\[
\alpha(\alpha+1)r^{-\alpha-2},
\qquad -\alpha r^{-\alpha-2},
\]
so
\[
\|\nabla^2w_\alpha(y)\|_{\mathrm{op}}
=\alpha(\alpha+1)r^{-\alpha-2}.
\]
Apply (5) to every \(V_k\), sum over \(k\), and average in \(s\). This yields
\[
\overline{\int w_\alpha|\nabla^2W|_F^2}
\leq \mathcal A_\alpha+\alpha(\alpha+1)\mathcal H_\alpha.
\tag{6}
\]
Combining (3) and (6),
\[
\mathcal H_\alpha
\leq \frac{4}{(1-\alpha)^2}
\left(\mathcal A_\alpha+\alpha(\alpha+1)\mathcal H_\alpha\right).
\]
Thus, whenever \(1-6\alpha-3\alpha^2>0\),
\[
\boxed{
\mathcal H_\alpha
\leq \frac{4}{1-6\alpha-3\alpha^2}\mathcal A_\alpha.
}
\tag{7}
\]
In particular this holds for
\[
0<\alpha< -1+\frac{2\sqrt3}{3}.
\]

The origin causes no hidden point mass: for \(0<\alpha<1\), the Hardy boundary flux is \(O(\varepsilon^{1-\alpha})\). At infinity the stated decay makes the boundary terms vanish. The weighted Hodge identity follows by a cutoff limit under the same decay assumptions.

## 4. Closed weighted cubic-strain estimate

Let
\[
D_\alpha=1-6\alpha-3\alpha^2.
\]
Substitute (7) into (1). If the coefficient of \(\mathcal E_\alpha\) is negative, use (4); if it is nonnegative, discard that term. In either case,
\[
\boxed{
\overline{\int w_\alpha|S|_F^3}
\geq \sqrt6\left[
\frac{3(1+\alpha)}{16}\mathcal B_\alpha
+\gamma_\alpha(C_W)\mathcal A_\alpha
\right]_+,
}
\tag{8}
\]
where
\[
\gamma_\alpha(C_W)
=
\frac{3\nu}{4}
-\frac{6\alpha C_W}{D_\alpha}
-\frac{3\alpha}{2(1-\alpha)^2}
\bigl(C_W-\nu(1-\alpha)\bigr)_+.
\tag{9}
\]
This is closed: no uncontrolled \(\mathcal H_\alpha\) or \(\mathcal E_\alpha\) remains.

## 5. A uniform positive coefficient for every finite tail bound

For a nontrivial profile \(C_W>0\). Choose
\[
\boxed{
\alpha=\min\left\{\frac1{20},\frac{\nu}{20C_W}\right\}.
}
\tag{10}
\]
Then \(0<\alpha\leq1/20\), \(\alpha C_W\leq\nu/20\), and
\[
D_\alpha\geq D_{1/20}=\frac{277}{400},
\qquad
(1-\alpha)^2\geq\frac{361}{400}.
\]
Consequently,
\[
\frac{6\alpha C_W}{D_\alpha}
\leq \frac{120}{277}\nu,
\]
and
\[
\frac{3\alpha}{2(1-\alpha)^2}
\bigl(C_W-\nu(1-\alpha)\bigr)_+
\leq \frac{30}{361}\nu.
\]
Therefore
\[
\gamma_\alpha(C_W)
\geq
\left(\frac34-\frac{120}{277}-\frac{30}{361}\right)\nu
=\frac{93471}{399988}\nu
>\frac{\nu}{5}.
\]
The weighted cubic-strain estimate thus has the explicit form
\[
\boxed{
\overline{\int_{\mathbb R^3}|y|^{-\alpha}|S|_F^3\,dy}
\geq
\sqrt6\left[
\frac{3(1+\alpha)}{16}\mathcal B_\alpha
+\frac{\nu}{5}\mathcal A_\alpha
\right],
\quad
\alpha=\min\left\{\frac1{20},\frac{\nu}{20C_W}\right\}.
}
\tag{11}
\]
This closes the weighted Betchov tail-flux estimate for every profile in the stated class with finite \(C_W\); it does not require the small-tail assumption \(C_W<\nu\).

For the convenient fixed choice \(\alpha=1/20\), if the stronger condition \(C_W\leq19\nu/20\) happens to hold, the sharper coefficient is
\[
\gamma_{1/20}(C_W)
=\frac{3\nu}{4}-\frac{120}{277}C_W
\geq\frac{375}{1108}\nu,
\]
and the other coefficients in (8) are \(63/320\) for \(\mathcal B_{1/20}\) and \(3/160\) for the nonnegative \((19\nu/20-C_W)\mathcal E_{1/20}\) term.

## 6. Interpretation and proof boundaries

1. The Hardy estimate is scalar/componentwise and requires \(0<\alpha<1\).
2. The Hodge step requires each \(\partial_kW\) to be divergence-free and the weighted boundary terms to vanish.
3. The coefficient in (7) is positive only for \(D_\alpha>0\); the choice (10) lies safely in that range.
4. The final result is conditional on a smooth DSS profile with the stated decay and finite \(C_W\).
5. It is a closed necessary profile estimate, not a construction, a stability theorem, a verification of the unpublished numerical certificate, or a proof of finite-time blow-up.

## 7. Reproducibility

Run:
python3 -B research/check_weighted_betchov_hardy_hodge_closure.py

The companion checks the rational constants, tail-dependent weight selection, and positive-coefficient bound. It does not verify the functional Hardy/Hodge integrations by parts or any numerical profile.
