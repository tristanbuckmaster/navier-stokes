









import numpy as np
import torch

SUMMATION_ORDER = (
    "Phi_minus", "Phi_plus", "Phi_z", "omega", "pressure",
    "Theta_minus", "Theta_plus", "Theta_z",
    "flux_r_minus", "flux_r_plus", "flux_r_z",
    "psi", "u_r", "u_theta", "swirl",
    "flux_theta_minus", "flux_theta_plus", "flux_theta_z",
)

_POSITION_IN_SUM = {field: position for position, field in enumerate(SUMMATION_ORDER)}

PRESSURE = "pressure"


def sort_name(name):






    if name not in _POSITION_IN_SUM:
        raise ValueError("no summation order for the field " + repr(name))
    return _POSITION_IN_SUM[name]


def space_tuple(sp):






    if sp is None or sp[0] == "bs":
        return ("bs", (0., 1.), 0)
    return ("hs", tuple(float(v) for v in sp[1]), int(sp[2]), int(sp[3]),
            tuple(float(v) for v in sp[4]))


class ScalarFamily:











    def __init__(self, sig, keys, n, t_order, host, ptr, active, degrees, order_one=0):
        self.sig = sig
        self.keys = keys
        self.n = n
        self.t_order = t_order
        self.order_one = order_one
        self.host = host
        self.ptr = ptr
        self.active = active
        self.degrees = degrees

        self.n_x_entities = 2 * len(sig[2][1]) - 1
        self._device_stripe = None

    @staticmethod
    def from_entry(entry):

        sig = (entry["f"], space_tuple(entry["st"]), space_tuple(entry["sx"]),
               tuple(int(v) for v in entry["e"]), tuple(int(v) for v in entry["k"]),
               int(entry["ty"]))
        host = [torch.from_numpy(np.ascontiguousarray(entry[array_name]))
                for array_name in ("K", "I", "J", "V")]
        return ScalarFamily(sig, [tuple(int(v) for v in key) for key in entry["keys"]],
                            int(entry["n"]), int(entry["order_origin"]), host,
                            np.asarray(entry["ptr"]), np.asarray(entry["act"]),
                            np.asarray(entry["deg"]), int(entry.get("order_one", 0)))

    def t_stripe(self, mu):



        if self._device_stripe is None or self._device_stripe[0] != mu:
            n = self.n_x_entities
            if self.sig[1][0] == "hs":
                first = self.ptr[2 * mu * n]
                stop = self.ptr[(2 * mu + 3) * n]
            else:
                first, stop = 0, self.n
            self._device_stripe = (mu, first,
                                   [a[first:stop].cuda(non_blocking=True) for a in self.host])
        return self._device_stripe

    def on_cell(self, mu, nu):



        _, first, on_device = self.t_stripe(mu)
        n = self.n_x_entities
        t_entities = range(2 * mu, 2 * mu + 3) if self.sig[1][0] == "hs" else [0]
        ranges = [(self.ptr[e * n + (2 * nu if n > 1 else 0)] - first,
                   self.ptr[e * n + (2 * nu + 3 if n > 1 else 1)] - first)
                  for e in t_entities]
        return [torch.cat([a[lo:hi] for (lo, hi) in ranges]) for a in on_device]


def field_on_card(data):



    families = {}
    for entry in data["families"]:
        family = ScalarFamily.from_entry(entry)
        families[family.sig] = family
    return dict(par=data["par"], families=families, form=data.get("form", "rot"),
                chi=data.get("chi"), n=sum(f.n for f in families.values()))
