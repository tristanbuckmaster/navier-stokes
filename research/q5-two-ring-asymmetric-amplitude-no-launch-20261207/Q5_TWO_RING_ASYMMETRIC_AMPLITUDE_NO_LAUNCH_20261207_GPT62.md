# Q5 asymmetric two-Gaussian pure-swirl launch: amplitude-majorization no-go

**Date:** 2026-12-07 UTC  
**Classification:** exact analytic extension of the symmetric two-Gaussian launch no-go. The amplitude ratio is arbitrary and nonnegative. This is an initial-time sign theorem for one finite-energy pure-swirl family, not a Navier–Stokes blow-up theorem.

## 1. Family and theorem

For \(\delta\geq0\), \(a,b\geq0\), \(a+b=1\), set
\[
u_r=u_z=0,\qquad u_\theta=r\eta_{\delta,a,b},
\]
\[
\eta_{\delta,a,b}(r,z)
=e^{-r^2/2}\left(
a e^{-(z-\delta)^2/2}
+b e^{-(z+\delta)^2/2}
\right).
\]
The normalization \(a+b=1\) loses no amplitude ratios: multiplying both amplitudes by a common positive constant multiplies both terms in the quartic launch numerator by its sixth power and therefore cannot change the sign.

Let \(p=ab\in[0,1/4]\). The result proved below is
\[
\boxed{\partial_p\Psi(\delta,p)>0\quad(\delta>0),}
\]
where \(\Psi\) is the pressure-minus-swirl quartic launch numerator normalized by the one-lobe amplitude-one reference. Hence, for every fixed separation, the largest launch numerator occurs at equal amplitudes \(a=b=1/2\). The already certified symmetric two-Gaussian theorem says that this maximum is strictly negative for every \(\delta\geq0\). Therefore
\[
\boxed{\Phi(\delta,a,b)<0
\quad\text{for all }\delta\geq0,\ a,b\geq0,\ a+b>0.}
\]
No amplitude imbalance in this equal-width, symmetric-center two-lobe family can produce positive initial quartic compression.

## 2. Exact pressure and swirl reductions

Use the same positive cosine kernel as the symmetric calculation:
\[
f(s)=\frac{K(s)}{K(0)}
=\frac52\int_0^1 t^{3/2}e^{-2s^2t/3}\,dt.
\]
It obeys the elementary sharp range bounds
\[
e^{-2s^2/3}\leq f(s)\leq1.
\tag{1}
\]
The axial Fourier factors are
\[
\widehat{h^2}(k)=\sqrt\pi e^{-k^2/4}
\left(a^2e^{-ik\delta}+b^2e^{ik\delta}
+2ab e^{-\delta^2}\right),
\]
and
\[
\widehat{h^4}(k)=\sqrt{\frac\pi2}e^{-k^2/8}
\sum_{j=0}^4 {4\choose j}a^jb^{4-j}
e^{((j-2)^2-4)\delta^2/2}
e^{-i(j-2)k\delta/2}.
\]
Pairing these factors against the positive radial pressure kernel and grouping equal cosine distances gives a symmetric polynomial in \(a,b\), hence a cubic in \(p=ab\):
\[
C(p,\delta)=1+c_1p+c_2p^2+c_3p^3,
\]
where
\[
\begin{aligned}
c_1={}&-6+4e^{-3\delta^2/2}f(\delta/2)
             +2e^{-\delta^2}f(\delta),\\
c_2={}&9-16e^{-3\delta^2/2}f(\delta/2)
 +8e^{-5\delta^2/2}f(\delta/2)
 -8e^{-\delta^2}f(\delta)
 +6e^{-2\delta^2}f(\delta)+f(2\delta),\\
c_3={}&-2+12e^{-3\delta^2}
 +8e^{-3\delta^2/2}f(\delta/2)
 -16e^{-5\delta^2/2}f(\delta/2)\\
&+4e^{-\delta^2}f(\delta)
 -12e^{-2\delta^2}f(\delta)
 +8e^{-3\delta^2/2}f(3\delta/2)-2f(2\delta).
\end{aligned}
\tag{2}
\]
The sixth-power swirl integral is elementary and has the matching cubic form
\[
H(p,\delta)=1+h_1p+h_2p^2+h_3p^3,
\]
with
\[
\begin{aligned}
h_1={}&6(e^{-5\delta^2/3}-1),\\
h_2={}&9-24e^{-5\delta^2/3}+15e^{-8\delta^2/3},\\
h_3={}&-2+12e^{-5\delta^2/3}
 -30e^{-8\delta^2/3}+20e^{-3\delta^2}.
\end{aligned}
\tag{3}
\]
With the one-lobe amplitude-one normalization, the exact launch numerator is
\[
\boxed{\Psi(p,\delta)=\frac45 C(p,\delta)-H(p,\delta).}
\tag{4}
\]
At \(p=1/4\), \(a=b=1/2\), (4) is exactly the earlier symmetric formula
\[
\Psi(1/4,\delta)
=\frac{C_{\rm sym}(\delta)}{40}
-\frac{B_{\rm sym}(\delta)}{64}.
\tag{5}
\]
The equality (5), including all normalization factors, is checked by the exact algebra script.

