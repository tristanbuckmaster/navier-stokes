# Q5 quartic reaction action: affine-orthogonal Fisher obstruction

**Date:** 2026-12-06 UTC  
**Target:** the H^{-1}(rho_4) reaction-action term in the quartic matched-Gaussian KL receiver.  
**Status:** rigorous functional counterexample; not a Navier--Stokes solution.

## 1. Axisymmetric five-dimensional density family

Write \(x=(y,z)\in\mathbb R^4\times\mathbb R\), and let \(\gamma_d\) be the standard Gaussian density on \(\mathbb R^d\). For \(L>0\), set
\[
\rho_L(y,z)=\gamma_4(y)\,\frac14\sum_{a\in\{-3L,-L,L,3L\}}\gamma_1(z-a).
\]
This is smooth, strictly positive, rapidly decaying, and invariant under rotations of the four horizontal variables. It is a legitimate positive axisymmetric weight geometry, though it is not asserted to arise from a Navier--Stokes trajectory.

For a mixture \(\rho=\sum_i w_i\rho_i\), pointwise Cauchy--Schwarz gives
\[
\frac{|\nabla\rho|^2}{\rho}
=\frac{|\sum_iw_i\nabla\rho_i|^2}{\sum_iw_i\rho_i}
\leq\sum_iw_i\frac{|\nabla\rho_i|^2}{\rho_i}.
\]
Each five-dimensional unit-covariance Gaussian has Fisher information \(5\), hence
\[
\boxed{I(\rho_L)=\int|\nabla\log\rho_L|^2\rho_L\leq5}
\]
uniformly in \(L\). The axial variance is
\[
\mathbb E Z^2=5L^2+1,
\]
so the Poincare constant is at least \(5L^2+1\), by testing with \(f=z\).

## 2. A centered source invisible to affine matching

Let \(s=L^2\). The axial Gaussian mixture has exact moments
\[
m_2=5s+1,\quad m_4=41s^2+30s+3,\quad
m_6=365s^3+615s^2+225s+15.
\]
Define
\[
a_L=\frac{m_4}{m_2},\qquad
q_L(z)=z^3-a_Lz,\qquad
Q_L(y,z)=\frac{q_L(z)}{\sqrt{\mathbb E q_L(Z)^2}}.
\]
Symmetry and the choice of \(a_L\) imply
\[
\mathbb E Q_L=0,\quad
\mathbb E Q_L^2=1,\quad
\mathbb E[ZQ_L]=0,\quad
\mathbb E[Z^2Q_L]=0.
\]
Independence and centering of \(y\) give the corresponding vanishing horizontal first and second moments. Thus the source has unit variance but is orthogonal to all affine-matching moments.

## 3. Lower bound for the weighted H^{-1} reaction action

Recall
\[
\mathcal J_\rho(Q)=
\sup_{\phi\in H^1(\rho)/\mathbb R}
\frac{(\mathbb E_\rho[Q\phi])^2}
{\mathbb E_\rho[|\nabla\phi|^2]}.
\]
Choose the admissible test \(\phi=Q_L\). Since \(q_L'=3z^2-a_L\),
\[
\mathcal J_{\rho_L}(Q_L)
\geq\frac{1}{\mathbb E[(Q_L')^2]}
=\frac{\mathbb E[q_L^2]}{\mathbb E[(q_L')^2]}.
\]
Exact moment reduction yields
\[
\boxed{
\mathcal J_{\rho_L}(Q_L)\geq
\frac{(5s+1)(72s^4+490s^3+297s^2+60s+3)}
{(41s^2+30s+3)(58s^2+30s+3)}
\geq\frac{s}{10}=\frac{L^2}{10}.
}
\]
The last inequality is exact: the difference from \(s/10\) is
\[
\frac{1222s^5+22250s^4+18553s^3+5790s^2+741s+30}
{10(41s^2+30s+3)(58s^2+30s+3)}>0.
\]
Therefore the action diverges at least quadratically in \(L\), while Fisher information is uniformly bounded and source variance is exactly one.

## 4. The obstruction survives affine projection

For this product density and axial source, the minimizing reaction lift can be chosen as
\(V_Q=(0,0,0,0,v_L(z))\). Its weak constraint is
\[
\partial_z(\rho_{L,z}v_L)=Q_L\rho_{L,z}.
\]
Testing with \(z\) and \(z^2/2\) gives
\[
\mathbb E[v_L]=-\mathbb E[ZQ_L]=0,\qquad
\mathbb E[Zv_L]=-\tfrac12\mathbb E[Z^2Q_L]=0.
\]
All horizontal cross-moments vanish by product symmetry. Hence the minimizing lift is orthogonal in \(L^2(\rho_L)\) to every affine vector field:
\[
P_{\rm aff}V_Q=0,\qquad
\|(I-P_{\rm aff})V_Q\|_{L^2(\rho_L)}^2
=\mathcal J_{\rho_L}(Q_L).
\]
Thus affine Gaussian matching does not remove this high-action mode. The obstruction applies to the non-affine reaction cost that enters the KL receiver, not merely to an affine component that the entropy identity discards.

The matched Gaussian has covariance \(\operatorname{diag}(1,1,1,1,5L^2+1)\). Entropy concavity gives
\[
D_{\rm KL}(\rho_L\Vert\gamma_L)
\leq\tfrac12\log(5L^2+1),
\]
so this example also separates the quadratic action growth from the logarithmic matched-Gaussian entropy upper bound.

## 5. Consequence for Q5 closure

There is no universal finite bound for the non-affine reaction action in terms of only:
- weighted Fisher information;
- the scalar variance of the reaction source; and
- even the matched-Gaussian KL entropy.

A closure of the Q5 quartic receiver therefore needs additional information: a weighted spectral-gap/Poincare estimate, higher-order geometry, or a PDE-specific relation between \(Q_4=6(A-\langle A\rangle_4)+12\nu(H-\langle H\rangle_4)\) and \(\rho_4\). The example does not rule out such a relation along actual Navier--Stokes trajectories.

`verify_q5_reaction_action_obstruction.py` checks the exact moment reduction and the \(L^2/10\) lower bound with always-on rational checks. This is a functional obstruction, not a Navier--Stokes counterexample and not a blow-up result.
