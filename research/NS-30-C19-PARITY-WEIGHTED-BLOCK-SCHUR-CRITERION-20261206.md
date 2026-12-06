# NS-30 — C19 parity-weighted nonresonant block inverse and resonant Schur reduction

**Task:** NS-30

**Base:** `c15cb89cc20d7618ccb4b98a3847ac020bae3b77`

**Dependency:** PR #1110, merged C19 half-period Floquet parity and diagonal gap

**Evidence:** R1 — exact abstract operator criterion with stated boundedness hypotheses

**Scope:** This is a conditional preconditioning/solvability lemma. It is not a profile-existence theorem, a numerical certificate, or a Navier–Stokes blow-up proof.

## 1. Fourier decomposition inherited from the C19 profile symmetry

Use the co-moving half-periodic representation and notation from
`DSS_C19_MODE_RESOLVED_FLOQUET_GAP_20261206.md`. Let

\[
D=\partial_s+\Omega A,\qquad \Omega=\frac{2\pi}{19S},
\]

with fixed-frame integer index \(m=2q+j\), where \(j\) is the C19 angular index. The diagonal multiplier is \(i(2\pi/S)m\). Let

- \(\mathcal H_o\): odd \(j\), hence odd \(m\);
- \(\mathcal H_e^0\): even \(j\) and \(m\ne0\);
- \(\mathcal H_r\): resonant modes \(m=0\), equivalently \(j\) even and \(q=-j/2\).

These are mutually orthogonal Fourier subspaces. Write \(Q=P_o+P_e\) and \(P=P_r=I-Q\). The exact diagonal estimates are

\[
\|D_o^{-1}\|\le \alpha_o=\frac{S}{2\pi},
\qquad
\|D_e^{-1}\|\le \alpha_e=\frac{S}{4\pi}.
\]

The constants are sharp on the corresponding mode lattices.

## 2. Bounded perturbation hypothesis and block majorant

Let \(\mathcal H=\mathcal H_o\oplus\mathcal H_e^0\oplus\mathcal H_r\) be a Hilbert space on which the Fourier projections are orthogonal, the diagonal inverse bounds in Section 1 hold in this same norm, and \(D_Q=QDQ\) is invertible on \(Q\mathcal H\). Suppose the non-diagonal remainder \(B\) is a bounded operator on this chosen space. Decompose its nonresonant block as

\[
QBQ=
\begin{pmatrix}
B_{oo}&B_{oe}\\
B_{eo}&B_{ee}
\end{pmatrix}.
\]

Define the nonnegative \(2\times2\) norm-majorant

\[
M=
\begin{pmatrix}
a&b\\c&d
\end{pmatrix}
=
\begin{pmatrix}
\alpha_o\|B_{oo}\|&\alpha_o\|B_{oe}\|\\
\alpha_e\|B_{eo}\|&\alpha_e\|B_{ee}\|
\end{pmatrix}.
\tag{2.1}
\]

Here the row factors are the inverse bounds for the target parity sector: the first row is acted on by \(D_o^{-1}\), the second by \(D_e^{-1}\).

## 3. Exact two-sector Neumann criterion

Assume

\[
a<1,\qquad d<1,\qquad bc<(1-a)(1-d).
\tag{3.1}
\]

For a nonnegative \(2\times2\) matrix, these inequalities are equivalent to \(\rho(M)<1\). They also give an explicit positive weight ratio \(r=w_e/w_o\) satisfying

\[
\frac{c}{1-d}<r<\frac{1-a}{b},
\tag{3.2}
\]

when \(b,c>0\). If \(b=0<c\), choose \(r>c/(1-d)\); if \(c=0<b\), choose \(0<r<(1-a)/b\); if \(b=c=0\), any \(r>0\) works.

Set \(w_o=1,w_e=r\), and define the weighted max norm

\[
\|(x_o,x_e)\|_w
=\max\left(\|x_o\|,\frac{\|x_e\|}{r}\right).
\]

For \(T=D_Q^{-1}QBQ\), the block norm estimates give

\[
\|T\|_w\le q
=\max\left(a+br,\ d+\frac{c}{r}\right)<1.
\tag{3.3}
\]

Consequently \(I+T\) is invertible by its Neumann series. On \(\operatorname{Dom}(D_Q)\),

\[
A_{QQ}:=D_Q+QBQ=D_Q(I+T)
\]

is invertible with

\[
\boxed{
\|A_{QQ}^{-1}\|_{w\to w}
\le \frac{\alpha_o}{1-q}
=\frac{S}{2\pi(1-q)}.
}
\tag{3.4}
\]

