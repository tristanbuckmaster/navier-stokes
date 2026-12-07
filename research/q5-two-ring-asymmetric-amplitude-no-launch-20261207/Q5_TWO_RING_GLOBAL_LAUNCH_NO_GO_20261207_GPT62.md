# Q5 symmetric two-Gaussian pure-swirl launch: global anti-compression certificate

**Date:** 2026-12-07 UTC  
**Status:** exact global no-go result for one explicit smooth finite-energy initial-data family. Scratch-only; not committed. This is not a blow-up theorem.

## 1. Initial data and question

For any separation \(\delta\geq0\), take
\[
u_r(0)=u_z(0)=0,\qquad u_\theta(0,r,z)=r\eta_\delta(r,z),
\]
\[
\eta_\delta(r,z)=e^{-r^2/2}
\left(e^{-(z-\delta)^2/2}+e^{-(z+\delta)^2/2}\right).
\]
This is smooth, axisymmetric, divergence-free and finite-energy. Let \(m_4\) be the physical Q5 quartic compression clock. The exact launch identity is
\[
m_4'(0)=\frac{\Phi(\delta)}{Z_4(\delta)},\qquad Z_4(\delta)>0,
\]
where \(\Phi=I_\Pi-I_{\eta^2}\) is the pressure-minus-swirl contribution. Thus positive initial compression is equivalent to \(\Phi(\delta)>0\).

The earlier sixth-order Taylor calculation did not settle the sign at finite separation. The result below closes that sign question for this entire equal-width, equal-amplitude, symmetric two-Gaussian family.

## 2. Stable positive-kernel representation

The exact Fourier reduction gives
\[
I_\Pi(\delta)=\frac{1}{64\sqrt2}
\int_{\mathbb R}R(k)e^{-3k^2/8}G_\delta(k)\,dk,
\]
where
\[
G_\delta(k)=
(\cos(k\delta)+e^{-\delta^2})
\left(2\cos(k\delta)+8e^{-3\delta^2/2}\cos(k\delta/2)
+6e^{-2\delta^2}\right),
\]
and
\[
R(k)=\pi\int_0^\infty\frac{x^2e^{-3x/8}}{x+k^2}\,dx>0.
\]

Define the even cosine transform
\[
K(d)=\int_{\mathbb R}R(k)e^{-3k^2/8}\cos(kd)\,dk.
\]
Using \(1/(x+k^2)=\int_0^\infty e^{-t(x+k^2)}dt\), then evaluating the Gaussian \(x\)- and \(k\)-integrals, gives
\[
K(d)=2\pi^{3/2}\int_{3/8}^{\infty}
u^{-7/2}e^{-d^2/(4u)}\,du.
\]
In particular \(K(d)>0\), \(K\) is strictly decreasing for \(d>0\), and
\[
f(d):=\frac{K(d)}{K(0)}
=\frac52\int_0^1t^{3/2}e^{-2d^2t/3}\,dt,
\qquad f(0)=1.
\]
The last formula is numerically stable and proves \(f\) is positive and decreasing.

Expanding \(G_\delta\) into cosines gives
\[
\begin{aligned}
G_\delta(k)={}&1+6e^{-3\delta^2}+\cos(2k\delta)\\
&+(2e^{-\delta^2}+6e^{-2\delta^2})\cos(k\delta)\\
&+(4e^{-3\delta^2/2}+8e^{-5\delta^2/2})\cos(k\delta/2)\\
&+4e^{-3\delta^2/2}\cos(3k\delta/2).
\end{aligned}
\]
Consequently, using the exact endpoint normalization
\(I_\Pi(0)=\frac45 I_{\eta^2}(0)\), define
\[
\begin{aligned}
C(\delta)={}&1+6e^{-3\delta^2}+f(2\delta)\\
&+(2e^{-\delta^2}+6e^{-2\delta^2})f(\delta)\\
&+(4e^{-3\delta^2/2}+8e^{-5\delta^2/2})f(\delta/2)\\
&+4e^{-3\delta^2/2}f(3\delta/2),
\end{aligned}
\]
\[
B(\delta)=2+12e^{-5\delta^2/3}
+30e^{-8\delta^2/3}+20e^{-3\delta^2}.
\]
Then the complete pressure gap is exactly
\[
\boxed{\frac{\Phi(\delta)}{I_{\eta^2}(0)}
=\frac{C(\delta)}{40}-\frac{B(\delta)}{64}.}
\]
Every nonconstant summand of \(C\) is a product of positive decreasing functions; hence \(C\) is decreasing. \(B\) is also decreasing. This monotonicity is what permits a finite interval cover.

## 3. Certified compact-range sign: \(0\leq\delta\leq4\)

