# NS-84: A C4 moving-filter kernel and strong Lp approximate identity

**Date:** 2026-12-07

**Status:** R1 analytic approximate-identity theorem; R2 exact-rational cutoff regression. This is a supporting lemma for the moving similarity-shell local-energy-defect route. It is not a positive-defect construction or a blow-up theorem.

**Initial base:** 727f44564202fa95e8727296985bfcf796372b85. **PR base after rebase:** eede52789cd364e1f5547b375e46d615327e4aae (canonical MatthewUtzig/navier-stokes main).

**Related research:** NS-81 moving similarity-shell flux/local-energy-defect limit. This contribution is deliberately self-contained and does not edit the separate NS-81 worktree.

## 1. The precise analytic gap

A moving-filter argument uses
\[
H_{\ell}=\chi(\ell|D|),\qquad
\ell_K(t)=\frac{\sqrt{T-t}}{K},
\]
and needs strong convergence in spaces such as \(L^{10/3}\), \(L^{3/2}\), and \(L^{5/3}\), not merely the \(L^2\) convergence supplied by pointwise convergence of Fourier symbols.

Compact support and \(C^1\) regularity of a radial cutoff give a bounded \(L^2\) multiplier and a bounded moving-symbol derivative. They do not, by themselves, establish the uniform \(L^p\) convolution-kernel bound used in the strong \(L^p\) approximate-identity step. The sufficient condition below closes that specific proof obligation. It is not a claim that \(C^4\) is necessary.

## 2. An explicit C4 cutoff