The inverse is \(A_{QQ}^{-1}=(I+T)^{-1}D_Q^{-1}\). Its range lies in \(\operatorname{Dom}(D_Q)\): if \(x+ D_Q^{-1}QBQx=D_Q^{-1}y\), then
\(x=D_Q^{-1}y-D_Q^{-1}QBQx\), and both terms on the right belong to \(\operatorname{Dom}(D_Q)\). This verifies the operator-domain step in the factorization.

The use of \(\alpha_e=S/(4\pi)\) in the second row of (2.1) is essential: it improves the allowable even-sector diagonal and cross-coupling budgets. If \(B\) preserves parity (\(b=c=0\)), the two sectors decouple and the sharper separate bounds are

\[
\|(D_o+B_{oo})^{-1}\|
\le\frac{\alpha_o}{1-a},
\qquad
\|(D_e+B_{ee})^{-1}\|
\le\frac{\alpha_e}{1-d}.
\tag{3.5}
\]

Condition (3.1) is sufficient for the nonresonant inverse under the bounded-perturbation hypothesis. Failure of (3.1) does not imply that the actual operator is singular; it only means this norm-majorant/Neumann test is inconclusive.

## 4. Resonant Schur complement

Since \(DP=PD=0\), the full operator \(A=D+B\), with domain compatible with the decomposition, has block form

\[
A=
\begin{pmatrix}
PBP&PBQ\\
QBP&D_Q+QBQ
\end{pmatrix}.
\]

Once \(A_{QQ}\) is invertible, define the resonant Schur complement

\[
\boxed{
\mathcal S_r
=PBP-PBQ\,A_{QQ}^{-1}\,QBP
}
\tag{4.1}
\]

on \(P\mathcal H=\mathcal H_r\). The block factorization identity implies that \(A\) is invertible if and only if \(\mathcal S_r\) is invertible (with the usual domain/range conditions for the chosen closed operators).

A useful sufficient perturbation test is: if \(PBP\) is invertible on the resonant space and

\[
\|(PBP)^{-1}\|\,
\|PBQ\|\,
\|A_{QQ}^{-1}\|\,
\|QBP\|<1,
\tag{4.2}
\]

then \(\mathcal S_r\) is invertible by a second Neumann argument. If \(PBP\) has symmetry-generated null modes, they must instead be isolated and treated by a quotient or finite-dimensional kernel/cokernel reduction.

## 5. Why the resonant block is a separate proof obligation

For the exact C19/half-period lattice,

\[
\mathcal H_r
=\overline{\operatorname{span}}
\left\{e^{-2\pi ijs/S}\Phi_{19j}:j\in2\mathbb Z\right\}.
\]

Thus the stationary fixed-frame sector has angular weights \(n=19j\in38\mathbb Z\). It is infinite-dimensional: radial degrees of freedom and arbitrarily large even angular weights remain. The diagonal gap does not invert this sector.

The Schur reduction therefore isolates, rather than solves, the hard part of the profile linearization. A certificate must still control the spatial/elliptic operator on the resonant sector, its tail as \(|j|\to\infty\), pressure constraints, and any neutral modes. A finite truncation of \(\mathcal S_r\) is not enough without a rigorous exterior-mode bound.

## 6. Application conditions for the Navier–Stokes profile

The theorem above applies directly only when the remainder \(B\) is bounded on the stated Hilbert space. The full DSS profile linearization contains spatial differential and pressure-projection terms and is not automatically a bounded \(L^2\) perturbation of \(D\).

A legitimate application must therefore do one of the following:

1. Specify a domain/graph space on which the preconditioned remainder is bounded and prove the block estimates in that norm; or
2. Work with finite Galerkin/certificate matrices, prove interval bounds for the four blocks in (2.1), and separately prove a uniform tail estimate that passes the inverse bound to the infinite-dimensional operator.

It must also verify that the exact profile has the C19 and relative half-period symmetries used in the Fourier decomposition. The paper's symmetry statement and the exact-profile inheritance remain dependencies, not consequences of this lemma.

## 7. Exact regression and limitations

Run:

```sh
python3 -B research/check_ns30_c19_block_schur.py
```

The checker uses exact rational arithmetic for the \(2\times2\) contraction condition, explicit weight selection, edge cases, and a finite-dimensional Schur determinant identity. It does not verify the operator boundedness hypothesis, the actual profile block norms, infinite-dimensional tail control, or any Navier–Stokes blow-up claim.

**Next proof obligation:** obtain certificate-backed bounds for \(B_{oo},B_{oe},B_{eo},B_{ee}\) on a domain-compatible space, then separately analyze the infinite-dimensional resonant Schur complement.
