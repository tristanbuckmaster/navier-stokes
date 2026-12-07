# Q5 Riccati normalization, finite-time divergence, and first-passage sign audit

Date: 2026-12-07  
Task: NS-11-RICCATI-AUDIT-01  
Evidence: R1 conditional ODE/Picone theorem with exact-rational regression.

## 1. Conditional Q5 closure

Let \(p>1\), let \(Z_p(t)>0\), and suppose a Q5 reduction supplies differentiable scalars \(a(t)\), \(b(t)\), and a signed source \(F(t)\) satisfying
\[
\frac1p\frac{d}{dt}\log Z_p(t)=\lambda_p a(t),
\qquad
a'=a^2+2ba+F,
\qquad
b\geq0,
\qquad
\lambda_p=\frac{2(p-1)}p.
\tag{1}
\]
In the notation used by the Q5 branch, \(a=m_p-b_p\), \(b=b_p=(\nu p/2)J_p\), and \(F\) is the same-trajectory pressure/strain/curvature source in the \(a\)-equation. Equation (1) is an explicit hypothesis of this note; the derivation of its PDE source terms remains a separate obligation.

## 2. Correct logarithmic-moment Riccati identity

Set
\[
L_p=\frac1p\frac{d}{dt}\log Z_p=\lambda_p a.
\]
Then (1) gives the exact identity
\[
\boxed{
L_p'-\frac{p}{2(p-1)}L_p^2-2bL_p
=\lambda_p F.
}
\tag{2}
\]
Indeed, \(L_p'=\lambda_p a'\), \(L_p^2/\lambda_p=\lambda_p a^2\), and \(2bL_p=2\lambda_p ba\); subtracting leaves \(\lambda_p F\).

