# Enstrophy-weighted time averages of the strain threshold

**Date:** 2026-12-05
**Status:** exact conditional family of profile constraints derived from the time-local vorticity-enstrophy identity and alignment defect.
**Scope:** smooth, spatially decaying, similarity-time-periodic unforced 3D profiles with sufficient regularity for the displayed integrations by parts. This is not a profile construction or a blow-up theorem.

## 1. Time-local identity and alignment defect

Let
\[
B(s)=\|\Omega(s)\|_2^2,\qquad
A(s)=\|\nabla\Omega(s)\|_2^2,\qquad
\lambda(s,y)=\lambda_{\max}(S(s,y)),
\]
where \(S=\tfrac12(\nabla W+\nabla W^{\mathsf T})\) and \(\Omega=\nabla\times W\). The vorticity equation paired with \(\Omega\) gives, at each similarity time,
\[
\frac12 B'(s)+\nu A(s)
-\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy
+\frac14 B(s)=0.
\]
Equivalently,
\[
\int\Omega\cdot S\Omega\,dy
=\nu A(s)+\frac14B(s)+\frac12B'(s). \tag{1}
\]
Define the nonnegative scalar alignment defect
\[
D(s)=\int_{\mathbb R^3}
\big(\lambda|\Omega|^2-\Omega\cdot S\Omega\big)\,dy\geq0.
\]
No eigenvector selection is needed, so this remains well-defined at eigenvalue crossings. The Rayleigh bound and \((z)_+\geq z\) imply for every real \(c\),
\[
G_c(s):=\int(\lambda-c)_+|\Omega|^2\,dy
\geq\nu A(s)+(\tfrac14-c)B(s)+\frac12B'(s)+D(s). \tag{2}
\]

## 2. Weight by any function of enstrophy

Assume \(B(s)>0\) throughout the similarity period and let \(w\) be any nonnegative continuously differentiable function on the range of \(B\). Multiply (2) by \(w(B(s))\) and average over one period. Since \(B\) is periodic, the chain rule gives
\[
\overline{w(B)B'}
=\overline{\frac{d}{ds}\Phi(B)}=0,
\qquad \Phi'(b)=w(b).
\]
Therefore
\[
\boxed{
\overline{w(B)G_c}
\geq
\nu\overline{w(B)A}
+(\tfrac14-c)\overline{w(B)B}
+\overline{w(B)D}.
} \tag{3}
\]
This holds for every admissible nonnegative weight \(w\) and every real threshold \(c\). The ordinary period-averaged inequality is the special case \(w\equiv1\).

A useful scale-normalized family is \(w(b)=b^{-q}\), for any real \(q\), provided \(B\) stays bounded away from zero:
\[
\boxed{
\overline{B^{-q}G_c}
\geq
\nu\overline{B^{-q}A}
+(\tfrac14-c)\overline{B^{1-q}}
+\overline{B^{-q}D}.
} \tag{4}
\]
For \(q=1\), the drift cancellation is the periodicity of \(\log B\).

## 3. Weighted superlevel fraction under a strain cap

Suppose additionally that \(\lambda\leq M\) almost everywhere and \(c<M\). Pointwise,
\[
G_c(s)\leq(M-c)\int_{\{\lambda>c\}}|\Omega|^2\,dy.
\]
Combining this with (3) gives
\[
\boxed{
\frac{
\overline{w(B)\int_{\{\lambda>c\}}|\Omega|^2\,dy}
}{
\overline{w(B)B}
}
\geq
\frac{
\nu\overline{w(B)A}
+(\tfrac14-c)\overline{w(B)B}
+\overline{w(B)D}
}{
(M-c)\overline{w(B)B}
},
} \tag{5}
\]
whenever the denominator is positive. This is a superlevel lower bound in an enstrophy measure reweighted across similarity time. It incorporates both temporal organization and vorticity/principal-strain misalignment.

The particularly simple choice \(w(B)=B^{-1}\) yields
\[
\frac{
\overline{B^{-1}\int_{\{\lambda>c\}}|\Omega|^2}
}{1}
\geq
\frac{
\nu\overline{A/B}+\tfrac14-c+\overline{D/B}
}{M-c},
\]
where the period average is normalized to one. This uses the time-average of the instantaneous dissipation/enstrophy and alignment-defect/enstrophy ratios, not ratios of time averages.

## 4. Why this is a distinct research direction

The estimate retains temporal correlation between instantaneous enstrophy \(B(s)\), dissipation \(A(s)\), alignment defect \(D(s)\), and the strain superlevel set. It may distinguish profiles with identical period-averaged \(A\), \(B\), and \(D\) but different temporal organization.

It is an identity-based necessary condition, not automatically a stronger numerical obstruction. Its value must be tested on candidate profiles using certified time-resolved enstrophy, dissipation, alignment defect and spatial-tail data. In particular, replacing \(\overline{A/B}\) by \(\overline A/\overline B\), or \(\overline{D/B}\) by \(\overline D/\overline B\), is unjustified without an additional hypothesis.

## 5. Limitations and verification obligations

- Positivity of \(B(s)\) on the whole period is required for inverse-power weights. If \(B\) approaches zero, use bounded weights or prove a positive lower bound.
- The global cap \(M\) must be rigorously certified; a sampled maximum is insufficient.
- The profile must be smooth and decaying enough for the time-local enstrophy identity and all spatial integrations by parts.
- The weighted fraction in (5) is not the ordinary space-time fraction.
- The alignment defect is nonnegative but need not have a universal strictly positive lower bound.
- No existence, stability, dynamical accessibility, finite-time blow-up, or global regularity conclusion follows.

**Next test:** compute both sides of (3) from a time-resolved candidate profile and compare the weighted constraints for \(w=1\), \(w=B^{-1}\), and other bounded weights. Report quadrature and spatial-tail error enclosures separately.
