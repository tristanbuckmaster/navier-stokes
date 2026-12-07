# NS-07-S25 — Joint finite-energy matching window and Bogovskii residual scaling

**Date:** 2026-12-07
**Evidence:** R1 conditional scaling theorem; R2 exact-rational asymptotic regression.
**Parents:** NS-07-S24 exact integrated DSS inner-tail energy envelope; NS-07-S4 profile-equation/Bogovskii time-decay closure.

## 1. Question

Can the exact finite-energy tail envelope and the moving-cutoff Bogovskii estimate be satisfied at the same fixed physical matching radius as (t\uparrow T)? If so, does the existing correction estimate make the physical PDE residual vanish?

The first answer is yes under uniform tail hypotheses and a strict energy margin. The second is not established by the current S4 bound: its similarity (L^2) residual vanishes, but the corresponding physical (L^2) upper bound is only logarithmic.

## 2. Uniform hypotheses

Let (\tau=T-t\downarrow0), (s=-\log\tau), (y=x/\sqrt\tau), and
\[
u(t,x)=\tau^{-1/2}W(s,y).
\]
Assume uniformly in (s):
\[
W(s,r\omega)=r^{-1}A_s(\omega)+E_s(r,\omega),\qquad
\|E_s(r,\cdot)\|_{L^2(S^2)}\le C_0r^{-1-\delta},
\]
for (r\ge R_0), with fixed (\delta>0), and
\[
0<a_-\le a_s:=\|A_s\|_{L^2(S^2)}\le a_+<\infty.
\]
Set
\[
r_{c,s}=(C_0/a_s)^{1/\delta},\qquad
b_s=\max(R_0,r_{c,s}),\qquad
b_+=\max\left(R_0,(C_0/a_-)^{1/\delta}\right).
\]
Assume the S4 spatial derivative, core-pressure and Bogovskii hypotheses hold with phase-uniform constants, giving
\[
\|\mathcal L B_R(s,\cdot)\|_{L^2_y}
\le C_B R^{-3/2}\left(1+\log\frac R{r_0}\right),
\qquad R\ge4r_0.
\tag{1}
\]
Finally assume the physical kinetic energy obeys
\[
\frac12\|u(t)\|_{L^2_x}^2\le E_0.
\]

## 3. Energy envelope at a fixed physical radius

For the exact S24 integral
\[
I_\delta(L;b,r_c)=\int_b^L\left(1-(r_c/r)^\delta\right)^2dr,
\]
the parabolic change of variables gives
\[
\|u(t)\|_2^2=\sqrt\tau\,\|W(s)\|_2^2.
\]
Consequently, for every (L\ge b_s),
\[
a_s^2\sqrt\tau\,
I_\delta(L;b_s,r_{c,s})\le2E_0.
\tag{2}
\]

Fix a physical cutoff radius (\ell>0), and set (L_\ell=\ell/\sqrt\tau). For fixed (b,r_c<\infty) and every (\delta>0),
\[
\boxed{\lim_{\tau\downarrow0}
\sqrt\tau\,I_\delta(\ell/\sqrt\tau;b,r_c)=\ell.}
\tag{3}
\]
To see this, expand the integrand:
\[
I_\delta(L;b,r_c)
=(L-b)-2r_c^\delta\int_b^Lr^{-\delta}dr
+r_c^{2\delta}\int_b^Lr^{-2\delta}dr.
\]
Each correction is (o(L)): the first integral grows like (L^{1-\delta}), (log L), or a constant according as (\delta<1), (\delta=1), or (\delta>1); the second is handled identically with (2\delta). Since (\sqrt\tau L_\ell=\ell), (3) follows. The convergence is uniform for (b,r_c) in bounded sets.

Thus a strict margin
\[
\boxed{a_+^2\ell<2E_0}
\tag{4}
\]
implies that (2) holds at (L=L_\ell) for all sufficiently small (\tau), uniformly in phase. Also (\sqrt\tau b_+<\ell) for sufficiently small (\tau). Therefore the physical annulus
\[
\boxed{\sqrt\tau b_+<|x|<\ell}
\tag{5}
\]
is nonempty and lies within the S24 energy envelope. This is a joint admissibility result, not a construction of a solution on the annulus.

## 4. Similarity residual and its physical scaling

Substitute (R=L_\ell=\ell/\sqrt\tau) into (1):
\[
\boxed{
\|\mathcal L B_{L_\ell}\|_{L^2_y}
\le C_B\ell^{-3/2}\tau^{3/4}
\left(1+\log\frac{\ell}{r_0\sqrt\tau}\right)
\longrightarrow0.
}
\tag{6}
\]
So the S4 Bogovskii correction residual does vanish in the similarity (L^2_y) norm.

However the Navier–Stokes residual transforms with parabolic degree (3/2):
\[
\mathcal R_{phys}(t,x)=\tau^{-3/2}
\mathcal R_{sim}(s,x/\sqrt\tau).
\]
In dimension three,
\[
\|\mathcal R_{phys}(t)\|_{L^2_x}
=\tau^{-3/4}\|\mathcal R_{sim}(s)\|_{L^2_y}.
\]
Therefore (6) gives only
\[
\boxed{
\|\mathcal R_{phys}\|_{L^2_x}
\le C_B\ell^{-3/2}
\left(1+\log\frac{\ell}{r_0\sqrt\tau}\right).
}
\tag{7}
\]
This is (O(\log(1/\tau))), not a vanishing bound. It does not prove that the actual residual diverges; it proves that the current estimate is insufficient to show physical (L^2) convergence.

For a fixed physical matching radius, a sufficient improvement for this correction channel is
\[
\boxed{
\|\mathcal L B_R\|_{L^2_y}=o(R^{-3/2}).
}
\tag{8}
\]
The present (O(R^{-3/2}\log R)) estimate misses this target by a logarithm (and does not provide a little-o gain).

## 5. Consequence for the blow-up program

This joint calculation separates two previously conflated questions:

1. **Energy feasibility:** a fixed physical annulus can fit inside the finite-energy budget when (a_+^2\ell<2E_0).
2. **PDE gluing:** the current Bogovskii estimate makes the rescaled correction small, but does not make its physical (L^2) residual small.

The next analytic target is to improve the S4 estimate to (8), or to prove convergence in a precisely specified weaker physical dual norm. Candidate routes include exploiting the zero spherical mean of derivatives of a homogeneous degree-(-2) leading stress, subtracting its leading homogeneous pressure contribution before estimating the Riesz tail, and deriving a leading-order cancellation from the profile equation. Each route requires a new estimate; none is assumed here.

Even (8) would control only the Bogovskii correction channel. The cutoff momentum residual, nonlinear interaction with the transition, pressure matching, and stable-manifold persistence must still be controlled separately.

## 6. Exact-rational regression

`test_ns07_s25_joint_energy_bogovskii_scaling.py` checks the explicit (\delta=1/2,1,2) energy integrals along (L=k^2), encloses logarithms using the rational atanh series, verifies the physical annulus is nonempty, and checks the similarity residual upper bound tends to zero. It separately records that the physical (L^2) envelope is logarithmic and does not establish convergence.

Run:
\[
\texttt{python3 -B -W error research/test\_ns07\_s25\_joint\_energy\_bogovskii\_scaling.py}
\]
The tests validate scaling and exact integral algebra, not the analytic S4 pressure/Bogovskii estimates or an actual Navier–Stokes profile.
