# Removing the logarithmic loss in the DSS pressure-gradient estimate

**Date:** 2026-12-05  
**Status:** conditional analytic lemma; independently derived in scratch; not a blow-up proof.  
**Parent:** unforced backward discretely self-similar profile programme.  
**Purpose:** sharpen the existing canonical-pressure estimate from \(O(r^{-3}\log r)\) to \(O(r^{-3})\), matching the smooth-profile pressure-gradient decay required by the formal profile predicate.

## 1. Hypotheses

For each similarity phase \(s\), let \(W(s,\cdot)\) be smooth and divergence-free on \(\mathbb R^3\), with constants uniform in \(s\), and assume

\[
|W(s,y)|\le C_0(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},\quad
|\nabla^2W(s,y)|\le C_2(1+|y|)^{-3}.
\]

Put \(F_{ij}=W_iW_j\). Product differentiation gives

\[
|F(y)|\le C(1+|y|)^{-2},\quad
|\nabla F(y)|\le C(1+|y|)^{-3},\quad
|\nabla^2F(y)|\le C(1+|y|)^{-4}.
\]

Use the canonical decaying pressure
\[
q=R_iR_jF_{ij},
\]
up to an additive function of time. The sign convention for the Riesz transforms is irrelevant to the decay estimate. Differentiation commutes with the Riesz transforms:
\[
\partial_kq=R_iR_jg_{ijk},\qquad g_{ijk}:=\partial_kF_{ij}.
\]

## 2. Kernel facts

The distribution kernel of \(R_iR_j\) has the form
\[
c_{ij}\delta_0+ \operatorname{p.v.}K_{ij}(z),
\]
where
\[
|K_{ij}(z)|\le C|z|^{-3},\qquad
|\nabla K_{ij}(z)|\le C|z|^{-4}.
\]
The principal-value kernel is homogeneous of degree \(-3\) and has zero spherical mean; for the usual normalization its angular factor is proportional to \(3\theta_i\theta_j-\delta_{ij}\), whose integral over \(\mathbb S^2\) is zero. The local delta contribution is retained explicitly below.

The key extra structure is not merely the pointwise estimate \(|g(y)|\lesssim(1+|y|)^{-3}\). It is that \(g\) is an exact derivative of a tensor with the better decay \(|F(y)|\lesssim(1+|y|)^{-2}\). For every \(R>0\),
\[
\left|\int_{B_R}g_{ijk}(y)\,dy\right|
=\left|\int_{\partial B_R}F_{ij}(y)n_k\,dS\right|
\le C R^2(1+R)^{-2}\le C.
\tag{1}
\]
This bounded first moment removes the logarithm in the inner region.

## 3. Pointwise estimate

Fix \(x\) with \(r=|x|\ge4\). Split the principal-value integral into
\[
\begin{aligned}
N_x&=\{|x-y|<r/2\},\\
I_x&=\{|y|<r/2\},\\
A_x&=\{r/2\le |y|\le2r,\ |x-y|\ge r/2\},\\
O_x&=\{|y|>2r\}.
\end{aligned}
\]
These regions partition space up to null boundaries; \(N_x\) and \(I_x\) are disjoint by the triangle inequality.

### 3.1 Inner region: use the derivative moment

On \(I_x\), the kernel is smooth and \(|x-\theta y|\ge r/2\) for \(0\le\theta\le1\). Write
\[
\begin{aligned}
\int_{I_x}K_{ij}(x-y)g_{ijk}(y)\,dy
={}&K_{ij}(x)\int_{I_x}g_{ijk}(y)\,dy\\
&+\int_{I_x}[K_{ij}(x-y)-K_{ij}(x)]g_{ijk}(y)\,dy.
\end{aligned}
\]
The first term is \(O(r^{-3})\) by (1) and \(|K_{ij}(x)|\lesssim r^{-3}\).

For the second term, the mean-value theorem gives
\[
|K_{ij}(x-y)-K_{ij}(x)|\le Cr^{-4}|y|.
\]
Consequently,
\[
\begin{aligned}
\left|\int_{I_x}(\cdots)\,dy\right|
&\le Cr^{-4}\int_0^{r/2}
  \rho(1+\rho)^{-3}\rho^2\,d\rho\\
&=Cr^{-4}\int_0^{r/2}\frac{\rho^3}{(1+\rho)^3}\,d\rho\\
&\le Cr^{-4}(r/2)=O(r^{-3}),
\end{aligned}
\]
because \(\rho^3/(1+\rho)^3\le1\). Thus the entire inner contribution is \(O(r^{-3})\), with no logarithm.
### 3.2 Near-\(x\) region: use zero spherical mean

