#!/usr/bin/env python3
"""Exact Fourier checks for relative-periodic profile covariance.

All Fourier coefficients are Gaussian rationals. The script verifies spatial
identities and full orthogonal covariance (including reflections) on a
manufactured periodic field. It is not a Navier-Stokes solver or a proof
of profile existence.
"""
from fractions import Fraction as F

Vec = tuple[int, int, int]
CQ = tuple[F, F]                 # real and imaginary parts
Poly = dict[Vec, CQ]
Matrix = tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]
ZERO: CQ = (F(0), F(0))


def cadd(a: CQ, b: CQ) -> CQ:
    return (a[0] + b[0], a[1] + b[1])


def cmul(a: CQ, b: CQ) -> CQ:
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def cscale(a: CQ, q: F) -> CQ:
    return (a[0] * q, a[1] * q)


def imul(a: CQ, n: int) -> CQ:
    return (-F(n) * a[1], F(n) * a[0])


def padd(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, value in b.items():
        out[k] = cadd(out.get(k, ZERO), value)
        if out[k] == ZERO:
            del out[k]
    return out


def pscale(a: Poly, q: F) -> Poly:
    if q == 0:
        return {}
    return {k: cscale(value, q) for k, value in a.items()
            if cscale(value, q) != ZERO}


def pmul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[j] + kb[j] for j in range(3))
            out[k] = cadd(out.get(k, ZERO), cmul(va, vb))
            if out[k] == ZERO:
                del out[k]
    return out


def pderiv(a: Poly, axis: int) -> Poly:
    out = {}
    for k, value in a.items():
        derived = imul(value, k[axis])
        if derived != ZERO:
            out[k] = derived
    return out


def plap(a: Poly) -> Poly:
    out = {}
    for k, value in a.items():
        factor = -sum(component * component for component in k)
        derived = cscale(value, F(factor))
        if derived != ZERO:
            out[k] = derived
    return out
def sin_mode(k: Vec) -> Poly:
    minus = tuple(-component for component in k)
    return {k: (F(0), F(-1, 2)), minus: (F(0), F(1, 2))}


def pmean(a: Poly) -> F:
    value = a.get((0, 0, 0), ZERO)
    if value[1] != 0:
        raise AssertionError(f"non-real constant Fourier coefficient: {value}")
    return value[0]


def mean_square(a: Poly) -> F:
    return pmean(pmul(a, a))


def sum_means_of_squares(values: list[Poly]) -> F:
    return sum((mean_square(value) for value in values), F(0))


def matvec(q: Matrix, v: Vec) -> Vec:
    return tuple(sum(q[i][j] * v[j] for j in range(3))
                 for i in range(3))


def determinant(q: Matrix) -> int:
    return (
        q[0][0] * (q[1][1] * q[2][2] - q[1][2] * q[2][1])
        - q[0][1] * (q[1][0] * q[2][2] - q[1][2] * q[2][0])
        + q[0][2] * (q[1][0] * q[2][1] - q[1][1] * q[2][0])
    )


def check_orthogonal_isometry(q: Matrix) -> None:
    for i in range(3):
        for j in range(3):
            dot = sum(q[k][i] * q[k][j] for k in range(3))
            assert dot == (1 if i == j else 0)
    assert determinant(q) in (-1, 1)


def divergence(w: list[Poly]) -> Poly:
    out: Poly = {}
    for j in range(3):
        out = padd(out, pderiv(w[j], j))
    return out


def curl(w: list[Poly]) -> list[Poly]:
    return [
        padd(pderiv(w[2], 1), pscale(pderiv(w[1], 2), F(-1))),
        padd(pderiv(w[0], 2), pscale(pderiv(w[2], 0), F(-1))),
        padd(pderiv(w[1], 0), pscale(pderiv(w[0], 1), F(-1))),
    ]


def strain_matrix(w: list[Poly]) -> list[list[Poly]]:
    return [[pscale(padd(pderiv(w[i], j), pderiv(w[j], i)), F(1, 2))
             for j in range(3)] for i in range(3)]
def vector_transform(w: list[Poly], q: Matrix) -> list[Poly]:
    """Fourier representation of Q w(Q^T y): k maps to Q k, vector to Qv."""
    out: list[Poly] = [{}, {}, {}]
    for j in range(3):
        for k, coefficient in w[j].items():
            rotated_k = matvec(q, k)
            for i in range(3):
                factor = q[i][j]
                if factor:
                    term = {rotated_k: cscale(coefficient, F(factor))}
                    out[i] = padd(out[i], term)
    return out


def matrix_transform(a: list[list[Poly]], q: Matrix) -> list[list[Poly]]:
    """Fourier representation of Q A(Q^T y) Q^T."""
    out = [[{} for _ in range(3)] for _ in range(3)]
    for j in range(3):
        for k in range(3):
            for wave, coefficient in a[j][k].items():
                rotated_wave = matvec(q, wave)
                for i in range(3):
                    for ell in range(3):
                        factor = q[i][j] * q[ell][k]
                        if factor:
                            term = {rotated_wave:
                                    cscale(coefficient, F(factor))}
                            out[i][ell] = padd(out[i][ell], term)
    return out


def vorticity_stretching(w: list[Poly]) -> Poly:
    omega = curl(w)
    out: Poly = {}
    for i in range(3):
        for j in range(3):
            term = pmul(pmul(omega[i], omega[j]), pderiv(w[i], j))
            out = padd(out, term)
    return out


def strain_stretching(w: list[Poly]) -> Poly:
    omega = curl(w)
    strain = strain_matrix(w)
    out: Poly = {}
    for i in range(3):
        for j in range(3):
            term = pmul(pmul(omega[i], omega[j]), strain[i][j])
            out = padd(out, term)
    return out