For \(z=\rho-1\), define
\[
\chi_4(\rho)=
\begin{cases}
1,&0\le \rho\le1,\\
1-126z^5+420z^6-540z^7+315z^8-70z^9,
  &1<\rho<2,\\
0,&\rho\ge2.
\end{cases}
\]
On the transition interval,
\[
\chi_4'(\rho)=-630z^4(1-z)^4.
\]
Thus \(\chi_4\) is nonincreasing, takes values in \([0,1]\), and has \(\chi_4(1)=1\), \(\chi_4(2)=0\). Since \(\chi_4'\) vanishes to order four at both endpoints, the first four derivatives of the transition polynomial match the constant pieces. Hence \(\chi_4\in C^4([0,\infty))\).

The radial symbol
\[
\eta(\xi)=\chi_4(|\xi|),\qquad \xi\in\mathbb R^3,
\]
is therefore in \(C_c^4(\mathbb R^3)\): it is constant in a neighbourhood of the origin, and its derivatives through order four match at radii one and two.
## 3. The inverse Fourier kernel is integrable

Use the convention
\[
K(x)=(2\pi)^{-3}\int_{\mathbb R^3}e^{ix\cdot\xi}\eta(\xi)\,d\xi,
\qquad \widehat K=\eta.
\]
For \(|x|\le1\),
\[
|K(x)|\le (2\pi)^{-3}\|\eta\|_{L^1}.
\]
For \(|x|>1\), choose \(j\in\{1,2,3\}\) with
\(|x_j|\ge |x|/\sqrt3\). Four integrations by parts in \(\xi_j\) give
\[
|K(x)|
\le (2\pi)^{-3}|x_j|^{-4}
       \|\partial_j^4\eta\|_{L^1}
\le 9(2\pi)^{-3}|x|^{-4}
       \max_j\|\partial_j^4\eta\|_{L^1}.
\]
The near-origin bound is integrable on the unit ball, and
\[
\int_{|x|>1}|x|^{-4}\,dx
=4\pi\int_1^\infty r^{-2}\,dr=4\pi.
\]
Consequently
\[
\boxed{
\|K\|_{L^1}
\le (2\pi)^{-3}\left(
\frac{4\pi}{3}\|\eta\|_{L^1}
+36\pi\max_j\|\partial_j^4\eta\|_{L^1}
\right)<\infty.
}
\]
Also \(\int_{\mathbb R^3}K(x)\,dx=\widehat K(0)=\eta(0)=1\). No positivity of \(K\) is needed.

## 4. Periodization and the Lp approximate identity

For \(L>0\), periodize the scaled kernel:
\[
K_{\ell,L}(x)=\sum_{m\in\mathbb Z^3}
\ell^{-3}K\!\left(\frac{x+Lm}{\ell}\right),
\qquad x\in\mathbb T_L^3.
\]
The series is absolutely integrable on a fundamental cell and
\[
\|K_{\ell,L}\|_{L^1(\mathbb T_L^3)}
\le \|K\|_{L^1(\mathbb R^3)},\qquad
\int_{\mathbb T_L^3}K_{\ell,L}=1.
\]
For every fixed torus radius \(a\in(0,L/2)\), the mass outside the torus ball \(B_a(0)\) obeys
\[
\int_{\mathbb T_L^3\setminus B_a(0)}|K_{\ell,L}(x)|\,dx
\le \int_{|y|\ge a/\ell}|K(y)|\,dy
\longrightarrow0\quad(\ell\downarrow0).
\]
The standard approximate-identity theorem therefore yields, for every \(1\le p<\infty\),
\[
\boxed{H_\ell f=K_{\ell,L}*f\longrightarrow f
\quad\hbox{strongly in }L^p(\mathbb T_L^3),}
\]
with the uniform operator bound
\[
\|H_\ell\|_{L^p\to L^p}\le\|K\|_1.
\]
The same conclusion on \(\mathbb R^3\) follows directly from the scaled convolution kernel \(\ell^{-3}K(x/\ell)\).
## 5. Time-dependent moving filters

Let \(I\Subset(0,T)\) and \(\ell_K(t)=\sqrt{T-t}/K\). Then
\[
\sup_{t\in I}\ell_K(t)\le \frac{\sqrt T}{K}\longrightarrow0.
\]
For \(f\in L^p(I;L^p(\mathbb T_L^3))\), the spatial approximate-identity theorem gives
\[
\|H_{\ell_K(t)}f(t)-f(t)\|_{L^p_x}\longrightarrow0
\quad\hbox{for a.e. }t.
\]
Moreover,
\[
\|H_{\ell_K(t)}f(t)-f(t)\|_{L^p_x}
\le (1+\|K\|_1)\|f(t)\|_{L^p_x}.
\]
Dominated convergence in time proves
\[
\boxed{
H_{\ell_K(t)}f\longrightarrow f
\quad\hbox{strongly in }L^p(I\times\mathbb T_L^3),
\quad 1\le p<\infty.
}
\]
The same argument applies to vector- and tensor-valued fields componentwise. Since the multiplier commutes with spatial derivatives, if \(\nabla u\in L^2\), then
\[
\nabla H_{\ell_K(t)}u
=H_{\ell_K(t)}\nabla u\longrightarrow\nabla u
\quad\hbox{strongly in }L^2.
\]

For a suitable weak Navier--Stokes solution, this supplies the strong convergence steps for \(u\in L^{10/3}\), \(p\in L^{3/2}\), \(u\otimes u\in L^{5/3}\), and \(\nabla u\in L^2\) on compact subterminal cylinders. In particular, it justifies the approximate-identity part of the moving-filter local-energy-defect argument once its cutoff is chosen from this C4 class.

## 6. Moving-filter dilation bound

For \(\rho=\ell_K(t)|\xi|\), the time derivative of the multiplier has symbol
\[
m_K(t,\xi)=-\frac{\rho}{2(T-t)}\chi_4'(\rho)\ge0.
\]
Writing \(z=\rho-1\) on the transition interval,
\[
-\frac12\rho\chi_4'(\rho)
=315(1+z)z^4(1-z)^4
\le315\cdot2\left(\frac14\right)^4
=\frac{315}{128}.
\]
Thus, on every subterminal cylinder with \(T-t\ge\delta>0\),
\[
0\le m_K(t,\xi)\le\frac{315}{128\,\delta}.
\]
For each fixed \(\xi\), \(m_K(t,\xi)\to0\) as \(K\to\infty\), uniformly on such a cylinder. This retains the dominated-convergence argument for the moving-filter residual in \(L^2\). The constant is a convenient exact upper bound, not a claim that the supremum is attained at the transition midpoint.
## 7. Consequence for the local energy defect route

The C4 cutoff can replace a merely C1 cutoff in a coarse-grained local energy identity. It provides all of the following with one explicit choice:

1. a compactly supported radial symbol equal to one near zero;
2. a periodized convolution kernel with uniformly bounded \(L^1\) norm;
3. strong \(L^p\) convergence for every finite \(p\);
4. strong \(L^2\) convergence of filtered gradients;
5. a bounded, nonnegative moving-filter derivative on compact subterminal cylinders.

This closes the multiplier-regularity/approximate-identity obligation in the proposed distributional limit from moving-shell flux to the suitable-weak local energy defect. It does **not** establish that the defect measure is nonzero, construct a suitable weak solution with positive defect from smooth data, or prove finite-time blow-up. The \(K\to\infty\) limit remains local away from \(t=T\) when the moving-filter residual is included.

## 8. Exact-rational regression and validation

The companion test checks the degree-nine polynomial and its factored derivative using fractions.Fraction; verifies the endpoint matching through fourth order; checks monotonicity/range on an exact rational grid; and verifies the exact rational dilation bound \(315/128\). It also checks the transition midpoint and the finite-spectrum vanishing of the moving derivative for sufficiently large \(K\).

The test is an algebraic regression, not a numerical evaluation of the Fourier kernel \(K\). The \(L^1\) kernel theorem above is proved analytically by integration by parts.

Run in all Python optimization modes:
~~~sh
python3 -B -W error -m unittest research.test_ns84_c4_moving_filter_approximate_identity -v
python3 -B -O -W error -m unittest research.test_ns84_c4_moving_filter_approximate_identity -v
python3 -B -OO -W error -m unittest research.test_ns84_c4_moving_filter_approximate_identity -v
~~~

**Evidence:** R1 for the C4 kernel/approximate-identity theorem; R2 for exact-rational polynomial and moving-symbol regressions. This is a technical lemma for the positive-defect route, not a Navier--Stokes blow-up result.
