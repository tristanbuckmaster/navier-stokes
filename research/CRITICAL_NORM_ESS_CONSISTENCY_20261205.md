# Critical-norm consistency audit of the claimed unforced blowup rate

**Date:** 5 December 2026  
**Status:** Independent scaling and continuation-criterion audit; not a blowup proof and not a verification of the numerical profile.

## 1. Input claim and scaling

The Alpöge–Buckmaster manuscript reports a gradient-rate asymptotic of the form

\[
\|\nabla u(t)\|_{L^2(\mathbb R^3)} \asymp (T-t)^{-1/4}.
\]

For the Navier–Stokes scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\]
we have
\[
\|u_\lambda\|_2^2=\lambda^{-1}\|u\|_2^2,\qquad
\|\nabla u_\lambda\|_2=\lambda^{1/2}\|\nabla u\|_2,\qquad
\|u_\lambda\|_3=\|u\|_3.
\]
Taking the self-similar concentration scale \(\lambda(t)\asymp(T-t)^{-1/2}\) gives exactly
\[
\|\nabla u(t)\|_2\asymp(T-t)^{-1/4}.
\]
Thus the claimed exponent is dimensionally consistent with a Type-I self-similar concentration in the homogeneous \(H^1\) norm.

## 2. Compatibility with the energy inequality

The squared gradient rate is
\[
\|\nabla u(t)\|_2^2\asymp(T-t)^{-1/2}.
\]
Its time integral is finite:
\[
\int_{t_0}^{T}(T-t)^{-1/2}\,dt=2\sqrt{T-t_0}<\infty.
\]
Consequently this rate, by itself, does not contradict the Leray energy-dissipation bound. The kinetic-energy scaling \(\|u_\lambda\|_2^2\sim\lambda^{-1}\) is also compatible with concentration while keeping total energy bounded. These observations establish consistency only; they do not establish existence of a singular solution.

## 3. Endpoint \(L^3\) obstruction

The Escauriaza–Seregin–Šverák endpoint regularity theorem states, in the whole-space setting, that a suitable Leray–Hopf solution with
\[
u\in L^\infty((0,T);L^3(\mathbb R^3))
\]
cannot develop a first singularity at \(T\).

Because \(L^3\) is scale invariant, a single self-similar profile with a uniformly bounded finite \(L^3\) norm would be incompatible with finite-time blowup. Therefore any valid smooth-data blowup construction must fail the uniform endpoint bound: its \(L^3\) norm must become unbounded, or the hypotheses needed to apply the endpoint theorem must fail. The reported \(\dot H^1\) rate alone does not decide this issue.

## 4. Conditional tail calculation: the borderline \(1/r\) case

This is a diagnostic calculation, **not an assertion about the actual Alpöge–Buckmaster profile**.

Suppose a rescaled profile has a nontrivial log-periodic tail
\[
U(y)\sim |y|^{-1}W(\log|y|,y/|y|),
\]
with nonzero angular/log-periodic average of \(|W|^3\). Then, up to bounded oscillatory factors,
\[
\int_{1<|y|<R}|U(y)|^3\,dy
\sim \int_1^R r^2r^{-3}\,dr
=\log R.
\]
A physical localization radius that corresponds to a rescaled cutoff \(R(t)\asymp\lambda(t)\) would therefore produce
\[
\|u(t)\|_3\sim (\log\lambda(t))^{1/3}
\sim |\log(T-t)|^{1/3}.
\]
Such slow divergence is consistent with the endpoint obstruction: it is unbounded, even though the energy and the stated \(\dot H^1\) dissipation integral remain finite. Whether this mechanism is present must be determined from the actual profile and localization estimates.

## 5. Required verification tasks

1. Extract the precise far-field asymptotics and function spaces of the proposed discretely self-similar profile.
2. Determine whether its \(L^3\) norm is finite, logarithmically divergent, or has another growth law.
3. Reproduce rigorous upper and lower bounds for \(\int_{|y|<R}|U(y)|^3\,dy\) as \(R\to\infty\), including the discrete-scale oscillations.
4. Track the physical localization cutoff \(R(t)\) and prove that the cutoff error remains controlled up to the proposed singular time.
5. Check the resulting physical \(L^3\) growth against the exact hypotheses of the endpoint regularity theorem.
6. Verify that the \(\dot H^1\) asymptotic and uniform energy bounds follow from the same constructed solution, not from incompatible approximations.

## 6. Current conclusion

The claimed \((T-t)^{-1/4}\) gradient rate is consistent with Navier–Stokes scaling and with finite total energy dissipation. It is not sufficient to imply blowup. The scale-invariant \(L^3\) continuation criterion imposes a decisive additional requirement: a genuine blowup solution must not remain uniformly bounded in \(L^3\). A borderline \(1/r\) profile tail would yield logarithmic \(L^3\) divergence, but this remains a conditional scenario until the published profile's tail and localization estimates are independently established.

**Priority:** Treat the profile's far-field \(L^3\) behavior and the localization cutoff as explicit proof obligations in the next verification branch.

## References

- Alpöge–Buckmaster, *Finite-time blowup for the three-dimensional incompressible Navier–Stokes equations*, manuscript and accompanying repository, `paper/finite-time-blow-up-navier-stokes.pdf`.
- L. Escauriaza, G. Seregin and V. Šverák, *L_{3,\infty}-solutions of the Navier–Stokes equations and backward uniqueness*, Russian Mathematical Surveys 58 (2003), 211–250.
- C. L. Fefferman, *Existence and Smoothness of the Navier–Stokes Equation*, Clay Millennium Problem description.
