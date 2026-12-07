# NS-11-S1 — Sharp mass–second-moment normalizer for the Q5 p=365 receiver

**Date:** 2026-12-07 UTC
**Evidence:** R1, exact variational inequality with a conditional Q5 application.
**Canonical base:** `MatthewUtzig/navier-stokes` main `6baf0b100d4dc862594da583395d2d6f18fa8fc7`.
**Parent task:** NS-11, Q5 moving-core mass, pressure and Riccati/Fisher feedback.

## 1. Theorem

Let (n\ge1), (p>1), and (f\ge0) be measurable on \(\mathbb R^n\), with
\[
M=\int_{\mathbb R^n}f(x)\,dx\in(0,\infty),\qquad
Q=\int_{\mathbb R^n}|x|^2f(x)\,dx\in(0,\infty).
\]
If \(f\notin L^p\), the inequality below is immediate. Otherwise define
\[
B_n(\beta)=\frac{\pi^{n/2}\Gamma(\beta+1)}
 {\Gamma(\beta+1+n/2)},\qquad
c_{n,p}=\frac{n+2/(p-1)+2}{n},
\]
and
\[
C_{n,p}=c_{n,p}^{-n(p-1)/2}
 \frac{B_n(p/(p-1))}{B_n(1/(p-1))^p}.
\]
Then
\[
\boxed{
\int f^p\,dx\ge C_{n,p}
 M^{p+n(p-1)/2}Q^{-n(p-1)/2}.}
\tag{1}
\]
The constant is sharp. Equality holds uniquely up to null sets at
\[
f_*(x)=A_0\left(1-\frac{|x|^2}{R^2}\right)_+^{1/(p-1)},
\quad R^2=c_{n,p}\frac QM,
\quad A_0=\frac{M}{R^n B_n(1/(p-1))}.
\]
If only (Q\le\overline Q) is known, (1) remains valid with \(\overline Q\) in place of (Q).

## 2. Moment calculation

For \(\beta>-1\), polar coordinates and the beta integral give
\[
\int_{|x|<R}\left(1-\frac{|x|^2}{R^2}\right)^\beta dx
=R^nB_n(\beta),
\]
and
\[
\int_{|x|<R}|x|^2
 \left(1-\frac{|x|^2}{R^2}\right)^\beta dx
=R^{n+2}\frac{n}{n+2\beta+2}B_n(\beta).
\]
Put \(\alpha=1/(p-1)\). The displayed (A_0,R) give
\[
\int f_*=A_0R^nB_n(\alpha)=M,
\]
\[
\int |x|^2f_*
=M R^2\frac{n}{n+2\alpha+2}=Q.
\]
Also
\[
\int f_*^p
=A_0^pR^nB_n(p\alpha)
=C_{n,p}M^{p+n(p-1)/2}Q^{-n(p-1)/2}.
\]

## 3. Global optimality

This is a global convexity certificate, not merely an Euler–Lagrange stationary point. Set
\[
\lambda_0=-pA_0^{p-1},\qquad
\lambda_2=\frac{pA_0^{p-1}}{R^2},
\]
\[
h(x)=p f_*(x)^{p-1}+\lambda_0+\lambda_2|x|^2.
\]
Since \(\alpha(p-1)=1\),
\[
h(x)=
\begin{cases}
0,&|x|\le R,\\
pA_0^{p-1}(|x|^2/R^2-1),&|x|>R.
\end{cases}
\]
Thus \(h\ge0\) and \(hf_*=0\). For any competitor \(g\ge0\) with the same mass and second moment, convexity gives
\[
g^p\ge f_*^p+p f_*^{p-1}(g-f_*).
\]
Integrating and using the two constraints,
\[
\begin{aligned}
\int(g^p-f_*^p)
&\ge \int h(g-f_*)-
 \lambda_0\int(g-f_*)-
 \lambda_2\int |x|^2(g-f_*)\\
&=\int hg\ge0.
\end{aligned}
\]
Strict convexity of \(t\mapsto t^p\) gives uniqueness up to null sets. This proves sharpness over the full nonnegative admissible class.

