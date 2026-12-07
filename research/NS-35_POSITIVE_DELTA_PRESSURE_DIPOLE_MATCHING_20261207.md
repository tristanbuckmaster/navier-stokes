# NS-35 — Positive-power tail matching for the DSS degree-one pressure dipole

Date: 2026-12-07
Evidence: R1 conditional theorem; exact-rational exponent regression plus the existing exact angular dipole checker. No profile-existence or blow-up claim.

## 1. Objective and relation to existing results

The canonical mainline note **PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md** derives the degree-one pressure dipole from the leading angular tail under a differentiated \(O(r^{-2})\) remainder. The separate asymptotic-resonance analysis allows a general positive remainder exponent \(\delta>0\), but does not by itself identify the global dipole coefficient from the tail.

This result combines those statements: **any positive-power differentiated remainder is sufficient to determine the canonical degree-one pressure dipole entirely from the leading \(r^{-1}\) angular tail.** The full profile core is not an independent term in this first moment, because incompressibility turns the moment into a boundary flux.

## 2. Hypotheses and notation

Let \(W\in C^2(\mathbb R^3;\mathbb R^3)\) be globally divergence-free. For \(r\ge r_0\), suppose
\[
W(r,\omega)=r^{-1}V(\omega)+R(r,\omega),\qquad
V=A(\omega)\omega+B(\omega),\qquad B\cdot\omega=0,
\]
where, for some \(\delta>0\), uniformly in \(\omega\),
\[
|\nabla^j R(r,\omega)|\le C_j r^{-1-\delta-j},
\qquad j=0,1,2.
\]
The leading solenoidal constraint is
\[
A+\operatorname{div}_{S^2}B=0.
\]

Use the whole-space pressure convention
\[
-\Delta p=S,\qquad
S=\partial_i\partial_j(W_iW_j).
\]
The pressure is the canonical Riesz/Newtonian pressure, regular at the origin and with no added growing harmonic mode. Pressure constants are immaterial to the degree-one projection.

Write \(Y_a(\omega)=a\cdot\omega\) for a fixed vector \(a\), and define the degree-one source coefficient
\[
S_1(r)=\frac{3}{4\pi}\int_{S^2}\omega\,S(r,\omega)\,d\omega.
\]
Thus the degree-one part of \(S\) is \(S_1(r)\cdot\omega\), and
\[
\int_{B_R}x\,S(x)\,dx
=\frac{4\pi}{3}\int_0^R r^3 S_1(r)\,dr.
\]
The ball truncation is part of the definition; the unprojected absolute first moment need not converge.
## 3. Leading degree-one source cancellation

Put \(W_0=r^{-1}V\) and
\[
\mathcal C=(W_0\cdot\nabla)W_0
=r^{-3}(C_r\omega+C_T),\qquad
C_r=-A^2+B\cdot\nabla_{S^2}A-|B|^2,\quad
C_T=\nabla^{S^2}_B B.
\]
Because \(\operatorname{div}W_0=0\),
\[
\partial_j((W_0)_i(W_0)_j)=\mathcal C_i.
\]
The vector flux
\[
\int_{|x|=r}(W_0\otimes W_0)\omega\,dS
=\int_{S^2}A V\,d\omega
\]
is independent of \(r\). Applying the divergence theorem on any annulus gives
\[
0=\int_{r_1<|x|<r_2}\mathcal C\,dx
=\log(r_2/r_1)\int_{S^2}(C_r\omega+C_T)\,d\omega.
\]
Hence
\[
\int_{S^2}(C_r\omega+C_T)\,d\omega=0.
\]
The leading pressure source is \(S_0=r^{-4}G(\omega)\), with
\[
G=-C_r+\operatorname{div}_{S^2}C_T.
\]
For \(Y_a=a\cdot\omega\), surface integration by parts and
\(\nabla_{S^2}Y_a=a-Y_a\omega\) give
\[
\int_{S^2}G Y_a\,d\omega
=-a\cdot\int_{S^2}(C_r\omega+C_T)\,d\omega=0.
\]
Thus the \(r^{-4}\), degree-one pressure-source coefficient vanishes. The differentiated remainder hypotheses imply
\[
S(r,\omega)-r^{-4}G(\omega)=O(r^{-4-\delta}),
\qquad S_1(r)=O(r^{-4-\delta}).
\]
In particular, the degree-one first moment is absolutely convergent after angular projection.

## 4. Boundary-flux formula for the complete first moment

Set
\[
F=(W\cdot\nabla)W.
\]
Incompressibility gives both \(S=\operatorname{div}F\) and
\(F_i=\partial_j(W_iW_j)\). For every \(R>0\), two integrations by parts yield the exact identity
\[
M(R):=\int_{B_R}x\,S(x)\,dx
=\int_{\partial B_R}
\left[x(F\cdot\omega)-W(W\cdot\omega)\right]\,dS.
\tag{1}
\]
No asymptotic approximation has been used in (1), and there is no inner-boundary term because \(W\) is globally regular.

