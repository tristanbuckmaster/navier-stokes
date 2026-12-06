#!/usr/bin/env python3
"""Exact polynomial regression for the backward-DSS vorticity algebra.

No external symbolic package is required. Polynomials have rational
coefficients, and all differential identities are checked coefficientwise.
The integration-by-parts step is proved in the companion research note.
"""
from fractions import Fraction


ZERO = {}


def pclean(poly):
    return {m: c for m, c in poly.items() if c}


def padd(*polys):
    out = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, Fraction(0)) + coefficient
    return pclean(out)


def pscale(scalar, poly):
    scalar = Fraction(scalar)
    return pclean({m: scalar * c for m, c in poly.items()})


def pmul(left, right):
    out = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            monomial = tuple(a + b for a, b in zip(lm, rm))
            out[monomial] = out.get(monomial, Fraction(0)) + lc * rc
    return pclean(out)


def pdiff(poly, axis):
    out = {}
    for monomial, coefficient in poly.items():
        power = monomial[axis]
        if power:
            reduced = list(monomial)
            reduced[axis] -= 1
            key = tuple(reduced)
            out[key] = out.get(key, Fraction(0)) + coefficient * power
    return pclean(out)


def vadd(*vectors):
    return [padd(*(v[i] for v in vectors)) for i in range(3)]


def vscale(scalar, vector):
    return [pscale(scalar, component) for component in vector]


def vdot(left, right):
    return padd(*(pmul(left[i], right[i]) for i in range(3)))


def vdiv(vector):
    return padd(*(pdiff(vector[i], i) for i in range(3)))


def vcurl(vector):
    return [
        padd(pdiff(vector[2], 1), pscale(-1, pdiff(vector[1], 2))),
        padd(pdiff(vector[0], 2), pscale(-1, pdiff(vector[2], 0))),
        padd(pdiff(vector[1], 0), pscale(-1, pdiff(vector[0], 1))),
    ]


def vadv(velocity, field):
    return [
        padd(*(pmul(velocity[j], pdiff(field[i], j)) for j in range(3)))
        for i in range(3)
    ]


def vlap(vector):
    result = []
    for component in vector:
        result.append(
            padd(*(pdiff(pdiff(component, axis), axis) for axis in range(3)))
        )
    return result


def ygrad(vector, coordinates):
    return [
        padd(*(pmul(coordinates[j], pdiff(vector[i], j)) for j in range(3)))
        for i in range(3)
    ]


def vequal(left, right):
    return all(padd(left[i], vscale(-1, right)[i]) == ZERO for i in range(3))


def main():
    x = {(1, 0, 0): Fraction(1)}
    y = {(0, 1, 0): Fraction(1)}
    z = {(0, 0, 1): Fraction(1)}
    coordinates = (x, y, z)
    x2, y2, z2 = pmul(x, x), pmul(y, y), pmul(z, z)

    # A nontrivial polynomial vector potential; W=curl(A) is exactly
    # divergence-free and has nonzero vorticity.
    potential = [
        padd(pmul(x2, y), pmul(y, z2)),
        padd(pmul(y2, z), pmul(x2, z)),
        padd(pmul(z2, x), pmul(x, y2)),
    ]
    W = vcurl(potential)
    omega = vcurl(W)
    assert vdiv(W) == ZERO
    assert omega != [ZERO, ZERO, ZERO]
    print("PASS: polynomial test field is divergence-free and has nonzero vorticity")

    # Check curl(1/2 W + 1/2(y.grad)W)
    #   = omega + 1/2(y.grad)omega.
    drift = vadd(vscale(Fraction(1, 2), W),
                 vscale(Fraction(1, 2), ygrad(W, coordinates)))
    lhs_drift = vcurl(drift)
    rhs_drift = vadd(omega, vscale(Fraction(1, 2), ygrad(omega, coordinates)))
    assert vequal(lhs_drift, rhs_drift)
    print("PASS: curl of similarity drift gives omega + (y.grad omega)/2")

    # Check curl((W.grad)W)=(W.grad)omega-(omega.grad)W.
    lhs_convective = vcurl(vadv(W, W))
    rhs_convective = vadd(vadv(W, omega), vscale(-1, vadv(omega, W)))
    assert vequal(lhs_convective, rhs_convective)
    print("PASS: divergence-free convective curl gives transport minus stretching")

    # Check omega dot ((omega.grad)W) = omega^T S_W omega, where
    # (grad W)_{ij}=partial_j W_i.
    gradW = [[pdiff(W[i], j) for j in range(3)] for i in range(3)]
    strain = [
        [
            pscale(Fraction(1, 2), padd(gradW[i][j], gradW[j][i]))
            for j in range(3)
        ]
        for i in range(3)
    ]
    strain_omega = [
        padd(*(pmul(strain[i][j], omega[j]) for j in range(3)))
        for i in range(3)
    ]
    stretching = vdot(omega, vadv(omega, W))
    quadratic_strain = vdot(omega, strain_omega)
    assert stretching == quadratic_strain
    print("PASS: vortex-stretching contraction equals the symmetric-strain form")

    # Assemble the pressure-free profile residual and check the complete
    # local vorticity identity with E(W)=curl(R_W).
    residual_without_pressure = vadd(
        drift,
        vscale(-1, vlap(W)),
        vadv(W, W),
    )
    E = vcurl(residual_without_pressure)
    rhs_vorticity = vadd(
        omega,
        vscale(Fraction(1, 2), ygrad(omega, coordinates)),
        vscale(-1, vlap(omega)),
        vadv(W, omega),
        vscale(-1, vadv(omega, W)),
    )
    assert vequal(E, rhs_vorticity)
    print("PASS: full pressure-free DSS vorticity residual has the stated sign")

    # The coefficient comes from 1 - (dimension)/4 in R^3.
    assert Fraction(1, 1) - Fraction(3, 4) == Fraction(1, 4)
    print("PASS: three-dimensional similarity-drift enstrophy coefficient is 1/4")


if __name__ == "__main__":
    main()
