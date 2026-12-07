# NS-11-SIGNED-DIR: exact witnesses from nonpositive Picone pivots

Date: 2026-12-07 UTC.
Canonical repository: `MatthewUtzig/navier-stokes`.
Dependency: merged signed Picone receiver, commit
`10e59b0243f6c1e54509aa3feed940b26783f0b9` (PR #1519).
Evidence: R1 finite-dimensional algebra and conditional scalar receiver;
exact-rational regression tests. No PDE source envelope is supplied.

## Purpose and dependency boundary

The [signed Picone receiver](NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md)
requires positive exact LDL pivots before returning a convex P1 minimum.
That refusal is necessary: a nonpositive pivot does not justify solving
stationarity and labelling the answer a minimum. It can nevertheless contain
useful information. A negative quadratic direction, or a null direction with
a nonzero boundary linear term, gives explicit P1 witnesses with arbitrarily
low energy.

This module extracts and checks those witnesses. It neither changes the
existing optimizer nor treats its rejection as a blow-up certificate. The
underlying `signed_picone.py` reference checker is pinned by SHA-256
`9d5a265fadc118040d8de56cff612292956d55ddde2ad0006538476e67653f66`.
Every returned witness is evaluated again by that checker.

## 1. Exact finite-dimensional statement

Use the dependency's positive rational cell coefficients, signed rational
source lower bounds, and strictly increasing rational mesh. The endpoint
values are fixed at 1 and 0. Let the interior nodal vector be
\(x\in\mathbb Q^{N-1}\). The P1 upper witness cost is
\[
J(x)=c_0+2b^Tx+x^TAx,
\tag{1}
\]
where \(A\) is the symmetric tridiagonal interior matrix, \(c_0\) is the
cost of zero interior values, and \(b\) has support only at the first
interior node because the terminal endpoint is zero.

For a rational direction \(z\), put
\[
q=z^TAz,\qquad \beta=b^Tz.
\]
For every rational initial lower bound \(m_*\), either of the conditions
\[
q<0,\qquad\text{or}\qquad q=0\text{ and }\beta\ne0
\tag{2}
\]
allows an explicitly computed integer \(\lambda\) such that
\[
J(\lambda z)<m_*.
\tag{3}
\]
If the same-trajectory scalar hypotheses and directed coefficient/source
envelopes of the dependency are independently established, (3) contradicts
finite scalar continuation. The algebraic construction itself establishes
none of those PDE hypotheses.

### Integer scaling and strictness

Set \(G=\max(c_0-m_*,0)\). If \(q<0\), choose
\[
L=\left\lfloor\sqrt{\left\lfloor G/(-q)\right\rfloor}\right\rfloor+1.
\]
Then \(L^2>G/(-q)\). Choose \(\lambda=-L\) if \(\beta>0\), and
\(\lambda=L\) otherwise. The linear term is nonpositive, so
\[
J(\lambda z)\le c_0-(-q)L^2<m_*.
\]
The implementation uses integer `isqrt`, with no floating square root or
rounding decision.

If \(q=0\) and \(\beta\ne0\), use
\[
L=\left\lfloor G/(2|\beta|)\right\rfloor+1,
\]
with the same sign convention. Then
\(J(\lambda z)=c_0-2|\beta|L<m_*\).
These choices work for positive, zero, and negative \(m_*\), including exact
integer-square boundaries and arbitrarily large rational magnitudes.

## 2. Extracting directions without dividing by a zero pivot

Split \(A\) into exact independent tridiagonal blocks at zero off-diagonal
entries. Within a block, run scalar LDL elimination only while the previous
pivots are positive. At the first nonpositive pivot \(d_j\), construct the
prefix vector \(z\) by solving \(L^Tz=e_j\) backwards, with \(z_j=1\)
and zero entries outside the prefix. Exact factorization gives
\[
z^TAz=d_j.
\tag{4}
\]

**Negative pivot.** If \(d_j<0\), (4) supplies the first case of (2).

**Zero pivot with a nonzero next coupling.** Suppose \(d_j=0\) and the
block continues. Let \(\rho=A_{j,j+1}\ne0\), and
\(\alpha=A_{j+1,j+1}\). The prefix vector is null on the prefix block,
and its cross pairing with \(e_{j+1}\) is \(\rho\). Define
\[
D=|\alpha|+|\rho|>0,\qquad
\varepsilon=-\rho/D,\qquad y=z+\varepsilon e_{j+1}.
\]
Then
\[
y^TAy=2\varepsilon\rho+\varepsilon^2\alpha
=\frac{\rho^2(\alpha-2D)}{D^2}<0.
\tag{5}
\]
This produces a negative direction without attempting to divide by the zero
pivot. The sign of the next diagonal is unrestricted.

**Zero final pivot of a block.** The prefix is the whole block and its
vector is an exact null vector of \(A\). If \(b^Tz\ne0\), use the linear
escape in (2). If \(b^Tz=0\), the null direction is neutral. Continue to
the next independent block instead of incorrectly declaring the full matrix
harmless. A later block may still provide a negative direction.

If all scanned blocks have positive pivots, the interior matrix is positive
definite. If only neutral final zero pivots occur, it is positive semidefinite
and the boundary linear form vanishes on its nullspace. These are precise
finite-dimensional descriptions. They are not conclusions about existence
or regularity of the scalar solution or the PDE.

## 3. Reference replay and exact controls

Before accepting a direction, the module evaluates the reference costs at
\(z\), \(-z\), and zero, and recomputes
\[
q=\tfrac12[J(z)+J(-z)]-c_0,\qquad
\beta=\tfrac14[J(z)-J(-z)].
\tag{6}
\]
It checks the required negative/null signs, constructs the scaled witness,
and calls `check_witness` on its complete nodal values. An inconsistent sign
or a nonpositive final margin raises an error. No classification label can
replace the exact witness check.

Three scalar fixtures illustrate the distinct mechanisms. The initial
lower bound is \(m_*=-10\) in each; these are scalar examples, not NS data.

| Mechanism | Mesh; coefficients; sources | Exact direction | Scale | Cost |
| --- | --- | --- | ---: | ---: |
| Negative pivot | \((0,1/2,1)\); \((1,1)\); \((16,16)\) | \((1)\), \(q=-4/3\) | 3 | \(-98/3\) |
| Null plus boundary term | \((0,1/2,1)\); \((1,1)\); \((12,12)\) | \((1)\), \(q=0,\beta=-3\) | 2 | \(-12\) |
| Null plus next coupling | \((0,1,2,3)\); \((1,1,1)\); \((3,3,0)\) | \((1,3/5)\), \(q=-36/25\) | 3 | \(-549/25\) |

A neutral-block control uses mesh \((0,1,2,3)\), all coefficients 1, and
sources \((-6,6,-6)\). Then
\[
A=\begin{pmatrix}2&-2\\-2&2\end{pmatrix},\quad b=0,\quad c_0=3.
\]
The null vector \((1,1)\) does not produce an affine escape. The search
reports `semidefinite_without_affine_escape`, with no witness. Nevertheless,
if \(m_*>3\), the ordinary zero-interior witness already gives a scalar
contradiction. **Absence of an escaping direction is not absence of a useful
witness.** With no interior variables the module simply reports that fact.

The 12-test suite covers these mechanisms, a later negative pivot, a neutral
block followed by an indefinite block, precise no-direction states, invalid
inputs, large negative initial bounds, exact square boundaries, and false
PDE-proof flags. Sixty deterministic small random fixtures add reference
replay for returned witnesses; matrices reported without a direction are
independently reconstructed by energy polarization and checked through all
principal minors.

## 4. Reproduction and limitations

From the canonical repository root:

```sh
python3 -m unittest discover -s research -p 'test_ns11_signed_picone*.py' -v
```

The existing 12 receiver tests and 12 direction tests form a 24-test focused
suite. All arithmetic is rational or integer. The reference receiver's mesh
cap applies; rational bit lengths can still grow. No new native kernel,
runtime code swapping, worker dispatch, or network access is performed.

This improves explicit finite-witness construction when a convex optimizer
must stop. It does not enclose the actual Q5 pressure, swirl, viscous, or
normalizer terms; identify the correct same-solution initial observable;
prove an actual profile exists; or transfer a scalar contradiction to an
unforced finite-energy Navier–Stokes breakdown. The JSON output preserves
`same_trajectory_envelopes_verified=false` and
`navier_stokes_blowup_proved=false`.