For \(x\geq0\),
\[
e^{-x}\leq(1+x/8)^{-8},
\]
because \(\log(1+y)\leq y\). Partition \(0\leq t\leq1\) into 100 exact decimal panels \(t_j=j/100\). On panel \([t_j,t_{j+1}]\), bound \(t^{3/2}\leq t_{j+1}^{3/2}\) and the exponential by its value at \(t_j\). This yields the explicit upper sum
\[
f(d)\leq F_8^+(d):=
\frac1{40}\sum_{j=0}^{99}
\left(\frac{j+1}{100}\right)^{3/2}
\left(1+\frac{d^2j}{1200}\right)^{-8}.
\]
This is an upper Riemann sum, not a quadrature approximation.

For each \(i=0,\ldots,399\), let
\(d_i=i/100\), \(d_{i+1}=(i+1)/100\). Monotonicity gives
\[
C(\delta)\leq C_8^+(d_i),\qquad
B(\delta)\geq B(d_{i+1})
\quad(\delta\in[d_i,d_{i+1}]),
\]
where \(C_8^+\) is obtained by replacing each \(f\) in \(C\) by \(F_8^+\).

The companion verifier check_q5_two_ring_global_launch_no_go_20261207.py evaluates the finite sums and elementary exponentials with 50-digit outward-rounded mpmath.iv interval arithmetic. All 400 intervals pass. The smallest certified lower bound for
\[
\frac58 B(d_{i+1})-C_8^+(d_i)
\]
is
\[
0.08306004843700819698844837297154399269917153219776\ldots
\]
on the interval \([1.19,1.20]\). In particular the margin is strictly greater than \(0.083\). Therefore
\[
\boxed{\frac{\Phi(\delta)}{I_{\eta^2}(0)}
<-\frac{0.083}{40}=-0.002075
\quad(0\leq\delta\leq4).}
\]

## 4. Analytic tail: \(\delta\geq4\)

Extend the integral defining \(f\) to \(t\in[0,\infty)\):
\[
f(d)\leq\frac52\int_0^\infty t^{3/2}e^{-2d^2t/3}\,dt
=\frac{15\sqrt\pi}{8}\left(\frac{2d^2}{3}\right)^{-5/2}.
\]
At \(d=2\delta\),
\[
f(2\delta)
\leq \frac{135}{1024}\sqrt{\frac{3\pi}{2}}\,\delta^{-5}
<\frac{297}{1024}\delta^{-5},
\]
using \(\pi<22/7\) and \(\sqrt{33/7}<11/5\).

Since \(f\leq1\), for \(\delta\geq4\),
\[
C(\delta)
\leq1+f(2\delta)+30e^{-16}
<1+\frac{297}{1048576}+\frac{30}{65536}
<1.000742.
\]
Also \(B(\delta)\geq2\), so \(5B/8\geq1.25\). Hence \(C<5B/8\) and
\[
\frac{\Phi(\delta)}{I_{\eta^2}(0)}
< -0.00623\qquad(\delta\geq4).
\]

## 5. Conclusion and scope

Combining the compact interval certificate and the analytic tail proves
\[
\boxed{\Phi(\delta)<0\quad\text{for every }\delta\geq0.}
\]
Thus this symmetric equal-width two-Gaussian pure-swirl family is strictly anti-compressive at launch. The high-precision diagnostic maximum of the normalized gap is approximately \(-0.00482005894986919\) near \(\delta=1.37025048\); this numerical extremum is not used in the proof.

This is a genuine global no-go theorem for the stated family of smooth finite-energy unforced Navier–Stokes initial data. It does **not** rule out:
- unequal lobe amplitudes or widths;
- three or more lobes or non-Gaussian profiles;
- nonzero initial meridional strain;
- positive compression at later times;
- finite-time blow-up by another mechanism.

The next Q5 branch should therefore stop spending effort on this symmetric two-lobe pure-swirl launch. Prioritize a circulation-compatible seed with nonzero meridional strain and prove a same-trajectory source estimate retaining pressure, swirl, diffusion, and all boundary terms.

**Verification classification:** exact Fourier/kernel reduction; explicit monotone interval cover with outward-rounded interval evaluation; analytic tail bound. Not a time-evolution computation, not a PDE trajectory estimate, and not a blow-up theorem.


## 6. Pressure/sign convention check

Here \(\Pi=p_r/r\) is the physical pressure term in
\[
D_tA=-A^2+\eta^2-\Pi+\nu\Delta_5A.
\]
For zero initial meridional velocity, the pressure Poisson equation gives
\[
\Pi=\eta^2-P_z\eta^2,\qquad
P_z=-\partial_{zz}(-\Delta_5)^{-1}.
\]
Thus \(P_4=\int\eta^4\Pi\,d\mu_5\), \(C_6=\int\eta^6\,d\mu_5\), and
\[
m_4'(0)=\frac{P_4-C_6}{Z_4}
=\frac{\Phi(\delta)}{Z_4}.
\]
The Fourier kernel expression above is for the physical pressure average \(P_4\), not for \(P_z\eta^2\) alone. At \(\delta=0\), the isotropic five-dimensional Gaussian gives \(P_4/C_6=4/5\), consistent with the computed \(C(0)/40=4/5\) and the complementary \(P_z\) fraction \(1/5\). This fixes the sign and normalization convention.