# Quantitative Cesàro bound for relative-periodic DSS momentum modes

Date: 2026-12-07  
Status: exact finite-dimensional theorem with rational regression; conditional on the relative-periodic recurrence, not a profile construction.

## 1. Setup

Suppose the degree-one source coefficient satisfies
\[
c(s+P)=Qc(s),\qquad Q\in O(3),
\]
and write
\[
b=\frac1P\int_0^P c(s)\,ds.
\]
The mean over \(N\) similarity periods is
\[
b_N=\frac1N\sum_{k=0}^{N-1}Q^k b=A_Nb,\qquad
A_N=\frac1N\sum_{k=0}^{N-1}Q^k.
\]
The mean-ergodic limit is \(A_N\to\Pi_Q\), the orthogonal projection onto \(\operatorname{Fix}(Q)\). This note quantifies the finite-\(N\) error, which matters when a candidate certificate only permits finitely many recurrence blocks.

## 2. Exact bound for a three-dimensional proper rotation

Let \(Q\) be a rotation through angle \(\theta\), with axis projector \(\Pi\). On the axis, \(A_N-\Pi=0\). On the orthogonal plane, identify \(Q\) with multiplication by \(e^{i\theta}\). The geometric sum gives
\[
\left\|A_N-\Pi\right\|_{\mathrm{op}}
=\frac1N\left|\frac{1-e^{iN\theta}}{1-e^{i\theta}}\right|
=\frac{|\sin(N\theta/2)|}{N|\sin(\theta/2)|}.
\]
Consequently,
\[
\boxed{\|b_N-\Pi b\|
\leq \min\!\left(1,\frac{1}{N|\sin(\theta/2)|}\right)
\|(I-\Pi)b\|.}
\]
The first bound follows because an average of orthogonal maps is a contraction on the plane. The second is the geometric-series estimate. The coefficient is sharp for a suitable transverse vector whenever the numerator attains one.

For a general orthogonal \(Q\), decompose its real invariant subspaces into rotation planes and \(\pm1\) eigenspaces. On a rotation plane of angle \(\theta_j\ne0\), the same bound holds with \(\theta_j\); on a \(-1\) eigenspace the factor is at most \(1/N\). Thus, if the non-fixed spectrum has angular separation
\[
\gamma=\min_j |\sin(\theta_j/2)|>0,
\]
then
\[
\|A_N-\Pi_Q\|_{\mathrm{op}}\leq \min(1,(N\gamma)^{-1}).
\]
If eigenangles approach zero in a family of twists, no uniform rate follows without a uniform lower bound on \(\gamma\).

## 3. Consequence for the momentum-defect ledger

If the degree-one full-ball momentum defect is linear in \(c(s)\), its \(N\)-period average obeys the same estimate. For a proper rotation, only the axial component survives asymptotically; the transverse averaged defect is at most
\[
C_{\mathrm{trace}}\frac{\|(I-\Pi)b\|}{N|\sin(\theta/2)|},
\]
where \(C_{\mathrm{trace}}\) is the already-derived normalization factor between the source coefficient and the defect.

This is a finite-cycle estimate, not a pointwise-in-\(s\) cancellation. It cannot be used to discard instantaneous defects, higher harmonics, or pressure/viscous remainders. A certificate with only \(N\) recurrence blocks must retain the displayed residual rather than set it to zero.

## 4. Rational regression example

For
\[
Q=\begin{pmatrix}3/5&-4/5&0\\4/5&3/5&0\\0&0&1\end{pmatrix},
\]
the axis is the \(z\)-axis and \(\sin^2(\theta/2)=(1-3/5)/2=1/5\). Hence
\[
\|A_N-\Pi\|_{\mathrm{op}}\leq \frac{\sqrt5}{N}.
\]
The regression avoids floating point: it forms the rational \(2\times2\) transverse block of \(A_N\) and checks
\[
N^2\|A_N-\Pi\|_F^2\leq 10.
\]
Since the transverse block is a planar rotation average, its two singular values are equal, so its Frobenius norm squared is twice its operator norm squared. The bound above implies the stated rational inequality.

## 5. Candidate audit

1. Verify the exact recurrence convention and the orthogonal matrix \(Q\).
2. Enclose the one-period coefficient \(b\) with outward-rounded arithmetic.
3. Compute or certify the fixed-axis projector and a lower bound for the nonzero spectral angle.
4. Apply the finite-\(N\) error bound; do not replace a finite average by its limit.
5. Keep the axial component, instantaneous defect, and all non-degree-one modes in separate ledgers.

The result improves the relative-periodic symmetry audit by quantifying how many recurrence blocks are needed to suppress the transverse degree-one average. It neither validates the candidate profile nor proves Navier–Stokes blow-up.
