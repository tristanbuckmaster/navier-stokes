# NS-07-S27 — Signed spherical-mean cancellation removes the pressure-gradient logarithm

**Date:** 2026-12-07
**Status:** exact angular identity plus conditional Calderón–Zygmund tail estimate; no profile or blow-up construction.
**Parent:** NS-07-S25 identifies the physical \(L^2\) logarithmic loss and explicitly lists cancellation of the leading homogeneous stress as a candidate improvement.

## 1. Setup

Assume the profile has the standard far-field bounds, uniformly in similarity time,
\[
|W(s,y)|\le C_0|y|^{-1},\quad
|\nabla W(s,y)|\le C_1|y|^{-2},\quad
|\nabla^2W(s,y)|\le C_2|y|^{-3}
\qquad (|y|\ge r_0).
\tag{1}
\]
Set \(F_{ij}=W_iW_j\) and \(g_{ijk}=\partial_kF_{ij}\). Then
\[
|F|\lesssim r^{-2},\qquad |g|\lesssim r^{-3},\qquad
|\nabla g|\lesssim r^{-4}.
\tag{2}
\]
The pressure is in the canonical whole-space Riesz gauge
\[
p=\mathcal R_i\mathcal R_jF_{ij},
\qquad
\partial_kp=\mathcal R_i\mathcal R_jg_{ijk}.
\tag{3}
\]
The double Riesz transform is an order-zero Calderón–Zygmund operator with kernel \(K_{ij}(z)\) homogeneous of degree \(-3\), smooth away from zero, and of zero spherical mean (plus its standard local distributional term).

## 2. Exact signed angular-mean identity

Write
\[
F_{ij}(s,r,\omega)=r^{-2}H_{ij}(s,\rho,\omega),
\qquad \rho=\log r.
\]
For the \(k\)-th spatial derivative,
\[
r^3g_{ijk}
=\omega_k(\partial_\rho-2)H_{ij}
+\nabla_{S^2}H_{ij}\cdot(e_k-\omega_k\omega).
\tag{4}
\]
Since \(\nabla_{S^2}\omega_k=e_k-\omega_k\omega\) and
\(\Delta_{S^2}\omega_k=-2\omega_k\), integration by parts on \(S^2\) gives
\[
\int_{S^2}\nabla_{S^2}H_{ij}\cdot\nabla_{S^2}\omega_k\,d\omega
=-\int_{S^2}H_{ij}\Delta_{S^2}\omega_k\,d\omega
=2\int_{S^2}\omega_kH_{ij}\,d\omega.
\]
The \(-2H_{ij}\) term in (4) cancels this exactly. Defining the bounded first angular moment
\[
m_{ijk}(s,\rho)=\int_{S^2}\omega_kH_{ij}(s,\rho,\omega)\,d\omega,
\]
we obtain
\[
\boxed{\int_{S^2}r^3g_{ijk}(s,r\omega)\,d\omega
=\partial_\rho m_{ijk}(s,\rho).}
\tag{5}
\]
Because (1) implies \(|H_{ij}|\le C_0^2\), the moment \(m_{ijk}\) is uniformly bounded. Integrating (5) radially therefore yields the signed cancellation
\[
\boxed{
\left|\int_{r_0<|y|<R}g_{ijk}(s,y)\,dy\right|
=\left|m_{ijk}(s,\log R)-m_{ijk}(s,\log r_0)\right|
\le 8\pi C_0^2.
}
\tag{6}
\]
This holds for every \(R\ge r_0\), without assuming that \(rW\) converges, is stationary, or is homogeneous in log radius. In particular it includes bounded log-periodic leading tails.

The absolute integral \(\int_{r_0<|y|<R}|g(y)|dy\) can still grow like \(\log R\). Equation (6) is a signed shell cancellation and must not be replaced by an absolute-value estimate.

## 3. Pressure-gradient estimate without the logarithm

We claim that (1)–(3) imply
\[
\boxed{|\nabla p(s,x)|\lesssim |x|^{-3}\qquad(|x|\ge 4r_0),}
\tag{7}
\]
with constants depending on the profile bounds and the core pressure normalization, but no \(\log|x|\) factor.

