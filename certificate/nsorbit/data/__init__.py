
from ..arith.checks import CheckFailed, require



if __name__.split(".")[0] == "nsprofile":
    from .read_hyperdissipative import OPENED, open_data
else:
    from .read import OPENED, open_data

__all__ = ["CheckFailed", "require", "open_data", "OPENED"]
