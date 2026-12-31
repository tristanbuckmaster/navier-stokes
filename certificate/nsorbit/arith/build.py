
import ctypes
import hashlib
import os
import subprocess

import torch

from .checks import require

KERNEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kernels')

_state = {'dir': None}
_loaded = {}
_records = {}


def nvcc_flags():


    major, minor = torch.cuda.get_device_capability()
    arch = 'sm_90a' if (major, minor) == (9, 0) else 'sm_%d%d' % (major, minor)
    return ['-O3', '-arch=' + arch, '-fmad=false', '-shared', '-Xcompiler', '-fPIC']


ENV_NAME = 'ARITH_BUILD_DIR'


def set_build_dir(path):


    os.makedirs(path, exist_ok=True)
    _state['dir'] = path
    os.environ[ENV_NAME] = path


def build_dir():
    if _state['dir'] is None and os.environ.get(ENV_NAME):
        set_build_dir(os.environ[ENV_NAME])
    require(_state['dir'] is not None, 'set_build_dir(<work folder>/build) before the first kernel is built')
    return _state['dir']


def _dir_text(directory):
    parts = []
    for name in sorted(os.listdir(directory)):
        if name.endswith(('.cu', '.cuh')):
            with open(os.path.join(directory, name)) as f:
                parts.append(name + '\n' + f.read())
    return '\n'.join(parts)


def _file_sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 24), b''):
            h.update(block)
    return h.hexdigest()


def _write_atomic(path, text):
    part = path + '.%d' % os.getpid()
    with open(part, 'w') as f:
        f.write(text)
    os.replace(part, path)


def _read_stripped(path):
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return f.read().strip()


def compile_source(source, include_dirs=()):




    dirs = [KERNEL_DIR] + [os.path.abspath(d) for d in include_dirs]
    flags = nvcc_flags()
    digest = hashlib.sha256('\n'.join([' '.join(flags), source] + [_dir_text(d) for d in dirs]).encode()).hexdigest()
    key = digest[:24]
    if key in _loaded:
        return _loaded[key]
    folder = build_dir()
    target, sha_file = os.path.join(folder, key + '.so'), os.path.join(folder, key + '.sha256')
    bytes_file = target + '.sha256'
    lib = None
    if os.path.exists(target) and _read_stripped(sha_file) == digest:
        recorded = _read_stripped(bytes_file)
        before = os.stat(target)
        loaded_sha = _file_sha256(target)
        if recorded is not None and loaded_sha == recorded:
            lib = ctypes.CDLL(target)
            after = os.stat(target)
            if (after.st_dev, after.st_ino) != (before.st_dev, before.st_ino):
                lib = None
    if lib is None:
        unique = '.%d' % os.getpid()
        cu = os.path.join(folder, key + unique + '.cu')
        with open(cu, 'w') as f:
            f.write(source)
        includes = [flag for d in dirs for flag in ('-I', d)]
        subprocess.run(['nvcc'] + flags + includes + ['-o', target + unique, cu], check=True)
        recorded = loaded_sha = _file_sha256(target + unique)
        lib = ctypes.CDLL(target + unique)
        os.replace(target + unique, target)
        os.replace(cu, os.path.join(folder, key + '.cu'))
        _write_atomic(bytes_file, recorded + '\n')
        _write_atomic(sha_file, digest + '\n')
    _records[key] = {'library': target, 'inputs_sha256': digest, 'nvcc_flags': ' '.join(flags),
                     'library_sha256': loaded_sha}
    _loaded[key] = lib
    return lib


def library_records():


    return [dict(record) for _, record in sorted(_records.items())]


def kernel_text(name):

    with open(os.path.join(KERNEL_DIR, name)) as f:
        return f.read()