Fix \(r=|x|\) and split the singular integral for \(\mathcal R_i\mathcal R_jg_{ijk}(x)\) into five regions.

1. **Core, \(|y|\le r_0\).** Smoothness on the compact core and \(|K(x-y)|\lesssim r^{-3}\) give \(O(r^{-3})\).

2. **Inner region, \(r_0<|y|<r/2\).** Write
   \[
   \int K(x-y)g(y)\,dy
   =K(x)\int g(y)\,dy
   +\int[K(x-y)-K(x)]g(y)\,dy.
   \]
   The first term is \(O(r^{-3})\) by (6). For the second,
   \[
   |K(x-y)-K(x)|\lesssim |y|r^{-4},\qquad
   \int_{r_0<|y|<r/2}|y||g(y)|\,dy\lesssim r,
   \]
   so it is also \(O(r^{-3})\).

3. **Middle region, \(|y|\sim r\) and \(|x-y|\gtrsim r\).** Its volume is \(O(r^3)\), while both \(K(x-y)\) and \(g(y)\) are \(O(r^{-3})\); contribution \(O(r^{-3})\).

4. **Near region, \(|x-y|<r/2\).** Here \(g=O(r^{-3})\), \(\nabla g=O(r^{-4})\). Subtract \(g(x)\) in the principal-value integral; the zero-mean property of the kernel removes the constant part, and the Lipschitz remainder integrates to \(O(r^{-3})\). The local distributional term is \(O(g(x))=O(r^{-3})\).

5. **Far region, \(|y|>3r/2\).** Since \(|x-y|\gtrsim |y|\),
   \[
   \int_{|y|>3r/2}|K(x-y)||g(y)|\,dy
   \lesssim\int_{3r/2}^\infty \rho^{-3}\rho^{-3}\rho^2\,d\rho
   \lesssim r^{-3}.
   \]

Combining the regions proves (7). The logarithm in the absolute-value inner estimate is therefore an artifact of discarding the exact signed angular moment.

## 4. Consequence for the moving-cutoff residual

Under the remaining S4 hypotheses, (7) improves the pressure contribution to
\[
\mathcal L_{\rm sim}W
=\nu\Delta W-\mathbb P\nabla\cdot(W\otimes W)
=O(r^{-3})
\]
in the corresponding pointwise/annular sense. For a fixed physical cutoff \(R=\ell/\sqrt\tau\), this gives
\[
\|\partial_s\widetilde W_R\|_{L^2(\mathcal A)}
=O(R^{-2}),
\qquad
\|\mathcal L_{\rm sim}B_R\|_{L^2_y}=O(R^{-3/2}).
\]
Thus the similarity \(L^2\) correction has no logarithmic loss. After conversion to physical \(L^2_x\), the bound is only \(O(1)\), not \(o(1)\). The leading \(r^{-3}\) coefficient must still cancel, or a stronger remainder estimate must be proved, to close physical \(L^2\) gluing.

This result therefore sharpens NS-07-S25 but does not remove its main physical \(L^2\) obstruction.

## 5. Scope and caveats

- The pressure must be the canonical whole-space Riesz reconstruction; adding an uncontrolled harmonic pressure gradient changes the estimate.
- The derivative bounds in (1) are needed for the near-region Calderón–Zygmund estimate.
- The core contribution must be smooth/integrable and the pressure gauge fixed.
- The identity is componentwise for \(g_{ijk}=\partial_k(W_iW_j)\); no tangential-tail or stationary-homogeneous ansatz is required.
- This is a pressure estimate for a profile satisfying (1), not a proof that the Alpöge–Buckmaster profile satisfies the hypotheses.

## 6. Exact-rational angular regression

\`test_ns07_s27_pressure_signed_angular_mean.py\` checks (5) for deterministic rational polynomial angular data \(H(\rho,\omega)=H_0(\omega)+\rho H_1(\omega)\), using exact sphere moments and \(\mathbb Q\)-arithmetic. It also verifies the radial shell integral telescopes to the bounded moment difference. It does not numerically certify the singular-integral estimate (7).

Run:
\[
\texttt{python3 -B -W error research/test\_ns07\_s27\_pressure\_signed\_angular\_mean.py}
\]
