# Quantitative DSS fixed-shell vorticity floor

Date: 2026-12-06 UTC  
Classification: conditional analytic corollary; not a profile-existence theorem, certificate verification, or unconditional blow-up result.  
Base: NS_DSS_VORTICITY_WEAK_H1_FIXED_SHELL_TRANSFER_20261206_GPT62.md

## 1. New mathematical increment

This note strengthens the existing weak-H1 fixed-shell vorticity transfer in two ways:

1. It imports the quantitative logarithmic concentration estimate of Barker--Prange for a nonzero identity-periodic DSS profile, turning the qualitative nonzero angular L3 trace into an explicit positive lower bound.
2. It uses the divergence structure of the nonlinear term to remove the logarithm from the projected far-field pressure estimate, then interpolates the velocity tail to a C1 remainder using only the first two spatial derivatives already supplied by the Alpöge--Buckmaster profile hypotheses.

The resulting leading log-cylinder vorticity has an explicit positive L2 shell lower bound. The C1 tail then gives an explicit sufficiently-large shell radius, rather than only the nonquantitative radius supplied by weak-H1 compactness.

All conclusions remain conditional on the exact smooth DSS profile and the profile-to-solution tracking theorem. The missing numerical certificate remains a separate existence gate.

## 2. Profile hypotheses and notation

Let S>0 and let W(s,y) be a smooth divergence-free backward DSS profile for the unforced three-dimensional equations, with an identity-isometry period

\[
W(s+S,y)=W(s,y).
\]

Assume the candidate's half-period rotational symmetry: for L=S/2 and an orthogonal map Q,

\[
W(s+L,y)=QW(s,Q^{-1}y).
\]

For r=|y|>=1, uniformly in s, assume

\[
|W|\le C_W r^{-1},\qquad
|\nabla W|\le C_1r^{-2},\qquad
|\nabla^2W|\le C_2r^{-3}.
\]

The first bound is the profile decay hypothesis; the first and second derivative bounds are the interior estimates stated in Remark 1.2 of Alpöge--Buckmaster.

Write

\[
D_s=\partial_s+\frac12+\frac12y\cdot\nabla,\qquad
g=(W\cdot\nabla)W=\operatorname{div}(W\otimes W).
\]

The profile equation is

\[
D_sW-\Delta W+g+\nabla q=0,\qquad \nabla\cdot W=0.
\]

Define

\[
H_m(\xi)=\int_{S^2}|F(\xi,\omega)|^m\,d\omega,
\quad
\Gamma_m=\int_0^S H_m(\xi)\,d\xi.
\]

The characteristic trace F is constructed below. Its scalar moments H_m are L-periodic by the half-period rotational covariance, while F itself is S-periodic by the identity period.
## 3. Sharp projected nonlinear tail: the logarithm cancels

Put \(\mathcal F=W\otimes W\), so \(g=\operatorname{div}\mathcal F\). The Leray projection has the form \(\mathbb P=I+\mathcal T\), where \(\mathcal T\) is an order-zero Calderón--Zygmund operator. Away from the origin its kernel K satisfies

\[
|K(z)|\le C|z|^{-3},\qquad
|\nabla K(z)|\le C|z|^{-4}.
\]

Fix |x|=r large. Split \(\mathcal F\) with smooth radial cutoffs into an interior part supported in |y|<=r/2, a middle part supported in r/4<=|y|<=4r, and an exterior part supported in |y|>=2r. Write \(g_a=\operatorname{div}\mathcal F_a\) for each piece.

For the interior and exterior pieces, x is separated from the support. Integration by parts moves the derivative in div F_a onto K. The interior bound is

\[
|\mathcal T g_{\rm in}(x)|
\le Cr^{-4}\int_{|y|\le r/2}|\mathcal F(y)|\,dy
\le Cr^{-4}\int_0^{r/2}\frac{\rho^2}{(1+\rho)^2}\,d\rho
\le Cr^{-3}.
\]

For the exterior piece the boundary term at infinity vanishes, and

\[
|\mathcal T g_{\rm out}(x)|
\le C\int_{|y|\ge2r}|y|^{-4}|\mathcal F(y)|\,dy
\le C\int_{2r}^{\infty}\rho^{-4}\,d\rho
\le Cr^{-3}.
\]

