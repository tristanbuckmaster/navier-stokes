# Exact audit: leading dilation flux for the quintic cutoff

**Date:** 2026-12-05  
**Status:** exact rational calculation; corrects a coefficient in the prior cutoff-energy note.

## Setup
Take chi(rho)=1 on [0,1], chi(1+z)=1-10z^3+15z^4-6z^5 on z in [0,1], and chi=0 for rho>=2. Suppose W(s,r theta)=r^(-1)A(s,theta)+o(r^(-1)) uniformly enough to pass through the annular integral.

For D_R=integral |W|^2 y dot grad(chi_R^2) dy, the leading coefficient is integral_0^infinity rho (chi^2)'(rho) d rho times the angular mass.

## Exact integration
Integration by parts gives integral rho (chi^2)' = [rho chi^2]_0^infinity - integral chi^2 = - integral chi^2. **There is no factor 2.**

The transition polynomial has squared integral 181/462. The cutoff also equals one on the unit interval, so the full mass is 1+181/462=643/462. Therefore the correct coefficient is **-643/462**, and D_R=-(643/462) R integral_S2 |A|^2 + o(R).

## Correction
The earlier value 181/462 counted only the transition interval and omitted the plateau [0,1]. The earlier factor -2 is also incorrect. Replace the previous coefficient -181/231 by -643/462. The qualitative conclusion is unchanged: for nonzero leading angular profile, the dilation flux is negative and order R under the stated uniform asymptotic.

## Reproduction
Run `python3 research/check_cutoff_dilation_flux_coefficient.py`. The standard-library Fraction checker validates the transition integral, full cutoff mass, correct coefficient, and both erroneous values as negative regression cases.

**Scope limitation:** this is a cutoff integral calculation conditional on the profile asymptotic. It neither constructs nor rules out a Navier–Stokes singularity.
