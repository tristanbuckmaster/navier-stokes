# Sharpness of the energy-controlled pressure quadrupole within smooth solenoidal velocities

Date: 2026-12-07
Task: NS-67
Base: 488607ea24a5040b01b1b04ad6d09b85706ac6ba
Evidence: R1 analytic construction; R2 exact-rational algebraic regression.

## Theorem

For every E_*>0 there is a sequence u_N in C_c^infinity(R^3;R^3), div u_N=0, with kinetic energy exactly E_* such that, for the integrated stress
S_N=int_{R^3} u_N tensor u_N dx,
the normalized tensors converge:
S_N -> diag(2E_*,0,0).

Consequently the constants in the energy-only quadrupole bounds
|p_2(r omega)| <= E_*/(pi r^3),
|grad p_2(r omega)| <= 3 E_*/(pi r^4)
are sharp even when the stress is restricted to smooth compactly supported divergence-free velocities. Neither equality is attained by a nonzero compactly supported divergence-free velocity; the constants are sharp suprema.

## Construction

Fix a nonzero real phi in C_c^infinity(R^3), and let
psi_N(x)=N^{-1} phi(x) sin(N x_2),
u_N=(partial_2 psi_N, -partial_1 psi_N, 0).

Then div u_N=0 identically and u_N is smooth and compactly supported. Its components are
u_{N,1}=phi cos(Nx_2)+N^{-1}(partial_2 phi)sin(Nx_2),
u_{N,2}=-N^{-1}(partial_1 phi)sin(Nx_2).

Put A=int phi^2>0. Expanding the integrated stress and integrating the oscillatory terms by parts in x_2 gives
S_{N,11}=A/2+O_phi(N^{-2}),
S_{N,12}=O_phi(N^{-2}),
S_{N,22}=O_phi(N^{-2}),
and all entries involving the third coordinate vanish. For example,
int phi^2 cos(2Nx_2) = -(4N^2)^{-1} int partial_2^2(phi^2) cos(2Nx_2),
and
int g sin(2Nx_2)=-(2N)^{-1}int partial_2 g cos(2Nx_2)
for compactly supported smooth g. These identities yield the stated O(N^-2) estimates; the remaining terms are bounded directly by the corresponding derivative L1 or L2 norms of phi.

Thus tr S_N=A/2+O_phi(N^-2). For all sufficiently large N this trace is positive. Define
v_N = (2E_*/tr S_N)^{1/2} u_N.
Then the energy of v_N is exactly E_*, and
int v_N tensor v_N -> 2E_* e_1 tensor e_1.

## Sharpness of the two coefficients

For S_*=diag(2E_*,0,0), its trace-free part is
A_*=S_*-(tr S_*/3)I=diag(4E_*/3,-2E_*/3,-2E_*/3).
At omega=e_1,
p_2(r e_1)=3(e_1^T A_*e_1)/(4 pi r^3)=E_*/(pi r^3).
Using
grad p_2(r omega)=3(2A omega-5(omega^T A omega)omega)/(4 pi r^4),
we obtain
|grad p_2(r e_1)|=3E_*/(pi r^4).
The pressure and gradient coefficients are continuous functions of S, so the normalized sequence v_N approaches both equalities. Hence neither constant can be reduced uniformly over smooth compactly supported divergence-free velocities.

## Nonattainment

If a nonzero compactly supported divergence-free u had S=diag(m,0,0) in some orthonormal basis, then
int |u_2|^2=int |u_3|^2=0,
so u=u_1 e_1 almost everywhere. The divergence constraint gives partial_1 u_1=0 distributionally. A compactly supported function independent of x_1 must vanish, a contradiction. Thus rank-one stress is not attained by a nonzero compactly supported solenoidal field, although it is approached by the sequence above.

## Relation to prior work and limitations

This sharpness result complements NS-51, NS-52 and NS-53. NS-51 identifies the compact-stress quadrupole; NS-52 bounds its coefficient by energy; NS-53 bounds its gradient. NS-67 shows that incompressibility and smooth compact support alone cannot improve either energy-only coefficient.

The construction is kinematic. It does not produce a Navier-Stokes trajectory, control the pressure-gradient remainder for positive-time noncompact stress, constrain the singular core, or establish vortex stretching or finite-time blow-up. Any improved estimate must use additional dynamical information beyond energy, smoothness, compact support, and incompressibility.

## Validation

Run:
python3 -B -W error research/test_ns67_divfree_pressure_quadrupole_sharpness.py -v

The exact-rational regression checks the limiting stress normalization, trace-free tensor, pressure coefficient, gradient coefficient, and convergence of both coefficients. It is an algebraic regression for the formulas, not a substitute for the analytic integration-by-parts proof.
