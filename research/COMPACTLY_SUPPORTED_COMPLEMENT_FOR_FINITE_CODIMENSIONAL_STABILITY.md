# Compactly supported divergence-free complements for finite-codimensional stability

**Date:** 2026-12-05

**Status:** exact functional-analytic proposition; application requires the paper's stability space and manifold hypotheses  
**Target:** remove the assumption that the finite-dimensional unstable complement already has compactly supported basis fields.

## 1. Proposition

Let X be a Banach space, let D be a dense linear subspace of X, and
let K be a closed subspace of finite codimension N. Then there exists
an N-dimensional subspace E contained in D such that
\[
X=K\oplus E.
\tag{1}
\]
In particular, for
\[
X=\dot H^1_\sigma(\mathbb R^3),\qquad
D=C_{c,\sigma}^{\infty}(\mathbb R^3),
\]
every closed finite-codimensional subspace of the divergence-free
homogeneous Sobolev space has a compactly supported,
smooth, divergence-free complement.

This does not require the originally chosen unstable eigenfunctions
or complement vectors to be compactly supported.

## 2. Proof by the finite-dimensional quotient

Let \(q:X\to X/K\) be the quotient map. It is continuous and
surjective. Since D is dense in X, \(q(D)\) is dense in \(X/K\).
But \(X/K\) is finite-dimensional, and every linear subspace of a
finite-dimensional normed space is closed. Hence
\[
q(D)=X/K.
\]
Choose \(d_1,\ldots,d_N\in D\) whose quotient classes form a basis
of \(X/K\), and set \(E=\operatorname{span}\{d_1,\ldots,d_N\}\).
Then \(q|_E:E\to X/K\) is an isomorphism. Therefore
\(K\cap E=\{0\}\) and every \(x\in X\) has a unique decomposition
\(x=k+e\), with \(k\in K\), \(e\in E\). This proves (1).

Because E is finite-dimensional, \((q|_E)^{-1}\) is bounded. The
projection onto E along K is
\[
P_E=(q|_E)^{-1}q,\qquad P_K=I-P_E.
\tag{2}
\]
Both projections are bounded. The support of every element of E is
contained in the fixed compact set
\[
K_E=\bigcup_{j=1}^N\operatorname{supp}d_j.
\]
Thus finite-dimensional corrections in E preserve smoothness,
incompressibility, and compact support.

## 3. Application to a linear stable slice

Suppose the stability condition is \(e\in K\), where K is closed and
finite-codimensional in X. For any cutoff error e_R, define
\[
\widetilde e_R=P_K e_R=e_R-P_Ee_R.
\]
Then \(\widetilde e_R\in K\), and
\[
\|\widetilde e_R\|_X\le\|P_K\|\,\|e_R\|_X,\qquad
\|P_Ee_R\|_X\le\|P_E\|\,\|e_R\|_X.
\tag{3}
\]
If \(e_R=O(R^{-1/2})\) in X, both the stable-slice perturbation and
the finite-dimensional correction are \(O(R^{-1/2})\). Since
\(P_Ee_R\in E\subset C_{c,\sigma}^{\infty}\), adding or subtracting
this correction preserves compact support and divergence-free
structure of the finite-energy cutoff datum.

## 4. Application to a nonlinear stable manifold

Suppose a local stable manifold \(\mathcal M\) through zero is a
\(C^1\) submanifold of X of codimension N, with tangent space
\(K=T_0\mathcal M\). Use the complement E constructed above.
The local graph theorem gives, near zero,
\[
\mathcal M=\{k+\Phi(k):k\in K,\ \|k\|_X<r\},
\]
where \(\Phi:K\to E\) is \(C^1\), \(\Phi(0)=0\), and
\(D\Phi(0)=0\).

For a small cutoff error e_R, decompose
\(e_R=k_R+e_R^E\) using (2), and define
\[
\widetilde e_R=k_R+\Phi(k_R)\in\mathcal M.
\]
The change from the cutoff datum is
\[
h_R=\widetilde e_R-e_R=\Phi(k_R)-e_R^E\in E.
\]
Local boundedness of \(D\Phi\) and boundedness of the projections give
\[
\|\widetilde e_R\|_X+\|h_R\|_X
\le C_{\mathcal M}\|e_R\|_X.
\tag{4}
\]
Because E is contained in \(C_{c,\sigma}^{\infty}\), the nonlinear
stable-manifold correction also preserves compact support and
divergence-free structure. Its support is contained in the fixed
compact set \(K_E\), independent of R.

## 5. What this removes, and what it does not

The proposition removes the need to assume that the original
finite-dimensional unstable modes are themselves compactly
supported. Density of compactly supported divergence-free test fields
is enough to choose a compactly supported complement to any
finite-codimensional closed tangent space.

It does **not** prove that the paper's stability set is a \(C^1\)
manifold. The application still requires:

1. The exact perturbation space X used in the stability theorem.
2. Density of \(C_{c,\sigma}^{\infty}\) in that exact norm.
3. Closedness and finite codimension of the stable tangent space K.
4. For the nonlinear case, the \(C^1\) local-manifold/graph property.
5. The exact smallness radius and bounded projection constants.

If the paper provides only an unspecified finite-codimensional set,
without a closed subspace or a differentiable manifold structure, the
corresponding application cannot be inferred from this proposition.

**Classification:** exact functional-analytic proposition and conditional
stable-manifold application; not a Navier–Stokes blow-up theorem.
