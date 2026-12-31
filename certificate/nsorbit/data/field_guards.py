






import numpy as np

from ..arith.checks import require
from .read import vanishing_order_at_origin


SMOOTHNESS = {"u_r": (2, 1), "u_theta": (1, 2), "psi": (2, 2), "swirl": (1, 1), "omega": (1, 1), "pressure": (0, 0)}

DECAY = {"u_r": 1, "u_theta": 1, "psi": 1, "swirl": 1, "omega": 2, "pressure": 2}

ORIGIN = {"swirl": 2, "omega": 1}


def check_orders(field):

    for (j1, j2), scalars in field.items():
        k_nonzero = j1 + j2 != 0
        for name, group in scalars.items():
            for sc in group:
                e0, e1 = sc["e"]
                where = "key (%d, %d), scalar %s" % (j1, j2, name)
                require(min(e0, e1) >= 0 and sc["kx"] >= 0 and sc["kq"] >= 0, where + ": e0, e1, kx, kq >= 0")
                own_weight = sc["w"] == j1 - j2
                for sp, need in zip((sc["t_space"], sc["x_space"]), SMOOTHNESS[name]):
                    require(sp[0] != "hs" or sp[2] - 1 >= need, where + ": continuity C^%d of the basis" % need)
                decay = DECAY[name] + (0 if own_weight or name == "pressure" else 1)
                require(e1 >= decay, where + ": decay (1-t)^%d at infinity" % decay)
                v = vanishing_order_at_origin(sc)
                if name in ("u_r", "u_theta"):
                    require(sc["kq"] >= 2 and e0 + v >= 2, where + ": q^2 on the axis and t^2 at the origin")
                if name == "pressure" and k_nonzero:
                    require(sc["kq"] >= 1, where + ": q on the axis")
                origin = ORIGIN.get(name, int(k_nonzero) if name == "pressure" else 0)
                require(e0 + v >= origin, where + ": t^%d at the origin" % origin)
                require((j1, j2) != (0, 0) or sc["w"] == 0, where + ": the key (0, 0) has weight 0")
                require(bool(np.isfinite(sc["values"]).all()), where + ": finite coefficients")


def _interior_multiplicity(knots):
    u, c = np.unique(np.asarray(knots, float), return_counts=True)
    return int(c[1:-1].max()) if len(u) > 2 else 0


def check_cutoff_support(chi, R_m, L0):

    K, d, C = np.asarray(chi["knots"], float), int(chi["degree"]), np.asarray(chi["coefficients"], float)
    require(bool((C >= 0).all() and (C <= 1).all()) and C[0] == 0 and bool((C[-(d + 1):] == 1).all())
            and _interior_multiplicity(K) <= d - 2 and d >= 3,
            "chi_m: coefficients in [0, 1], 0 at the origin, 1 on the last span, C^2")
    require(R_m is not None, "chi_m comes with R_m")
    t_m = float(R_m) / (float(R_m) + float(L0)) * (1 - 1e-15)
    require(not bool((C[K[:len(C)] < t_m] != 0).any()), "chi_m = 0 for r < R_m")