Thus the Riccati normalization associated with \(L_p=(1/p)(\log Z_p)'\) is \(L_p'-(1/\lambda_p)L_p^2-2bL_p\), not \(-L_p'-L_p^2\). Any alternative formula must state the additional identities or normalization that make it equivalent.

### Finite-time divergence criterion

If \(F(t)\geq0\) and \(L_p(s)>0\), then \(b\geq0\) and (2) imply
\[
L_p'\geq\frac1{\lambda_p}L_p^2.
\]
Consequently,
\[
L_p(t)\geq
\frac{L_p(s)}{1-(t-s)L_p(s)/\lambda_p},
\qquad s\leq t<s+\frac{\lambda_p}{L_p(s)}.
\]
Integrating \((\log Z_p)'=pL_p\) yields
\[
Z_p(t)\geq Z_p(s)
\left(1-\frac{(t-s)L_p(s)}{\lambda_p}\right)^{-p\lambda_p}.
\]
Therefore \(Z_p\) diverges no later than \(s+\lambda_p/L_p(s)\). This is a conditional blow-up criterion: the missing PDE step is a same-trajectory lower bound \(F\geq0\).

More generally, if \(F\geq-\varepsilon\) with \(\varepsilon>0\), then
\[
L_p'\geq\frac1{\lambda_p}L_p^2-\lambda_p\varepsilon.
\]
If \(L_p(s)>\lambda_p\sqrt{\varepsilon}\), comparison with the scalar Riccati ODE gives divergence within
\[
\frac1{2\sqrt{\varepsilon}}
\log\!\left(
\frac{L_p(s)+\lambda_p\sqrt{\varepsilon}}
     {L_p(s)-\lambda_p\sqrt{\varepsilon}}
\right).
\tag{3}
\]

## 3. Picone identity for a sign-changing source

Define
\[
\omega(t)=\exp\!\left(-2\int_s^t b(\tau)\,d\tau\right).
\]
From (1),
\[
(\omega a)'=\omega(a^2+F).
\]
For every absolutely continuous \(\psi\) with \(\psi(s)=1\) and \(\psi(T)=0\), integration by parts and completion of the square give
\[
\boxed{
a(s)+\int_s^T\omega(a\psi+\psi')^2\,dt
+\int_s^T\omega F\psi^2\,dt
=\int_s^T\omega(\psi')^2\,dt.
}
\tag{4}
\]
A smooth solution satisfying (1) must satisfy (4). Hence a rigorous lower bound on the weighted signed source that makes the left side exceed the right side rules out smooth continuation across this interval.

## 4. Correct first-passage orientation

Suppose a nonnegative \(C^1\) deficit \(D\) satisfies
\[
D'(t)\geq 2(p-1)b(t)\geq0.
\tag{5}
\]
To obtain an upper bound on the Fisher clock, the endpoints must be ordered as
\[
D(s)=0,\qquad D(T)=D_0>0.
\]
Then
\[
\int_s^T b(t)\,dt
\leq\frac{D_0}{2(p-1)},
\qquad
\omega(t)\geq
\exp\!\left(-\frac{D_0}{p-1}\right)
\geq1-\frac{D_0}{p-1}=:\ell.
\tag{6}
\]
The reversed endpoint convention \(D(s)=D_0>0,\ D(T)=0\) is incompatible with (5) for \(s<T\). A certificate must check the direction of the increment, not just the rational endpoint difference.

## 5. Optimal Picone test and required source mass

Among absolutely continuous tests with \(\psi(s)=1\), \(\psi(T)=0\),
\[
\int_s^T|\psi'|^2\,dt\geq\frac1{T-s},
\tag{7}
\]
by Cauchy–Schwarz, with equality for the linear test
\(\psi(t)=1-(t-s)/(T-s)\).

Write \(G=F\psi^2\), \(P=\int_s^T G_+\,dt\), and \(N=\int_s^T G_-\,dt\). Assume \(S_+\geq0\), \(D_-\geq0\), and
\[
P-N=\int_s^T G\,dt\geq S_+,
\qquad 0\leq N\leq D_-,
\]
together with \(0<\ell\leq\omega\leq1\). Then
\[
\begin{aligned}
\int_s^T\omega G\,dt
&\geq \ell P-N\\
&\geq \ell\max(0,S_++N)-N\\
&\geq \ell\max(0,S_++D_-)-D_-.
\end{aligned}
\tag{8}
\]
The last step uses that \(N\mapsto\ell\max(0,S_++N)-N\) is nonincreasing for \(0<\ell\leq1\). This is sharp under only the scalar envelope information \(\ell\leq\omega\leq1\); it does not exploit the additional time-monotonicity of the actual integrating factor. Thus a sufficient contradiction to (4) is
\[
a(s)+\ell\max(0,S_++D_-)-D_->\frac1{T-s}.
\tag{9}
\]
When \(E_\psi-a(s)+D_->0\), the corresponding strict source-mass target is
\[
S_+>S_{+,\rm req}:=
\frac{E_\psi-a(s)+D_-}{\ell}-D_-,
\qquad E_\psi=\frac1{T-s}.
\tag{10}
\]
If \(E_\psi-a(s)+D_-<0\), or if equality holds with \(D_->0\), the baseline terms already give a strict contradiction. In the boundary case \(E_\psi-a(s)+D_-=0\) and \(D_-=0\), one still needs \(S_+>0\) for strictness. The bounds \(S_+,D_-\) must apply to the same tested source \(G=F\psi^2\) on the same trajectory.

## 6. Exact p=365 diagnostic

For the p=365 receipt used by the Q5 branches, take
\[
D_0=\frac{253}{20000},\qquad
T-s\leq\frac{103}{62500}.
\]
With the corrected increasing-deficit orientation,
\[
\ell=1-\frac{D_0}{364}
=\frac{7279747}{7280000},
\qquad
E_\psi\geq\frac{62500}{103}.
\]
For illustration only, if \(a(s)=4/5\) and \(D_-=1/10\), (10) requires
\[
S_+> \frac{4544001306059}{7498139410}
\approx606.017.
\]
These illustrative \(a(s)\) and \(D_-\) are not asserted to be Navier–Stokes data. The calculation shows that the short p=365 interval makes the optimal test-energy floor large; a small synthetic source receipt with \(E_\psi=1\) does not meet the actual p=365 interval floor.

## 7. Remaining PDE obligations

This note does not prove finite-time blow-up. To turn (2) or (4) into a Navier–Stokes theorem, the research must still:
1. derive (1) from the actual smooth, finite-energy, unforced 3D solution with all pressure and transport terms accounted for;
2. prove a same-trajectory lower bound for \(F\), or a signed source-mass bound \(S_+,D_-\) for \(F\psi^2\);
3. establish the increasing first-passage deficit (5) with correctly oriented endpoints and verified p=365 input provenance;
4. obtain a positive lower bound for \(a(s)\) and close the profile/initial-data reconstruction.

The result is a conditional blow-up criterion and a corrected audit of the Riccati/Picone bookkeeping, not a constructed profile or a proof of the Clay problem.