Set \(z=x-y\). On \(|z|<r/2\), one has \(|x-z|\ge r/2\), so
\[
|g_{ijk}(x-z)|\le Cr^{-3},\qquad
|\nabla g_{ijk}(x-z)|\le Cr^{-4}.
\]
The zero spherical mean permits subtraction of the constant \(g_{ijk}(x)\):
\[
\operatorname{p.v.}\int_{|z|<r/2}K_{ij}(z)g_{ijk}(x-z)\,dz
=
\int_{|z|<r/2}K_{ij}(z)
[g_{ijk}(x-z)-g_{ijk}(x)]\,dz.
\]
The difference is at most \(Cr^{-4}|z|\). Therefore
\[
Cr^{-4}\int_0^{r/2}\rho^{-3}\rho\,\rho^2\,d\rho
=Cr^{-4}(r/2)=O(r^{-3}).
\]

### 3.3 Middle annulus away from \(x\)

On \(A_x\),
\[
|K_{ij}(x-y)|\le Cr^{-3},\qquad
|g_{ijk}(y)|\le Cr^{-3},\qquad
|A_x|\le Cr^3.
\]
Its contribution is \(O(r^{-3})\).

### 3.4 Outer region

For \(|y|>2r\), \(|x-y|\ge |y|/2\), hence
\[
\int_{O_x}|K_{ij}(x-y)||g_{ijk}(y)|\,dy
\le C\int_{2r}^{\infty}\rho^{-3}\rho^{-3}\rho^2\,d\rho
=O(r^{-3}).
\]

### 3.5 Local distribution term

The local delta contribution is \(c_{ij}g_{ijk}(x)\), which is \(O(r^{-3})\).

Combining all four regions and the local term gives
\[
\boxed{|\nabla q(s,x)|\le C(1+|x|)^{-3}.}
\tag{2}
\]
For \(r<4\), smoothness and the uniform profile bounds give a uniform compact-region bound. All constants are uniform in \(s\).

## 4. Why the previous proof lost a logarithm

An absolute-value estimate on the inner region gives
\[
r^{-3}\int_{|y|<r/2}|g(y)|\,dy
\lesssim r^{-3}\int_1^{r/2}\rho^{-1}\,d\rho
=O(r^{-3}\log r).
\]
That estimate discards the signed derivative structure. Replacing the inner integral by its constant-kernel moment plus a kernel difference uses
\[
\int_{B_R}\partial_kF_{ij}
=\int_{\partial B_R}F_{ij}n_k,
\]
which is uniformly bounded. The remainder has one extra factor \(|y|/r\), making its radial integral \(O(r)\) before multiplication by \(r^{-4}\). This is the entire logarithm-removal mechanism.
## 5. Consequence for the formal smooth-profile predicate

The repository's statement-level audit records the pressure-gradient hypothesis
\[
|\nabla q(s,y)|\le C(1+|y|)^{-3}
\]
in the smooth profile predicate. Under the three uniform velocity derivative bounds in Section 1 and the canonical Riesz pressure normalization, (2) supplies this exact decay rate.

This sharpens the earlier absolute-value estimate, whose second-derivative argument gave \(O(r^{-3}\log r)\). It also means the logarithmic loss is not forced by the \(1/r\) velocity tail: it was an artifact of taking absolute values before using the derivative moment.

## 6. Scope and remaining obligations

This is a conditional pressure estimate, not a profile construction and not a blow-up proof. Before applying it to the Alpöge–Buckmaster argument, independently check:

1. The profile pressure is the canonical Riesz-transform pressure, with no nonconstant harmonic component.
2. The bounds on \(W,\nabla W,\nabla^2W\) are uniform over a full similarity period.
3. The pressure equation has the stated Riesz representation and the derivative commutes with the chosen normalization.
4. The kernel decomposition includes the local delta term and uses the zero spherical mean of the principal-value kernel.
5. The weak-profile-to-smooth-profile upgrade really supplies the second-derivative decay; this note assumes it and does not prove it.

No divergence-free cancellation beyond the pressure representation is used in the inner moment identity itself. The decisive identity is the divergence theorem for the exact derivative \(\partial_kF_{ij}\).

## 7. Reproducibility

Run python3 with the file named check_pressure_gradient_no_log_moment_cancellation.py. The exact-rational checker verifies the decay exponents and the radial powers in each region. It checks the algebraic scaling only; the kernel decomposition and PDE hypotheses remain analytical proof obligations.

**Conclusion:** the canonical pressure-gradient bound can be sharpened from \(O(r^{-3}\log r)\) to \(O(r^{-3})\) by retaining the bounded derivative moment. This closes one specific decay-estimate gap conditional on the smooth DSS profile hypotheses.