def convection(w: list[Poly]) -> list[Poly]:
    """Vector field (W dot grad)W."""
    return [
        sum_polys([pmul(w[j], pderiv(w[i], j)) for j in range(3)])
        for i in range(3)
    ]


def sum_polys(values: list[Poly]) -> Poly:
    out: Poly = {}
    for value in values:
        out = padd(out, value)
    return out


def gradient_nonlinear(w: list[Poly]) -> Poly:
    """(W dot grad)W dot (-Delta W), as a scalar Fourier polynomial."""
    advective = convection(w)
    return sum_polys([
        pmul(advective[i], pscale(plap(w[i]), F(-1)))
        for i in range(3)
    ])


def trace_strain_cube(w: list[Poly]) -> Poly:
    strain = strain_matrix(w)
    out: Poly = {}
    for i in range(3):
        for j in range(3):
            for k in range(3):
                term = pmul(pmul(strain[i][j], strain[j][k]),
                            strain[k][i])
                out = padd(out, term)
    return out


def gradient_norm_sq(w: list[Poly]) -> F:
    return sum_means_of_squares(
        [pderiv(w[i], j) for i in range(3) for j in range(3)]
    )


def vorticity_gradient_norm_sq(w: list[Poly]) -> F:
    omega = curl(w)
    return sum_means_of_squares(
        [pderiv(omega[i], j) for i in range(3) for j in range(3)]
    )


def laplacian_norm_sq(w: list[Poly]) -> F:
    return sum_means_of_squares([plap(w[i]) for i in range(3)])


def check_spatial_identities(w: list[Poly]) -> None:
    assert divergence(w) == {}
    omega = curl(w)
    stretch = vorticity_stretching(w)
    strain_stretch = strain_stretching(w)
    nonlinear = gradient_nonlinear(w)
    strain_cube = trace_strain_cube(w)

    # The antisymmetric part of grad W cancels pointwise in omega_i omega_j d_j W_i.
    assert stretch == strain_stretch
    # The gradient and vorticity contractions agree after spatial integration.
    assert pmean(nonlinear) == -pmean(stretch)
    # Integrated Betchov identity: N = (4/3) integral tr(S^3).
    assert pmean(nonlinear) == F(4, 3) * pmean(strain_cube)

    assert pmean(stretch) == F(-1, 4)
    assert pmean(nonlinear) == F(1, 4)
    assert pmean(strain_cube) == F(3, 16)

    assert sum_means_of_squares(omega) == gradient_norm_sq(w) == F(5, 2)
    assert vorticity_gradient_norm_sq(w) == laplacian_norm_sq(w) == F(7, 2)


def check_orthogonal_covariance(w: list[Poly], q: Matrix) -> None:
    check_orthogonal_isometry(q)
    omega = curl(w)
    strain = strain_matrix(w)
    rotated = vector_transform(w, q)
    rotated_omega = curl(rotated)
    rotated_strain = strain_matrix(rotated)

    assert divergence(rotated) == {}
    # Vorticity is an axial vector: reflections contribute det(Q) = -1.
    assert rotated_omega == [
        pscale(value, F(determinant(q)))
        for value in vector_transform(omega, q)
    ]
    assert rotated_strain == matrix_transform(strain, q)
    assert convection(rotated) == vector_transform(convection(w), q)
    assert [plap(value) for value in rotated] == vector_transform(
        [plap(value) for value in w], q
    )

    # Every scalar integral used by the profile enstrophy identity is invariant.
    assert pmean(vorticity_stretching(rotated)) == pmean(vorticity_stretching(w))
    assert pmean(gradient_nonlinear(rotated)) == pmean(gradient_nonlinear(w))
    assert pmean(trace_strain_cube(rotated)) == pmean(trace_strain_cube(w))
    assert sum_means_of_squares(rotated_omega) == sum_means_of_squares(omega)
    assert gradient_norm_sq(rotated) == gradient_norm_sq(w)
    assert vorticity_gradient_norm_sq(rotated) == vorticity_gradient_norm_sq(w)
    assert laplacian_norm_sq(rotated) == laplacian_norm_sq(w)
def main() -> None:
    # A 2D3C field is still a genuine three-component divergence-free field.
    # It is chosen to have nonzero integrated stretching, so sign errors show.
    w = [
        sin_mode((0, 1, 0)),
        sin_mode((1, 0, 0)),
        padd(sin_mode((0, 1, 0)), sin_mode((1, 1, 0))),
    ]
    check_spatial_identities(w)

    # Signed permutation matrices test two proper quarter-turns and a
    # reflection. The reflection checks the axial-vector determinant sign.
    qz: Matrix = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    qx: Matrix = ((1, 0, 0), (0, 0, -1), (0, 1, 0))
    reflection: Matrix = ((-1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert determinant(qz) == determinant(qx) == 1
    assert determinant(reflection) == -1
    check_orthogonal_covariance(w, qz)
    check_orthogonal_covariance(w, qx)
    check_orthogonal_covariance(w, reflection)

    print("mean vortex stretching:", pmean(vorticity_stretching(w)))
    print("mean gradient nonlinear term:", pmean(gradient_nonlinear(w)))
    print("mean strain cubic:", pmean(trace_strain_cube(w)))
    print("mean |omega|^2 = mean |grad W|^2:", sum_means_of_squares(curl(w)))
    print("mean |grad omega|^2 = mean |Delta W|^2:",
          vorticity_gradient_norm_sq(w))
    print("PASS: exact Fourier identities and O(3) covariance, including reflection sign")


if __name__ == "__main__":
    main()
