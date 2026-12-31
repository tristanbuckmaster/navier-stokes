
import ctypes
import mmap

import torch

from nsorbit.data import require

HUGE_PAGE = 2 << 20
CHUNK = 2 << 30
_regions = []


def free_huge_blocks():

    try:
        with open("/proc/buddyinfo") as f:
            lines = f.read().splitlines()
    except OSError:
        return 0
    total = 0
    for line in lines:
        counts = line.split()[4:]
        total += sum(int(n) * 2 ** (k - 9) for k, n in enumerate(counts) if k >= 9)
    return total


def pinned_host_buffer(nbytes):





    size = HUGE_PAGE * ((nbytes + HUGE_PAGE - 1) // HUGE_PAGE)
    region = mmap.mmap(-1, size + HUGE_PAGE, flags=mmap.MAP_PRIVATE | mmap.MAP_ANONYMOUS)
    base = ctypes.addressof(ctypes.c_char.from_buffer(region))
    offset = (HUGE_PAGE - base % HUGE_PAGE) % HUGE_PAGE
    region.madvise(mmap.MADV_HUGEPAGE, offset, size)
    buf = torch.frombuffer(region, dtype=torch.uint8, offset=offset, count=size)
    huge = True
    for x in range(0, size, CHUNK):
        c = min(CHUNK, size - x)
        if huge and free_huge_blocks() < c // HUGE_PAGE:

            region.madvise(mmap.MADV_NOHUGEPAGE, offset + x, size - x)
            huge = False
        step = HUGE_PAGE if huge else 4096
        buf[x:x + c:step] = 0
    status = torch.cuda.cudart().cudaHostRegister(buf.data_ptr(), size, 1)
    require(int(status) == 0, "the host buffer could not be page-locked")
    _regions.append(region)
    return buf[:nbytes]