On the middle annulus, the derivative assumptions imply

\[
|g_{\rm mid}|\le Cr^{-3},\qquad
|\nabla g_{\rm mid}|\le Cr^{-4}.
\]

After scaling to a fixed annulus, its C^\alpha norm is O(r^{-3}) for any fixed 0<alpha<1. Boundedness of \(\mathcal T\) on C^\alpha, including its local distributional term, gives

\[
|\mathcal T g_{\rm mid}(x)|\le Cr^{-3}.
\]

The identity part g(x) is also O(r^{-3}). Therefore

\[
|\mathbb P g(x)|\le Cr^{-3}.
\tag{3.1}
\]

The improvement over the generic estimate for an arbitrary O(r^{-3}) source comes from retaining g=div(W tensor W) and transferring the derivative to the off-support kernel. It removes the borderline interior logarithm.

## 4. Fixing the pressure gauge and constructing the tail

Let

\[
q_0=R_iR_j(W_iW_j)
\]

be the canonical double-Riesz pressure. With the convention R_j having Fourier multiplier i xi_j/|xi|, it satisfies

\[
-\Delta q_0=\operatorname{div}g,\qquad
\mathbb P g=g+\nabla q_0.
\]

Equation (3.1) gives \(|\nabla q_0|\le Cr^{-3}\). Taking divergence of the profile equation shows that h=grad(q-q_0) is harmonic in y for each s.

Integrate the profile equation over any finite interval [s_0,s_1] and write \(\overline W=\int_{s_0}^{s_1}W(s,\cdot)\,ds\). The exact identity is

\[
\begin{aligned}
\int_{s_0}^{s_1}h(s,y)\,ds
=-\Big[&
W(s_1,y)-W(s_0,y)+\frac12\overline W
+\frac12y\cdot\nabla\overline W\\
&-\int_{s_0}^{s_1}\Delta W\,ds
+\int_{s_0}^{s_1}g\,ds
+\int_{s_0}^{s_1}\nabla q_0\,ds
\Big].
\end{aligned}
\]

The profile bounds make the bracket O(r^{-1}) as r tends to infinity. Each component of the time integral is an entire harmonic function tending to zero, hence vanishes by Liouville. Since the interval is arbitrary and h is continuous, h=0. Thus the actual pressure gradient is canonical; no unproved pointwise pressure gauge is being assumed.

The projected profile equation now gives

\[
D_sW=\Delta W-\mathbb P g=O(r^{-3}).
\tag{4.1}
\]

For fixed xi and omega, set r(s)=exp(xi+s/2) and

\[
Z(s;\xi,\omega)=r(s)W(s,r(s)\omega).
\]

The exact characteristic identity is

\[
\partial_s Z=r(s)D_sW(s,r(s)\omega)=O(r(s)^{-2}).
\]

Since

\[
\int_s^\infty r(\sigma)^{-2}\,d\sigma=r(s)^{-2},
\]

Z converges uniformly in phase and angle to F(xi,omega), with

\[
|Z-F|\le Cr^{-2},\qquad
W(s,r\omega)=r^{-1}F(\log r-s/2,\omega)+O(r^{-3}).
\tag{4.2}
\]

The identity period gives F(xi+S,omega)=F(xi,omega). The half-period relation gives

\[
F(\xi+L,\omega)=Q^{-1}F(\xi,Q\omega),
\]

so each H_m is L-periodic.
## 5. Quantitative nonzero L3 trace from Barker--Prange

Define the physical profile solution, shifted so its terminal time is zero, by

\[
\widehat u(t,x)=(-t)^{-1/2}
W\left(\log\frac{T}{-t},\frac{x}{\sqrt{-t}}\right),\qquad t<0.
\]

The identity period S makes this an ordinary lambda-DSS solution with lambda=exp(S/2). The pointwise bound on W gives a uniform weak-L3 bound for \(\widehat u\), and W is uniformly in L6 because its tail is O(r^{-1}). Moreover \(\widehat u\in C((-\infty,0);L^6)\). Thus Barker--Prange Corollary 1.1 applies with any admissible Type-I bound M larger than the weak-L3 norm and the theorem's universal threshold M_0.

