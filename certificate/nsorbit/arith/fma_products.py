








import ctypes

import torch

from .build import compile_source, kernel_text
from .checks import require

BLOCKS_WANTED = 528
MIN_PIECE = 256
PIECE_UNIT = 16
MAX_GRID_Y = 65535

REFUSED = (
    "addbmm", "addbmm_", "addbmm.out",
    "addmm", "addmm_", "addmm.out",
    "_addmm_activation", "_addmm_activation.out",
    "addmv", "addmv_", "addmv.out",
    "baddbmm", "baddbmm_", "baddbmm.out",
    "cholesky", "cholesky_inverse", "_cholesky_solve_helper",
    "_fft_c2c", "_fft_c2r", "_fft_r2c",
    "geqrf", "ormqr", "_int_mm", "_scaled_mm",
    "linalg_cholesky_ex", "_linalg_det", "linalg_eig", "_linalg_eigh",
    "linalg_householder_product", "linalg_inv_ex",
    "linalg_ldl_factor_ex", "linalg_ldl_solve", "linalg_lstsq",
    "linalg_lu", "linalg_lu_factor_ex", "linalg_lu_solve",
    "linalg_matrix_exp", "linalg_qr", "_linalg_slogdet", "_linalg_solve_ex",
    "linalg_solve_triangular", "_linalg_svd", "triangular_solve",
    "vdot", "vdot.out",
)

_state = {}


def _ceil_div(a, b):
    return -((-a) // b)


def split_of_inner(batch, rows, cols, inner, is_complex):





    sub = 8 if (not is_complex and rows > 64 and cols > 64) else 4
    side = PIECE_UNIT * sub
    tiles = _ceil_div(rows, side) * _ceil_div(cols, side)
    require(tiles < 2 ** 31, "number of tiles of a product fits the grid")
    pieces = max(1, min(_ceil_div(BLOCKS_WANTED, tiles * batch), inner // MIN_PIECE))
    if pieces == 1:
        return sub, 1, inner
    piece_len = _ceil_div(inner, PIECE_UNIT * pieces) * PIECE_UNIT
    return sub, _ceil_div(inner, piece_len), piece_len


def _library():
    entry = _state.get("entry")
    if entry is None:
        lib = compile_source(kernel_text("fma_product.cu"))
        entry = lib.fma_product
        entry.argtypes = (
            [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
            + [ctypes.c_void_p] * 4
            + [ctypes.c_longlong] * 12
        )
        entry.restype = ctypes.c_int
        _state["lib"] = lib
        _state["entry"] = entry
    return entry


def batched_product(a, b):

    require(
        a.dim() == 3 and b.dim() == 3
        and b.shape[0] == a.shape[0] and b.shape[1] == a.shape[2],
        "operands of a product have shapes (n, M, K) and (n, K, N)",
    )
    require(
        a.dtype in (torch.float64, torch.complex128)
        and b.dtype == a.dtype and b.device == a.device,
        "operands of a product: both float64 or both complex128, on one card",
    )
    a = a.resolve_conj().resolve_neg()
    b = b.resolve_conj().resolve_neg()
    n, M, K = a.shape
    N = b.shape[2]
    out = torch.empty((n, M, N), dtype=a.dtype, device=a.device)
    if out.numel() == 0:
        return out
    if K == 0:
        return out.zero_()
    is_complex = a.dtype == torch.complex128
    sub, pieces, piece_len = split_of_inner(n, M, N, K, is_complex)
    entry = _library()
    stream = torch.cuda.current_stream(a.device).cuda_stream
    step = MAX_GRID_Y // pieces
    for b0 in range(0, n, step):
        c = min(n - b0, step)
        x = a[b0:b0 + c]
        y = b[b0:b0 + c]
        z = out[b0:b0 + c]
        if pieces > 1:
            partial = torch.empty((pieces, c, M, N), dtype=a.dtype, device=a.device)
        else:
            partial = z
        status = entry(
            stream, 1 if is_complex else 0, sub,
            x.data_ptr(), y.data_ptr(), partial.data_ptr(), z.data_ptr(),
            c, M, N, K,
            *x.stride(), *y.stride(),
            pieces, piece_len,
        )
        require(status == 0, "launch of the product kernel")
    return out


def product(a, b):

    return batched_product(a.unsqueeze(0), b.unsqueeze(0))[0]


def matrix_vector(a, v):

    return product(a, v.unsqueeze(1))[:, 0]


def inner_product(v, w):

    return product(v.unsqueeze(0), w.unsqueeze(1))[0, 0]


def _into(f):
    def with_out(a, b, *, out):
        value = f(a, b)
        out.resize_(value.shape)
        out.copy_(value)
        return out
    return with_out


def _refusal(name):
    def refuse(*args, **kwargs):
        raise RuntimeError(
            f"operator {name} is not admitted: products are chains of fused multiply-adds"
        )
    return refuse


def install():


    if "library" in _state:
        return
    library = torch.library.Library("aten", "IMPL")
    routes = {
        "mm": product,
        "bmm": batched_product,
        "mv": matrix_vector,
        "dot": inner_product,
    }
    for name, f in routes.items():
        library.impl(name, f, "CUDA")
        library.impl(name + ".out", _into(f), "CUDA")
    for name in REFUSED:
        library.impl(name, _refusal(name), "CUDA")
    _state["library"] = library


def known_answer_fp64():



    q = 2 ** 26 - 1
    a = torch.full((64, 2), float(q), dtype=torch.float64, device="cuda")
    z = torch.complex(a, a - 2)
    y = (z @ z.transpose(0, 1).conj().resolve_conj())[0, 0]
    require(
        float(y.real) == 2 * (q ** 2 + (q - 2) ** 2) and float(y.imag) == 0,
        "complex float64 product exact on small integers",
    )
