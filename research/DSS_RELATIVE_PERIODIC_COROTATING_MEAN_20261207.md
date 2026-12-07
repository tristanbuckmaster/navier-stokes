# Relative-periodic DSS profiles: co-rotating mean and the angular-generator source

Date: 2026-12-07  
Status: exact conditional identity; no candidate profile or blow-up theorem is constructed.

## 1. Why ordinary period averaging is insufficient

An ordinary periodic similarity profile satisfies \(W(s+P,y)=W(s,y)\). A relative-periodic profile instead satisfies
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in SO(3).
\]
A fixed-axis spherical-harmonic coefficient of \(W\) need not be periodic in this case. Averaging that coefficient over one period and dropping its endpoint term is therefore invalid.

Assume a one-parameter subgroup \(R(s)=e^{sA}\in SO(3)\), with \(A^T=-A\), \(R(P)=Q\), and \(Q R(s)=R(s)Q\). Define the co-rotating profile
\[
V(s,x)=R(s)^T W(s,R(s)x),\qquad \pi(s,x)=p(s,R(s)x).
\]
The relative-periodicity law implies \(V(s+P,x)=V(s,x)\).

## 2. Exact transformed equation

At fixed \(y=R(s)x\),
\[
\partial_s W(s,y)=R(s)\left[\partial_sV+AV-(Ax\cdot\nabla)V\right](s,x).
\]
Rotations commute with the Laplacian, preserve divergence, and intertwine the transport and similarity-drift terms. Thus \(V\) solves
\[
\partial_sV-\nu\Delta V+(V\cdot\nabla)V
+\frac12(V+x\cdot\nabla V)+\nabla\pi
+\underbrace{AV-(Ax\cdot\nabla)V}_{\mathcal G_A V}=0,
\qquad \nabla\cdot V=0. \tag{1}
\]
The angular generator \(\mathcal G_A\) must not be omitted.

For smooth compactly supported vector fields (or fields with sufficient decay to justify integration by parts),
\[
\langle V,\mathcal G_A V\rangle_{L^2}
=\int V\cdot AV-\frac12\int (Ax)\cdot\nabla |V|^2=0.
\]
Indeed \(A^T=-A\) gives \(V\cdot AV=0\), and \(\nabla\cdot(Ax)=\operatorname{tr}A=0\). Hence the frame generator is energy-neutral, although its projection onto a selected angular mode need not vanish.

## 3. Co-rotating \(l=1\) poloidal equation

Fix a unit vector \(a\) in the co-rotating coordinates and write
\[
V_{1p}=f(s,r)(a\cdot\omega)\omega+
g(s,r)\nabla_S(a\cdot\omega),\qquad
g=f+\frac r2 f_r.
\]
Let \(n_1(s,r)\) and \(\pi_1(s,r)\) be the \(Y_1=a\cdot\omega\) coefficients of the radial projections of \((V\cdot\nabla)V\) and \(\pi\), respectively. Define \(h_A(s,r)\) as the corresponding radial \(Y_1\) coefficient of \(\mathcal G_A V\). The exact radial equation is
\[
\partial_s f-\nu\left(f_{rr}+\frac4r f_r\right)
+n_1+\frac12(rf)_r+\partial_r\pi_1+h_A=0. \tag{2}
\]
No pressure or angular-generator term is discarded.

Since \(V\) is \(P\)-periodic, so are its co-rotating coefficients. Period averaging (2) gives
\[
(r\bar f)'=2\nu\left(\bar f''+\frac4r\bar f'\right)
-2\left(\bar n_1+\bar\pi_1'+\bar h_A\right). \tag{3}
\]
For the full-ball degree-one poloidal defect
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))'a,
\]
equation (3) yields
\[
\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3\left(\bar f''+\frac4R\bar f'\right)a
+\frac{4\pi}{3}R^3
\left(\bar n_1+\bar\pi_1'+\bar h_A\right)a. \tag{4}
\]

## 4. Tail gate and the new obstruction

If \(\bar f=O(r^{-1-\delta})\), \(\bar f'=O(r^{-2-\delta})\), and \(\bar f''=O(r^{-3-\delta})\) for some \(\delta>0\), then the viscous term in (4) vanishes after multiplication by \(R^3\). Consequently:

- if \(\bar n_1+\bar\pi_1'+\bar h_A=O(r^{-3-\epsilon})\), the defect tends to zero;
- if \(\bar n_1+\bar\pi_1'+\bar h_A=c r^{-3}+o(r^{-3})\), the defect tends to \((4\pi/3)c\,a\);
- slower decay can leave a growing defect.

The new term \(\bar h_A\) is a distinct source channel. It can mix angular modes and cannot be bounded by the ordinary-periodic \(l=1\) estimate without an explicit representation estimate for \(A\) and the profile. Energy-neutrality of \(\mathcal G_A\) does not imply modewise cancellation.

## 5. Exact scope and falsifiable next task

This is a coordinate transformation and a conditional mode identity. It does not show that a nontrivial relative-periodic profile exists, that the source coefficient vanishes, or that a blow-up solution exists.

The next task is to compute \(\bar h_A\) for the candidate angular/Floquet ansatz, including mode coupling, and combine it with the nonlinear and canonical-pressure \(r^{-3}\) coefficients. The tail gate closes only if their sum is proved to have the required decay or exact cancellation under the actual certificate hypotheses.
