














from __future__ import annotations

import ast
import hashlib
import json
import os

from .store import file_checksum

PACKAGE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGE = os.path.basename(PACKAGE_DIR)
LEFT_OUT = {"driver/stages.py", "driver/run.py", "__main__.py"}
MONITORS = {"arith/range_monitor_numpy.py", "arith/range_monitor_torch.py"}
EXECUTION = ["driver.worker", "driver.store"]


def _file_of(module: str) -> str | None:

    parts = module.split(".")
    if parts[0] != PACKAGE:
        return None
    path = os.path.join(PACKAGE_DIR, *parts[1:])
    if os.path.isfile(os.path.join(path, "__init__.py")):
        return os.path.join(path, "__init__.py")
    if os.path.isfile(path + ".py"):
        return path + ".py"
    return None


def _module_of(path: str) -> str:
    rel = os.path.relpath(path, PACKAGE_DIR)[:-3].split(os.sep)
    if rel[-1] == "__init__":
        rel = rel[:-1]
    return ".".join([PACKAGE] + rel)


def _imported(path: str) -> tuple[set[str], bool]:


    tree = ast.parse(open(path, encoding="utf-8").read(), path)
    module = _module_of(path)
    here = module.split(".") if path.endswith("__init__.py") else module.split(".")[:-1]
    names, dynamic = set(), False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
            dynamic |= any(a.name == "importlib" or a.name.startswith("importlib.") for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = ".".join(here[:len(here) - node.level + 1] + ([node.module] if node.module else [])) \
                if node.level else node.module
            names.add(base)
            names.update(base + "." + a.name for a in node.names)
            dynamic |= base == "importlib" or base.startswith("importlib.")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            dynamic |= node.func.id in ("__import__", "exec", "eval")
    return names, dynamic


def _closure(start: list[str]) -> tuple[set[str], set[str]]:

    files, dynamic, todo = set(), set(), list(start)
    while todo:
        name = todo.pop()
        parts = name.split(".")
        for i in range(1, len(parts) + 1):
            path = _file_of(".".join(parts[:i]))
            if path is None or path in files:
                continue
            files.add(path)
            names, dyn = _imported(path)
            if dyn:
                dynamic.add(path)
            todo.extend(names)
    return files, dynamic


def _all_files() -> list[str]:
    out = []
    for d, subdirs, names in os.walk(PACKAGE_DIR):
        subdirs[:] = sorted(x for x in subdirs if x != "__pycache__")
        out += [os.path.join(d, n) for n in sorted(names) if not n.endswith(".pyc")]
    return out


def stage_code(stage) -> dict:

    start = [spec.partition(":")[0] for spec in (stage.units, stage.run, stage.merge) if spec]
    start += [PACKAGE + "." + m for m in EXECUTION]
    if stage.fma_products:
        start.append(PACKAGE + ".arith.fma_products")
    if stage.monitor:
        start.append(PACKAGE + ".arith.range_monitor_numpy")
    files, dynamic = _closure(start)
    for package in stage.monitor:
        root = os.path.join(PACKAGE_DIR, *package.split(".")[1:])
        files |= {p for p in _all_files() if p.startswith(root + os.sep) and p.endswith(".py")}
    rel = lambda p: os.path.relpath(p, PACKAGE_DIR)
    dynamic = {p for p in dynamic if rel(p) not in MONITORS | LEFT_OUT}
    everything = _all_files()
    if dynamic:
        files = set(everything)
    files |= {p for p in everything if not p.endswith(".py")}
    files = {p for p in files if rel(p) not in LEFT_OUT}
    listed = sorted(os.path.join(PACKAGE, rel(p)) for p in files)
    lines = "stage " + json.dumps(stage._asdict(), sort_keys=True) + "\n"
    lines += "".join(f"{file_checksum(os.path.join(os.path.dirname(PACKAGE_DIR), p))}  {p}\n" for p in listed)
    return {"sha256": hashlib.sha256(lines.encode()).hexdigest(), "files": listed,
            "whole_package": sorted(os.path.join(PACKAGE, rel(p)) for p in dynamic)}