## 4. Q5 specialization

For the five-dimensional lifted density and \(p=365\),
\[
\alpha=\frac1{364},\quad
c_{5,365}=\frac{255}{182},\quad
\frac{5(365-1)}2=910,\quad
365+910=1275.
\]
Hence
\[
Z_{365}=\int_{\mathbb R^5}f^{365}\,dY
\ge C_{5,365}M^{1275}Q^{-910},
\]
where
\[
C_{5,365}=\left(\frac{255}{182}\right)^{-910}
\frac{B_5(365/364)}{B_5(1/364)^{365}}
\approx2.220908730233\times10^{-396}.
\]
For comparison, the half-mass Chebyshev/Hölder receiver has
\[
C_{\rm old}=2^{-1275}\left(\frac{8\pi^2}{15}\right)^{-364}
\approx4.30636897824\times10^{-647}.
\]
Thus \(C_{5,365}/C_{\rm old}\approx5.15726530043\times10^{250}\). In the cube-root normalizer multiplier this is a coefficient improvement of approximately \(3.72225816290\times10^{83}\), equivalent at the (Q^{910/3}) power to a factor of about (1.88585437342) in the second-moment input.

For \(\rho_{365}=f^{365}/Z_{365}\) and \(K=\|f\|_\infty\), (1) gives the exact conditional receiver
\[
\|\rho_{365}\|_\infty^{1/3}
\mathcal I(\rho_{365})^{2/3}
\le C_{5,365}^{-1/3}
 \left(\frac KM\right)^{365/3}
 \left(\frac QM\right)^{910/3}
 \mathcal I(\rho_{365})^{2/3}.
\tag{2}
\]
If, separately, the same solution satisfies
\[
K(t)\le K(s)\exp\left(2\int_s^t\|A_-(\tau)\|_\infty d\tau\right),
\]
then the peak factor in (2) acquires the corresponding exponential with exponent \(730/3\) times that exposure. This last estimate is conditional and is not supplied by the variational theorem.

## 5. Dependency and provenance

The source deposit is `20261206T2355Z-q5-p365-sharp-moment-lp-gpt62` on X48. Its package checksum manifest was verified in this session. Its parent normalizer note SHA-256 is `6cbfcd05d809add13806e21cda13d02114e39282fa3f5f51eb924368a69b8a29`; the Fisher crosswalk SHA-256 is `a191b24043e4dfe52a20a1db5bf4dc5ab141a78b60b1903799d97e01ef6c820c`. The deposit recorded AvenueCo main `fc794bfdffa428d0136d6f6b7b62f8a8a36ce046` as its 23:46 UTC observation; the later live AvenueCo main readback was `334d2ac3ed36fd801536a4e718723ca3f6ecb60e`. The canonical integration target for this contribution is MatthewUtzig/navier-stokes, not the donor.

The original Q5 initial-data and source hashes are not present in the parent receiver notes. Therefore this PR records a general sharp inequality and its p=365 conditional specialization only. It does not certify that p=365 is the final selected observer for the canonical Q5 IVP.

## 6. Explicit limitations and next obligations

This result does **not** establish any of the following:
- a same-trajectory upper for the centered second moment (Q);
- a same-trajectory negative-strain exposure or peak bound;
- a lower bound for the Gaussian-reference normalizer with the exact canonical center;
- a pointwise or sufficiently strong time-integrated relative-Fisher upper;
- pressure, swirl, viscosity or boundary-source closure;
- a positive complete Picone margin, smooth-continuation contradiction, or finite-time breakdown.

The p=365 powers (Q^{910/3}) and the strain-exposure exponent (730/3) are highly sensitive. The earlier Gaussian-core receiver may be stronger if its initial Gaussian lower envelope and same-trajectory OSL hypotheses are verified. This sharp mass–moment theorem is the best possible fallback using only mass and second moment; it should not be advertised as the best possible receiver with additional Gaussian information.

**Evidence classification:** R1 analytic inequality. Numerical PDE replay and directed interval certificate: NOT RUN. Blow-up: NOT PROVED.
