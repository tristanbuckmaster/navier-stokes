"""Optional independent review oracle; SymPy is not a production dependency.

Derive cell integrals symbolically, then use principal minors and augmented
rank instead of the implementation's tridiagonal elimination.
"""
import itertools
import sympy as s

if __package__:
    from . import signed_picone_escape as receiver
else:
    import signed_picone_escape as receiver


def main():
    x = s.symbols("x0:2")
    t = s.symbols("t")
    checked = 0
    for sources in itertools.product((-6, 0, 6, 12), repeat=3):
        values = [s.Integer(1), x[0], x[1], s.Integer(0)]
        objective = 0
        for i, source in enumerate(sources):
            phi = values[i] + t * (values[i + 1] - values[i])
            objective += s.integrate(s.diff(phi, t)**2 - source * phi**2, (t, 0, 1))
        matrix = s.hessian(objective, x) / 2
        linear = s.Matrix([s.diff(objective, z).subs(dict.fromkeys(x, 0)) / 2 for z in x])
        psd = matrix[0, 0] >= 0 and matrix[1, 1] >= 0 and matrix.det() >= 0
        bounded = bool(psd and matrix.rank() == matrix.row_join(linear).rank())
        analysis = receiver.analyze_mesh([0, 1, 2, 3], [1, 1, 1], sources)
        if (analysis.kind == "finite_minimum") != bounded:
            raise RuntimeError(("classification mismatch", sources))
        receipt = receiver.construct_witness([0, 1, 2, 3], [1, 1, 1], sources, -100)
        exact = objective.subs({x[0]: s.Rational(receipt.values[1]),
                                x[1]: s.Rational(receipt.values[2])})
        if exact != s.Rational(receipt.cost):
            raise RuntimeError(("cost mismatch", sources))
        if not bounded and receipt.cost >= -100:
            raise RuntimeError(("missed escape", sources))
        checked += 1
    print("Independent symbolic integral / principal-minor / augmented-rank audit:",
          checked, "cases passed")


if __name__ == "__main__":
    main()