Write

\[
E_{\rm BP}(M)=\exp(\exp(M^{1025})),\qquad
\Gamma_{\rm BP}=\int_0^L H_3(\xi)\,d\xi.
\]

Their corollary gives, after setting R=rho sqrt(-t),

\[
\int_{|y|<\rho}|W(s,y)|^3\,dy
\ge \frac{2\log\rho-802\log M}{E_{\rm BP}(M)}
\]

for all sufficiently large rho. On the other hand, (4.2) and the integrability of the cubic tail error imply, uniformly in s,

\[
\int_{|y|<\rho}|W(s,y)|^3\,dy
=\frac{\Gamma_{\rm BP}}{L}\log\rho+O(1).
\]

Comparing logarithmic coefficients yields

\[
\Gamma_{\rm BP}\ge \frac{S}{E_{\rm BP}(M)}.
\]

Since H_3 is L-periodic and S=2L,

\[
\Gamma_3=2\Gamma_{\rm BP}
\ge \frac{2S}{E_{\rm BP}(M)}.
\tag{5.1}
\]

The trace satisfies |F|<=C_W. Consequently

\[
\Gamma_2
=\int_0^S\!\!\int_{S^2}|F|^2
\ge C_W^{-1}\Gamma_3
\ge \frac{2S}{C_WE_{\rm BP}(M)}.
\tag{5.2}
\]

This is a quantitative floor, not merely the qualitative conclusion Gamma_3>0 from the ESS endpoint contradiction. The BP input is applicable here because the profile has an identity-isometry period S; a merely relative-periodic profile without an identity period would require a separate argument.

## 6. Log-cylinder Hodge/Fourier spectral gap

Write F=f omega+G with G tangent to S^2. The leading field r^{-1}F(log r-s/2,omega) is divergence-free, so

\[
(1+\partial_\xi)f+\operatorname{div}_{S^2}G=0.
\]

Define Omega_F by

\[
\nabla_y\times\left(r^{-1}F(\log r-s/2,\omega)\right)
=r^{-2}\Omega_F(\xi,\omega).
\]

The spherical Hodge decomposition has no harmonic one-forms on S^2. Expand its gradient and co-gradient sectors in spherical harmonics. Since F is S-periodic, the Fourier frequencies are k=2 pi n/S. For degree ell>=1 put lambda=ell(ell+1)>=2 and x=k^2.

In the coupled radial/gradient sector, the divergence constraint gives b=(1+ik)a/lambda. The squared curl-to-field ratio is

\[
\frac{(\lambda+x)^2+x}{\lambda+1+x}\ge\frac43,
\]

because

\[
3((\lambda+x)^2+x)-4(\lambda+1+x)
=(3\lambda+2)(\lambda-2)+(6\lambda-1)x+3x^2\ge0.
\]

In the co-gradient sector the ratio is lambda+x>=2. The ell=0 radial mode vanishes by the periodic divergence equation. Orthogonality therefore gives

\[
\Gamma_\omega:=
\int_0^S\!\!\int_{S^2}|\Omega_F|^2
\ge\frac43\Gamma_2
\ge\frac{8S}{3C_WE_{\rm BP}(M)}.
\tag{6.1}
\]

For every phase theta, the fixed rescaled annulus A={1<|z|<exp(S)} satisfies

\[
\|\nabla_z\times G_\theta\|_{L^2(A)}^2
=\int_0^S e^{-\eta}H_\omega(\theta+\eta)\,d\eta
\ge e^{-S}\Gamma_\omega.
\]

Set the explicit positive leading-field floor

\[
m_{\rm BP}:=
e^{-S/2}
\left(\frac{8S}{3C_WE_{\rm BP}(M)}\right)^{1/2}.
\tag{6.2}
\]

Then \(\|\nabla_z\times G_\theta\|_{L^2(A)}\ge m_{\rm BP}\) for every phase.
## 7. C1 tail interpolation and explicit shell radius

The no-log expansion (4.2) says that e=Z-F obeys |e|<=Cr^{-2}. The j=0,1,2 profile bounds also give uniform C2 bounds for Z in xi and in a finite atlas of angular coordinates. For example,

