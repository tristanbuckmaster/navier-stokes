# Near-resonant degree-one pressure response to a subleading DSS tail

Date: 2026-12-07  
Status: exact conditional homogeneous-mode calculation; no candidate profile or blow-up solution is constructed.

## 1. Motivation

For an exactly homogeneous degree -1 solenoidal leading velocity tail, the degree-one coefficient of the degree -4 pressure-Poisson source cancels identically by the annular-flux identity. This removes the exact r^-2 log(r) Y_1 pressure resonance at leading order. It does not give a uniform estimate for nonhomogeneous remainders: the next radial homogeneity is close to the resonant exponent when its decay gap is small.

## 2. Exact inversion away from resonance

Use the pressure convention
\[
-\Delta q=h\,r^{-4-\delta}Y_1,\qquad \delta>0.
\]
For a scalar spherical harmonic of degree one,
\[
\Delta(r^\alpha Y_1)
=\big(\alpha(\alpha+1)-2\big)r^{\alpha-2}Y_1.
\]
Set \(\alpha=-2-\delta\). Then
\[
\alpha(\alpha+1)-2=\delta(\delta+3).
\]
Therefore the homogeneous-power particular solution in this mode is
\[
\boxed{q_{1,\delta}(r)
=-\frac{h}{\delta(\delta+3)}r^{-2-\delta}Y_1.}
\]
Its radial pressure gradient is
\[
\boxed{\partial_rq_{1,\delta}
=\frac{h(2+\delta)}{\delta(\delta+3)}
r^{-3-\delta}Y_1.}
\]
Both identities are exact for every \(\delta>0\).

## 3. Quantitative near-resonance loss

The inverse multiplier obeys
\[
\frac{1}{\delta(\delta+3)}
\sim \frac{1}{3\delta}\quad(\delta\downarrow0).
\]
Thus an unweighted bound \(|h|\le H\) yields a pressure coefficient bound of order \(H/\delta\), not a bound uniform in the tail gap. A family of remainders with gaps \(\delta_n\downarrow0\) has uniformly bounded degree-one pressure coefficients only if its resonant source coefficients satisfy at least \(|h_n|=O(\delta_n)\), up to the exact factor \(\delta_n+3\). The pressure-gradient coefficient has the same necessary scale because \((2+\delta_n)/(\delta_n+3)\to2/3\).

This is a small-denominator effect, not evidence that the pressure actually diverges: the coefficient h may itself vanish with delta, or additional global cancellations may occur.

## 4. Matching to the exactly homogeneous cancellation

At \(\delta=0\), the power-law inversion is singular. The exact homogeneous solenoidal degree -1 identity gives zero degree-one coefficient of the degree -4 source, so one must not take an arbitrary nonzero fixed h through the limit \(\delta\to0\).

The compatibility statement is:
- exact homogeneous leading tail: the degree-one resonant source is zero;
- subleading tail with fixed positive gap: invert with multiplier \(-1/[\delta(\delta+3)]\);
- families of shrinking gaps: prove matching O(delta) cancellation in the source coefficient before claiming uniform pressure control.

The free harmonic r^-2 Y_1 pressure mode remains a separate global-gauge/reconstruction question.

## 5. Consequence for DSS certificate audits

A certificate-to-profile proof that supplies only a qualitative remainder \(R=O(r^{-1-\delta})\) with no uniform lower bound on delta, and no corresponding estimate on the degree-one pressure-Poisson coefficient, does not automatically provide a uniform pressure-tail bound. The proof audit should record the pair (delta,h_1), not just the velocity remainder exponent.

A useful interval-certificate target is
\[
\mathcal P_1=\frac{|h_1|}{\delta(\delta+3)}
\]
(or the gradient version with numerator \((2+\delta)|h_1|\)). A uniform enclosure of this quotient is the relevant output; bounding h_1 alone is insufficient near resonance.

This supplies a sharper, falsifiable pressure-tail gate for the unforced DSS programme. It neither constructs the candidate profile nor proves or disproves the claimed blow-up theorem.

## 6. Exact-rational regression

`test_dss_near_resonant_pressure_remainder.py` checks the Laplacian multiplier, pressure coefficient, gradient coefficient, and small-gap scaling using rational arithmetic. No floating-point approximation is used.
