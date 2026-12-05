# Shifted strain-excess pointwise bound

**Date:** 2026-12-05  
**Status:** exact algebraic maximization; conditional pointwise estimate, not a profile construction or blow-up theorem.

## 1. Setup

Let \(W\) be smooth and divergence-free in three dimensions, and write
\[
\nabla W=S+K,\quad S=S^{\mathsf T},\quad K=-K^{\mathsf T},\quad
\operatorname{tr}S=0,\quad \Omega=\nabla\times W.
\]
Set
\[
s=|S|_F^2,\quad k=|K|_F^2=\frac12|\Omega|^2,\quad
Q=|\nabla W|_F^2=s+k,\quad \lambda=\lambda_{\max}(S).
\]
The trace-free eigenvalue estimate gives
\[
\lambda_+^2\le \frac23s.
\]
For any threshold \(c>0\),
\[
(\lambda-c)_+^2|\Omega|^2
\le 2k\left(\sqrt{\frac{2s}{3}}-c\right)_+^2.
\]

## 2. Exact optimization at fixed full gradient size

Fix \(Q\). Since \(s\in[0,Q]\), put \(z=\sqrt{2s/3}\), so
\(s=3z^2/2\), \(k=Q-3z^2/2\), and
\(0\le z\le\sqrt{2Q/3}\). We must maximize
\[
H_{Q,c}(z)=2\left(Q-\frac32z^2\right)(z-c)_+^2.
\]
If \(Q\le 3c^2/2\), the interval has \(z\le c\), so the maximum is zero.
If \(Q>3c^2/2\), the positive interior critical point solves
\[
2Q-6z^2+3cz=0.
\]
The unique positive root above \(c\) is
\[
z_*(Q,c)=\frac{3c+\sqrt{9c^2+48Q}}{12}.
\]
It lies strictly between \(c\) and \(\sqrt{2Q/3}\). The derivative has positive
sign on \((c,z_*)\) and negative sign on \((z_*,\sqrt{2Q/3})\), hence it is
the global maximizer.

Define
\[
\Phi_c(Q)=
\begin{cases}
0,&0\le Q\le 3c^2/2,\\[2mm]
2\left(Q-\frac32z_*^2\right)(z_*-c)^2,&Q>3c^2/2.
\end{cases}
\]
Then the exact pointwise estimate is
\[
\boxed{(\lambda-c)_+^2|\Omega|^2\le \Phi_c(|\nabla W|_F^2).}
\]

For \(c=0\), the optimizer is \(z_*=\sqrt{Q/3}\) and
\(\Phi_0(Q)=Q^2/3\), recovering the unshifted estimate. For every \(c>0\)
and \(Q>3c^2/2\), the shifted bound is strictly smaller than \(Q^2/3\);
below the threshold it vanishes. Thus this refines the uniform estimate
\((\lambda-c)_+^2|\Omega|^2\le Q^2/3\) by retaining the positive threshold.

## 3. Crosswalk to the known enstrophy lower bound

The layer-cake argument from the averaged enstrophy identity gives, for
every auxiliary upper cutoff \(M\ge1/4\),
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge 2\nu A\delta-B\delta^2,
\qquad \delta=M-\tfrac14,
\]
where \(A=\overline{\|\nabla\Omega\|_2^2}\) and
\(B=\overline{\|\Omega\|_2^2}\). Optimizing over \(\delta\) yields
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge \frac{\nu^2A^2}{B}.
\]
Crucially, these are lower bounds for the moment at the fixed threshold
\(1/4\); \(M\) is an auxiliary integration endpoint, not the threshold
in the moment. The present pointwise envelope may be combined with this
known positive lower bound only at \(c=1/4\). For \(c\ne1/4\), \(\Phi_c\)
still gives a valid pointwise upper bound, but this layer-cake calculation
does not by itself supply a positive lower bound for that different
threshold.

## 4. Reproducibility

Run:
\`python3 research/check_shifted_strain_excess_pointwise.py\`

The script checks the optimizer against a dense one-dimensional grid, the
zero-threshold limiting identity, the threshold cutoff, and strict improvement
over \(Q^2/3\) at positive thresholds. These are regression checks of the
algebraic maximization, not validation of a Navier–Stokes profile.