\[
\partial_\xi Z=rW+r^2\partial_rW,\qquad
\partial_\xi^2Z=rW+3r^2\partial_rW+r^3\partial_r^2W,
\]

and the first and second angular derivatives are bounded by r^2|grad W| and r^2|grad W|+r^3|D^2W|. Uniform convergence and the uniform second-derivative bound imply F is C^{1,1} locally, with a uniform bound. Hence e has a uniform second-derivative bound.

Apply the elementary interpolation estimate on a coordinate neighborhood of radius h:

\[
\|De\|_\infty
\le C\left(\frac{\|e\|_\infty}{h}
+h\|D^2e\|_\infty\right).
\]

Choose h=r^{-1}. The radius r changes by only a bounded factor on this neighborhood, so

\[
|De|\le Cr^{-1}.
\]

Since E=r^{-1}e, the radial and tangential derivative formulas give

\[
|E|+|\nabla_yE|\le C_Er^{-3}.
\tag{7.1}
\]

This uses only the first two spatial derivatives of W. It does not differentiate the pressure equation and does not assume a third derivative of W.

For R large define

\[
V_{s,R}(z)=R\,W(s,Rz),\quad
\theta=\log R-s/2,\quad
G_\theta(z)=|z|^{-1}F(\theta+\log|z|,z/|z|).
\]

On A={1<|z|<exp(S)}, (7.1) gives a constant C_tail and R_tail, depending only on the profile bounds and S, such that

\[
\|\nabla_z\times(V_{s,R}-G_\theta)\|_{L^2(A)}
\le C_{\rm tail}R^{-1}
\]

for all R>=R_tail and all s. Choose

\[
R_0=\max\left\{R_{\rm tail},
\frac{2C_{\rm tail}}{m_{\rm BP}}\right\}.
\tag{7.2}
\]

Then for every R>=R_0 and every s, the reverse triangle inequality and the scaling of curl give

\[
\boxed{
\|\nabla_y\times W(s)\|_{L^2(R<|y|<e^S R)}
\ge \frac{m_{\rm BP}}{2\sqrt R}.
}
\tag{7.3}
\]

Unlike the weak-H1 compactness argument alone, (7.2) is an explicit radius formula in terms of the tail constant and the quantitative BP floor. The constants are extremely small/large because E_BP is double exponential; explicit does not mean numerically practical.
## 8. Transfer to the finite-energy tracked solution

Let U(s,y) be the similarity-coordinate solution in the Alpöge--Buckmaster profile-to-solution theorem, and assume its stated whole-space tracking estimate

\[
\|\nabla_y(U(s)-W(s))\|_2\le C_{\rm tr}e^{-\kappa s},
\qquad \kappa>0.
\]

Since |curl v|<=sqrt(2)|grad v|,

\[
\|\nabla_y\times(U-W)\|_{L^2(A_{R_0})}
\le \sqrt2 C_{\rm tr}e^{-\kappa s}.
\]

For

\[
s\ge s_*:=
\max\left\{s_0,\,
\kappa^{-1}\log\left(
\frac{4\sqrt2 C_{\rm tr}\sqrt{R_0}}{m_{\rm BP}}
\right)\right\},
\]

the tracking error is at most m_BP/(4 sqrt(R_0)). Combining with (7.3) gives

\[
\|\nabla_y\times U(s)\|_{L^2(A_{R_0})}
\ge \frac{m_{\rm BP}}{4\sqrt{R_0}}.
\tag{8.1}
\]

Return to physical variables tau=T-t and x=x_0+sqrt(tau)y:

\[
u(t,x)=\tau^{-1/2}U\left(s,\frac{x-x_0}{\sqrt\tau}\right),
\qquad
\omega(u)(t,x)=\tau^{-1}\omega(U)(s,y).
\]

The physical shell has volume tau^{3/2}|A_{R_0}|. Thus (8.1) yields, for every sufficiently late time,

\[
\boxed{
\|\omega(u(t))\|_{L^2(x_0+\sqrt\tau A_{R_0})}
\ge \frac{m_{\rm BP}}{4\sqrt{R_0}}\tau^{-1/4},
}
\]

