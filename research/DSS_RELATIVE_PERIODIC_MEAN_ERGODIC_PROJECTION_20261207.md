# Mean-ergodic projection for arbitrary orthogonal DSS twists

Date: 2026-12-07
Status: exact finite-dimensional averaging theorem; no candidate twist is assumed.

## 1. Period-block recurrence

Under the relative-periodic recurrence and source covariance
\[
c(s+P)=Qc(s),\qquad Q\in O(3),
\]
let \(\bar c_P=P^{-1}\int_0^P c(s)\,ds\). For every positive integer \(N\),
\[
\boxed{\bar c_{NP}=\frac1N\sum_{k=0}^{N-1}Q^k\bar c_P.}
\]
The finite-order formula is a special case. No assumption that \(Q^m=I\) is needed to understand the long-cycle average.

## 2. Mean-ergodic limit

For any orthogonal matrix \(Q\), define \(\Pi_Q=\operatorname{proj}_{\operatorname{Fix}(Q)}\). Then
\[
\boxed{\lim_{N\to\infty}\frac1N\sum_{k=0}^{N-1}Q^k=\Pi_Q.}
\]
A direct finite-dimensional proof avoids invoking an abstract ergodic theorem. Since \(Q\) is orthogonal,
\[
\mathbb R^3=\operatorname{Fix}(Q)\oplus\operatorname{Range}(I-Q)
\]
orthogonally. On the fixed subspace the Cesàro average is the identity. On a vector of the form \((I-Q)y\), telescoping gives
\[
\frac1N\sum_{k=0}^{N-1}Q^k(I-Q)y=\frac{I-Q^N}{N}y,
\]
whose norm is at most \(2\lVert y\rVert/N\). Hence it tends to zero on the orthogonal complement of the fixed subspace.

Consequently
\[
\boxed{\lim_{N\to\infty}\bar c_{NP}=\Pi_Q\bar c_P.}
\]
For a proper nonidentity rotation in three dimensions, \(\operatorname{Fix}(Q)\) is its axis. If \(Q\) has no eigenvalue +1, the long-cycle degree-one source average vanishes. This includes irrational-angle twists; finite order is not required.

## 3. Explicit infinite-order rational rotation

Take
\[
Q=\begin{pmatrix}3/5&-4/5&0\\4/5&3/5&0\\0&0&1\end{pmatrix}.
\]
It is orthogonal and has infinite order: its trace is \(11/5\), a rational number that is not an integer, whereas the trace of a finite-order matrix is an algebraic integer (and a rational algebraic integer must be an integer). Its fixed subspace is exactly the z-axis. Therefore the long-cycle average removes every transverse component while retaining the axial component.

The exact-rational regression applies the Cesàro sums to a vector with nonzero x/y/z components and verifies convergence of the transverse components within a rigorous rational bound. It also checks the no-fixed-vector case \(Q=-I\), for which the Cesàro average tends to zero.

## 4. Consequence for the momentum-defect gate

The full-ball degree-one momentum defect is linear in \(c(s)\), so its N-period average has the same projection limit. The twist therefore determines which vector components can survive long-cycle averaging: proper rotation, only the axis component; no +1 eigenvector, no degree-one component; identity, all components remain possible.

This is only an averaged angular-mode statement. It does not control instantaneous defects, higher harmonics, viscous terms, or lower-order tails. Those must remain separate in the proof ledger.

## 5. Candidate audit

1. Verify the actual relative-periodic recurrence and its orthogonal matrix Q.
2. Compute \(\operatorname{Fix}(Q)\) exactly or with a certified invariant-subspace enclosure.
3. Compute the one-period source coefficient with outward-rounded intervals.
4. Apply the mean-ergodic projector before drawing conclusions about long-cycle momentum defects.

This is a symmetry/averaging reduction, not a DSS profile construction or a blow-up proof.