## 3. Monotonicity in the amplitude product

Set
\[
q(p,\delta)=\frac1{64}\partial_p\Psi
=\frac{C_p}{80}-\frac{H_p}{64}.
\]
It is a quadratic in \(p\). On \(0\leq p\leq1/4\), write its degree-two Bernstein representation using \(x=4p\):
\[
q(p,\delta)=
\beta_0(1-x)^2
+2\beta_1x(1-x)+\beta_2x^2.
\tag{6}
\]
Direct expansion of (2)–(3) gives
\[
\begin{aligned}
\beta_0={}&\frac{
8e^{-3\delta^2/2}f(\delta/2)
+4e^{-\delta^2}f(\delta)
+3-15e^{-5\delta^2/3}}{160},\\
\beta_1={}&\frac{
32e^{-5\delta^2/2}f(\delta/2)
+24e^{-2\delta^2}f(\delta)
+4f(2\delta)+15-75e^{-8\delta^2/3}}{1280},\\
\beta_2={}&\frac1{2560}\big[
-80e^{-3\delta^2/2}f(\delta/2)
+32e^{-5\delta^2/2}f(\delta/2)\\
&-40e^{-\delta^2}f(\delta)
+24e^{-2\delta^2}f(\delta)
+48e^{-3\delta^2/2}f(3\delta/2)\\
&+4f(2\delta)+15+150e^{-5\delta^2/3}
-75e^{-8\delta^2/3}-78e^{-3\delta^2}
\big].
\end{aligned}
\tag{7}
\]

Apply (1) to the positive \(f\)-terms and \(f\leq1\) to the negative \(f\)-terms. This yields
\[
\beta_0\geq\frac{3(1-e^{-5\delta^2/3})}{160}\geq0,
\tag{8}
\]
\[
\beta_1\geq\frac{15(1-e^{-8\delta^2/3})}{1280}\geq0.
\tag{9}
\]
For the last coefficient put \(t=e^{-\delta^2/6}\in(0,1]\). The same bounds give
\[
\beta_2\geq
\frac{15+150t^{10}-80t^9-40t^6-15t^{16}-30t^{18}}{2560}.
\tag{10}
\]
The numerator factors exactly:
\[
15+150t^{10}-80t^9-40t^6-15t^{16}-30t^{18}
=5(1-t)Q(t),
\]
where
\[
\begin{aligned}
Q(t)={}&6t^{17}+6t^{16}
+9(t^{15}+t^{14}+t^{13}+t^{12}+t^{11}+t^{10})\\
&-21t^9-5t^8-5t^7-5t^6
+3(t^5+t^4+t^3+t^2+t+1).
\end{aligned}
\tag{11}
\]
The degree-17 Bernstein coefficients of \(Q\) on \([0,1]\), in increasing order, are
\[
\left(
3,\frac{54}{17},\frac{27}{8},\frac{18}{5},\frac{27}{7},
\frac{54}{13},\frac{13921}{3094},\frac{11922}{2431},
\frac{5943}{1105},\frac{72042}{12155},\frac{15900}{2431},
\frac{11100}{1547},\frac{1707}{221},\frac{4758}{595},
\frac{39}{5},\frac{128}{17},\frac{192}{17},48
\right).
\tag{12}
\]
Every coefficient is strictly positive. Since the Bernstein basis is nonnegative and sums to one, \(Q(t)>0\) throughout \([0,1]\). Thus
\[
\beta_2\geq\frac{(1-t)Q(t)}{512}\geq0.
\tag{13}
\]
For every \(\delta>0\), (8), (9), and (13) are strict. Equation (6) then proves
\[
\partial_p\Psi(p,\delta)=64q(p,\delta)>0
\quad(0\leq p\leq1/4,\ \delta>0).
\tag{14}
\]
At \(\delta=0\), the two lobes coincide and \(\Psi\) is independent of \(p\), with value \(-1/5\).