and

\[
\boxed{
\|\omega(u(t))\|_{L^\infty(x_0+\sqrt\tau A_{R_0})}
\ge
\frac{m_{\rm BP}}
{4R_0^2\sqrt{\frac{4\pi}{3}(e^{3S}-1)}}\tau^{-1}.
}
\]

These are quantitative local vorticity lower bounds on a fixed logarithmic shell shrinking at the parabolic scale. They do not provide a Type-I upper bound, identify a fixed spatial maximizing point, or independently prove existence of the profile.

## 9. The full critical vorticity line is concentrated on this shell

Let E_t=x_0+sqrt(tau) A_{R_0}. Its volume is tau^(3/2)|A_{R_0}|. For every 2<=q<=infinity, finite-measure Holder gives

\[
\|\omega(t)\|_{L^q(E_t)}
\ge |E_t|^{1/q-1/2}\|\omega(t)\|_{L^2(E_t)}
\ge c_q\tau^{-1+3/(2q)},
\]

where

\[
c_q=\frac{m_{\rm BP}}{4\sqrt{R_0}}\,
|A_{R_0}|^{1/q-1/2}>0.
\]

For every critical vorticity pair satisfying

\[
\frac2p+\frac3q=2,\qquad 2\le q\le\infty,
\]

we have p(1-3/(2q))=1. Therefore

\[
\int^{T}\|\omega(t)\|_{L^q(E_t)}^p\,dt
\ge c_q^p\int^{T}(T-t)^{-1}\,dt=\infty.
\]

This is a localized lower bound on a moving parabolic shell, not merely a global norm statement. It includes the BKM endpoint (p,q)=(1,infinity) and the enstrophy endpoint (p,q)=(4,2). The shell itself shrinks to x_0 at the parabolic rate.

## 10. Verification boundary

The argument depends on distinct inputs:

1. The exact smooth nonzero DSS profile, its identity period S, half-period rotational covariance, and uniform j=0,1,2 spatial derivative bounds.
2. The divergence-form Calderón--Zygmund estimate and time-averaged harmonic pressure-gauge argument in Sections 3--4.
3. Barker--Prange Corollary 1.1 (Communications in Mathematical Physics 385 (2021), 717--792) applied to the exact identity-periodic profile solution.
4. The log-cylinder Hodge/Fourier spectral decomposition and its 4/3 gap.
5. The C1 interpolation estimate on the log-cylinder.
6. The Alpöge--Buckmaster profile-to-solution whole-space homogeneous-H1 tracking theorem.

The BP estimate is imported as a published theorem, not re-proved here. Its constants are intentionally retained exactly as stated in Corollary 1.1: M^802 and exp(exp(M^1025)). The profile's weak-L3 bound must be expressed using the same Lorentz norm convention as that paper.

The accompanying regression checks verify only exact algebra, exponent conversion, shell scaling, and radius inequalities. They do not verify the PDE singular-integral estimates, Liouville pressure-gauge step, ESS/BP theorem hypotheses, Hodge/Fourier decomposition for the actual profile, profile existence, or the external interval certificate.

## References

- T. Barker and C. Prange, “Quantitative Regularity for the Navier--Stokes Equations Via Spatial Concentration,” Communications in Mathematical Physics 385 (2021), 717--792, especially Theorem A and Corollary 1.1. DOI: 10.1007/s00220-021-04122-x; arXiv:2003.06717.
- L. Alpöge and T. Buckmaster, “Finite-time blow-up for the Navier--Stokes equations,” 2026, Theorem 1.1 and Remark 1.2.
- L. Escauriaza, G. Seregin and V. Šverák, “L_{3,infinity}-solutions of the Navier--Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58 (2003), 211--250.

## Status

Conditional quantitative analytic improvement. The new quantitative floor is

\[
\Gamma_\omega\ge \frac{8S}{3C_WE_{\rm BP}(M)},
\]

and it yields the explicit leading-field and fixed-shell formulas (6.2)--(8.1), conditional on the listed hypotheses. No profile certificate was obtained or verified here, and no unconditional Navier--Stokes blow-up theorem is claimed.
