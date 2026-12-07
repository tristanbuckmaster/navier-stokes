# Full momentum residual and energy audit of the NS-65 toroidal test field

Date: 2026-12-07. Evidence: R1 exact residual identity; R2 exact-rational regression.

## Field and cylindrical representation

The NS-65 field is

`u = a f(r,c)`, `a=(-y,x,0)`, `c=z/r`,

`f(r,c)=r^(-2)+r^(-3)P_3(c)`.

In cylindrical coordinates `(s,theta,z)`, this is purely azimuthal:

`u_theta=s f(r,c)`, `u_s=u_z=0`.

It is divergence-free, but the pressure-Poisson compatibility calculation alone does not imply the momentum equation.

## Exact vector Laplacian

For an axisymmetric pure swirl `u_theta=s f(s,z)`,

`(Delta u)_theta = (partial_ss + s^(-1)partial_s + partial_zz - s^(-2))u_theta = s(Delta_scalar f + 2 s^(-1)partial_s f)`.

For `f=r^(-beta)P_l(c)`,

`Delta_scalar f = [beta(beta-1)-l(l+1)]r^(-beta-2)P_l(c)`,

`2 s^(-1)partial_s f = -2r^(-beta-2)[beta P_l(c)+cP_l'(c)]`.

Applying this to the two terms gives

`Delta u = a[-2r^(-4)-r^(-5)(12P_3(c)+2cP_3'(c))]`

`= a[-2r^(-4)-r^(-5)(45c^3-21c)]`,

which is nonzero.

## Convective acceleration

For an axisymmetric pure swirl,

`(u dot grad)u = -(u_theta^2/s)e_s`.

It is purely cylindrical-radial and has no azimuthal component. An axisymmetric pressure gradient also has no azimuthal component. Thus the steady unforced NS azimuthal equation reduces to

`nu (Delta u)_theta = 0`,

which the NS-65 field fails for every positive viscosity. It is not a steady Navier–Stokes solution in the axisymmetric pressure class. In the unsteady equation, its azimuthal component must evolve by the swirl heat operator; the fixed two-term homogeneous ansatz is not stationary.

## Energy and core audit

At infinity, `u_theta ~ sin(theta)/r`, so the energy integral has a linearly divergent radial tail. At the origin, the `r^(-3)P_3` scalar factor makes the velocity more singular and the energy integral diverges there as well. The field is an exterior resonance test field, not finite-energy initial data.

## Research consequence

NS-65 is useful only as a pressure-resonance compatibility witness. Any blow-up candidate must additionally solve the azimuthal momentum equation, couple to meridional transport where necessary, satisfy core matching, and produce admissible finite-energy initial data. Pressure resonance cancellation is necessary for the chosen ansatz but far from sufficient for a Navier–Stokes solution.

## Validation

Run `python3 -B research/test_ns66_toroidal_momentum_residual_audit.py`. The exact-rational checker verifies the vector-Laplacian coefficients from the spherical radial/angular identities, confirms the convective acceleration has no azimuthal component, and checks the divergent energy scalings.
