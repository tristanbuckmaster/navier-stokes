# Proof-bearing interval-matrix invertibility for the DSS certificate

**Status:** rigorous sufficient criterion; implementation under review in
[ns-cert-verifier PR #4](https://github.com/MatthewUtzig/ns-cert-verifier/pull/4).
This note does not certify the missing Alpöge–Buckmaster numerical data.

## Motivation

The independent certificate checker previously accepted a Boolean
`V_invertible` field supplied by the certificate. That field is an assertion,
not a proof. The verifier now reports this obligation as `UNVERIFIED` and
returns a nonzero full-verification status until proof-bearing evidence is
provided.

A useful replacement is a validated interval-matrix nonsingularity
certificate. It requires only an interval enclosure of the matrix and an
exact-rational approximate inverse (preconditioner).

## Theorem: Neumann residual criterion

Let \(\mathbf V\subset\mathbb R^{n\times n}\) be a nonempty interval matrix:
each entry is a closed interval enclosing the corresponding entry of every
matrix \(V\in\mathbf V\). Let \(R\in\mathbb Q^{n\times n}\) be a fixed
rational matrix.

Suppose outward-rounded interval arithmetic constructs an interval matrix
\(\mathbf E\) satisfying

\[
I-RV\in\mathbf E
\qquad\text{for every }V\in\mathbf V,
\]

and proves

\[
\boxed{
\max_{1\le i\le n}
\sum_{j=1}^n \sup |\mathbf E_{ij}| < 1.
}
\]

Then every matrix \(V\in\mathbf V\) is nonsingular.

### Proof

Fix any \(V\in\mathbf V\) and write \(E=I-RV\). The verified row-sum
bound gives

\[
\|E\|_\infty
=\max_i\sum_j |E_{ij}|
<1.
\]

Therefore the Neumann series

\[
(I-E)^{-1}=\sum_{m=0}^{\infty}E^m
\]

converges, so \(I-E=RV\) is invertible. Since \(R\) and \(V\) are square
and \(RV\) is invertible,

\[
\det(RV)=\det(R)\det(V)\ne0,
\]

which implies \(\det(V)\ne0\). Thus \(V\) is nonsingular. \(\square\)

The argument is uniform over the entire interval box, not merely its midpoint.

## Validated computation

The checker performs these steps:

1. Parse every entry of \(\mathbf V\) as an outward-rounded interval.
2. Parse every entry of \(R\) as an exact rational point; reject floats and
   non-point intervals.
3. Compute \(\mathbf E=I-R\mathbf V\) using outward-rounded interval
   addition and multiplication.
4. For each residual entry, bound its absolute value by
   \[
   \sup|[a,b]|=\max(|a|,|b|).
   \]
5. Sum the absolute-value upper bounds in each row and require every row sum
   to be strictly below one.

The strict inequality is essential. A bound equal to one is not sufficient.

### Examples

**A successful one-dimensional certificate.** Let
\(\mathbf V=[1.99,2.01]\) and \(R=1/2\). Then

\[
\mathbf E=1-\tfrac12\mathbf V=[-0.005,0.005],
\]

so \(\sup|\mathbf E|=0.005<1\). Every scalar in the interval is
nonsingular.

**A singular matrix that is not certified.** For

\[
V=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad R=I,
\]

the residual is

\[
I-RV=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
\]

Each row has absolute sum one, so the strict Neumann criterion fails. This
correctly refuses to certify the singular matrix.

## Certificate interface

The proposed optional fields are:

- `V_matrix`: an \(n\times n\) array of interval entries;
- `V_preconditioner`: an \(n\times n\) array of exact rational entries.

When both are supplied, the verifier uses the Neumann residual proof instead
of trusting the legacy `V_invertible` Boolean. If only the Boolean is
available, B4 remains `UNVERIFIED`; a successful set of other inequalities
does not turn that assertion into a proof.

The criterion is sufficient, not necessary. A failed test may indicate a
singular matrix, an interval enclosure that is too wide, or simply a poor
preconditioner. A better rational preconditioner can be searched for
numerically, then frozen and checked exactly by the verifier.

## Reproducibility and scope

The verifier implementation adds:

- an outward absolute-value upper-bound operation;
- shape and exactness checks for the matrix and preconditioner;
- the interval residual and strict row-sum test;
- regression cases for identity, rationally preconditioned diagonal,
  interval perturbation, singular matrices, invalid shapes and non-point
  preconditioners.

See [ns-cert-verifier PR #4](https://github.com/MatthewUtzig/ns-cert-verifier/pull/4).

**Remaining dependency:** the actual Navier–Stokes certificate and the
numerical matrix \(V\) have not been publicly recovered. This result supplies
a sound way to verify that obligation once the required interval data are
available; it does not establish that the authors' specific matrix passes.
