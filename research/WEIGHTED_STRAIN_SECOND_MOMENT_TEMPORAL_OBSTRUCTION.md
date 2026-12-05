# Weighted strain second moment: Sobolev reduction and temporal obstruction

**Date:** 2026-12-05  
**Status:** conditional analytic estimate plus a sharp obstruction to closing it from the period enstrophy balance alone. Not a profile construction or blow-up theorem.

## 1. Target quantity

Let (W(s,y)) be a smooth divergence-free profile on (mathbb R^3), set
[
Omega=\nabla\times W,\qquad S=\tfrac12(\nabla W+\nabla W^T),
\quad X(s)=\|\nabla W(s)\|_2,\quad Y(s)=\|\Delta W(s)\|_2.
]
For a nonzero profile, the period-averaged enstrophy-weighted second moment is
[
Q_P=\frac{\int_0^P\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy\,ds}
{\int_0^P\|\Omega(s)\|_2^2\,ds}.
]
Since (\lambda_{\max}(S)^2\le |S|_F^2), this quantity is bounded by a strain-square numerator.

## 2. Spatial Sobolev reduction

At each fixed similarity time, assume (\Omega\in\dot H^1), (S\in H^1\cap L^2), and the standard homogeneous Sobolev and Gagliardo–Nirenberg inequalities on (\mathbb R^3):
[
\|\Omega\|_6\le C_S\|\nabla\Omega\|_2,
\qquad
\|S\|_3^2\le C_G^2\|S\|_2\|\nabla S\|_2.
]
For divergence-free decaying (W),
[
\|\Omega\|_2=\|\nabla W\|_2=X,
\quad \|\nabla\Omega\|_2=\|\Delta W\|_2=Y,
\quad \|S\|_2\le X,
\quad \|\nabla S\|_2\le\|\nabla^2W\|_2=Y.
]
Hölder therefore gives
[
\begin{aligned}
I(s)&=\int |\Omega|^2\lambda_{\max}(S)^2\,dy\\
&\le\|\Omega\|_6^2\|S\|_3^2
\le C_S^2C_G^2 X(s)Y(s)^3.
\end{aligned}
]
Consequently,
[
\boxed{Q_P\le C_S^2C_G^2
\frac{\int_0^P X(s)Y(s)^3\,ds}{\int_0^P X(s)^2\,ds}.}
\tag{1}
]
The inequality is rigorous under the stated spatial hypotheses. It is not a numerical bound until the right-hand temporal quotient is controlled.

## 3. Why the known enstrophy balance does not close (1)

For a smooth decaying periodic or fixed-rotation relative-periodic profile, the enstrophy identity gives
[
\int_0^P Y(s)^2\,ds
\quad\text{and}\quad
\int_0^P X(s)^2\,ds
]
as finite quantities linked by the integrated nonlinear stretching balance. It does not, by itself, give a uniform (L^3_s) bound for (Y).

Even with (X(s)\equiv1), an (L^2_s) bound on (Y) cannot control (\int Y^3\,ds). On a unit period, let (Y_n) be a smooth bump of height comparable to (n) and width comparable to (n^{-2}). Then
[
\int_0^1Y_n^2\,ds\asymp1,
\qquad
\int_0^1Y_n^3\,ds\asymp n.
]
Thus no universal estimate of the cubic temporal moment follows from the quadratic temporal moment alone. The companion exact-rational discrete model checks this scaling.

A sufficient additional input would be (Y\in L^3(0,P)) with a quantitative bound. A stronger sufficient input is (Y\in L^4(0,P)), since interpolation on a finite period yields
[
\|Y\|_{L^3_s}^3\le
\|Y\|_{L^2_s}\|Y\|_{L^4_s}^{2}.
]
A uniform-in-time bound for (Y) is another sufficient but substantially stronger hypothesis.

## 4. What must be derived next

The missing estimate must come from the profile equation or the actual certified profile data, not from relabeling the already-known enstrophy identity.

Investigate separately:

1. Whether the profile equation and available smoothness estimates imply a quantitative (L^3_sL^2_y) bound for (\Delta W).
2. Whether the numerical certificate controls a stronger temporal norm or a pointwise-in-(s) dissipation envelope.
3. Whether the vorticity/strain alignment defect yields a different estimate avoiding (Y^3).
4. Whether a counterexample at the level of abstract time functions can be upgraded to a sequence of divergence-free profile test fields (this would still not be a sequence of PDE solutions).

Do not claim that the temporal spike model is a Navier–Stokes counterexample. It only proves that the existing (L^2_s) information is insufficient to close this particular interpolation route.

## 5. Conclusion

The spatial estimate (1) converts the desired weighted strain moment into a cubic-in-time dissipation quantity. This is a useful reduction, but the period enstrophy balance alone supplies only quadratic temporal dissipation control. The proposed second-moment route therefore remains open until a genuinely stronger PDE or certificate estimate is established.

**Classification:** conditional Sobolev estimate and exact temporal-integrability obstruction; no profile existence, certificate verification, stability theorem, or finite-time blow-up result.