## 4. Global conclusion for the amplitude ratio

For fixed \(\delta>0\), (14) makes the equal-amplitude point \(p=1/4\) the unique maximizer of the launch numerator over every nonnegative amplitude ratio. The previous symmetric theorem certifies
\[
\Psi(1/4,\delta)<0\qquad\text{for every }\delta\geq0.
\]
Combining this with (14) gives
\[
\boxed{\Psi(p,\delta)\leq\Psi(1/4,\delta)<0
\quad\text{for every }p\in[0,1/4],\ \delta\geq0.}
\]
Therefore the equal-width, two-lobe pure-swirl Gaussian family is anti-compressive at launch for every nonnegative amplitude ratio, not merely for equal amplitudes.

## 5. Exact verification and provenance

The checker check_q5_two_ring_asymmetric_amplitude_no_launch.py uses only Python's exact Fraction arithmetic. It independently expands the direct source/test Fourier product and the sixth-power swirl integral in \(a,b\), substitutes \(b=1-a\), verifies both cubic \(p=ab\) formulas, checks the equal-amplitude reduction, verifies all three Bernstein-coefficient identities, checks the exact factorization in (11), and recomputes all 18 rational Bernstein coefficients in (12).

- Normal, -O, and -OO checker outputs are byte-identical.
- Exact algebra checker SHA-256: b5d065232923fc897f94cbe5e2b793b99001b744db42a09cd952edb234e2ce10.
- Symmetric parent proof SHA-256: 1613d3f3a5b9d311f5f3db9ff94771219c6366c644d395fece0c7f0ea0c64c1a.
- Symmetric parent interval checker SHA-256: 25ec263c20c9010e41195503506a3eb2fbf515507094225a2bb66ab057009a06.

An exploratory binary64 grid over 32,481 \((\delta,\ b/a)\) pairs also found its least-negative value at equal amplitudes, near \(\delta=1.37\). This grid is diagnostic only; it is not used in the proof.

## 6. Scope and next Q5 branch

This theorem rules out positive initial quartic compression only for:
- two Gaussian lobes of equal radial and axial widths;
- fixed symmetric centers \(+\delta\) and \(-\delta\);
- nonnegative lobe amplitudes;
- zero initial meridional velocity.

It does not rule out unequal widths, three or more lobes, non-Gaussian profiles, sign-changing swirl, nonzero meridional strain, later-time compression, or another blow-up mechanism. The next launch search must change at least one of those structural features. In particular, the meridional-strain and pressure-screened seed branches remain distinct candidates and require their own same-trajectory pressure, diffusion, swirl, and boundary receipts.

**Evidence level:** exact Fourier reduction plus exact algebraic amplitude-majorization lemma, combined with the previous outward-rounded global symmetric-separation certificate. Not a Navier–Stokes evolution estimate and not a blow-up theorem.