The differentiated tail expansion gives
\[
F\cdot\omega=R^{-3}C_r+O(R^{-3-\delta}),\qquad
W=R^{-1}V+O(R^{-1-\delta}),\qquad
W\cdot\omega=R^{-1}A+O(R^{-1-\delta}).
\]
Substitution in (1) shows
\[
M(R)=\int_{S^2}(C_r\omega-A V)\,d\omega+O(R^{-\delta}).
\]
Therefore \(M=\lim_{R\to\infty}M(R)\) exists and
\[
M=\int_{S^2}(C_r\omega-A V)\,d\omega.
\tag{2}
\]
## 5. Reduction to the leading angular tail

For each component, use \(\operatorname{div}_{S^2}B=-A\):
\[
\int_{S^2}Y_a(B\cdot\nabla_{S^2}A)\,d\omega
=-\int_{S^2}A\,\operatorname{div}_{S^2}(Y_aB)\,d\omega
=\int_{S^2}(A^2Y_a-A B\cdot\nabla_{S^2}Y_a)\,d\omega.
\]
Inserting \(C_r=-A^2+B\cdot\nabla A-|B|^2\) and \(V=A\omega+B\) into (2) gives
\[
\boxed{
M=-\int_{S^2}\left[\omega(A^2+|B|^2)+2AB\right]\,d\omega
=-\int_{S^2}\left[\omega|V|^2+2AB\right]\,d\omega.
}
\tag{3}
\]
Equation (3) is the central conclusion: the complete degree-one source moment, including the core, is fixed by the leading angular tail. The core does not supply a separate free dipole contribution.

## 6. Canonical pressure coefficient

Write the degree-one pressure as \(p^{(1)}(r,\omega)=\phi(r)\cdot\omega\). The radial equation for \(-\Delta p=S\), regular at \(r=0\) and with no growing \(rY_1\) mode at infinity, has the Green representation
\[
\phi(r)=\frac13\left[
r^{-2}\int_0^r s^3S_1(s)\,ds
+r\int_r^\infty S_1(s)\,ds
\right].
\tag{4}
\]
Since \(S_1(s)=O(s^{-4-\delta})\),
\[
\int_r^\infty s^3S_1(s)\,ds=O(r^{-\delta}),\qquad
r\int_r^\infty S_1(s)\,ds=O(r^{-2-\delta}).
\]
Also \(M=(4\pi/3)\int_0^\infty s^3S_1(s)\,ds\). Consequently,
\[
\boxed{
p^{(1)}(r,\omega)
=\frac{M\cdot\omega}{4\pi r^2}
+O(r^{-2-\delta}).
}
\tag{5}
\]
Combining (3) and (5), the canonical leading pressure dipole has vector coefficient
\[
\boxed{
q_1=-\frac{1}{4\pi}\int_{S^2}
\left[\omega|V|^2+2AB\right]\,d\omega,
\qquad Q_1(\omega)=q_1\cdot\omega.
}
\]

## 7. Threshold, time dependence, and limitations

- Any \(\delta>0\) suffices: the boundary-flux error is \(O(R^{-\delta})\), the projected first-moment tail is \(O(R^{-\delta})\), and the pressure remainder is \(O(r^{-2-\delta})\).
- At \(\delta=0\), these estimates only give an \(O(1)\) boundary error and a potentially logarithmically divergent first moment. A separate Dini/log-integrability hypothesis would be needed; no conclusion is asserted at the endpoint.
- For a time-periodic DSS tail, the argument applies phase by phase if the \(C_j\) and \(\delta>0\) bounds are uniform in phase. For a relative-periodic tail, the vector \(M\) transforms covariantly under the same rotation.
- This result does not prove that an actual DSS profile has the stated differentiated tail, does not construct a nonzero profile, and does not close its Floquet/stable-manifold or finite-energy reconstruction.
- It does not prove Navier–Stokes blow-up. It removes one pressure-matching ambiguity conditional on a positive-power differentiated tail.

## 8. Reproducibility and dependencies

Run:

~~~bash
python3 -B -W error research/check_ns35_positive_delta_pressure_dipole.py
python3 -B -W error research/check_pressure_dipole_boundary_moment.py
git diff --check
~~~

The second checker is the existing canonical exact-rational angular example; it is reused unchanged. The new checker validates the \(\delta>0\) radial moment and Green-tail exponent arithmetic exactly for several rational positive exponents. These tests do not replace the analytic proof.

Dependencies:
- **research/PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md** — canonical degree-one boundary-moment identity and nonzero angular example.
- **research/check_pressure_dipole_boundary_moment.py** — existing exact-rational angular regression.
- The exact leading-source cancellation in Section 3 above is also recorded in the current DSS pressure-resonance analysis; the present result adds the positive-\(\delta\) global dipole matching step.

Evidence level: R1 conditional analytic theorem. The exact-rational tests validate exponent arithmetic and the worked angular example, not the existence or tail bounds of an actual Navier–Stokes profile.
