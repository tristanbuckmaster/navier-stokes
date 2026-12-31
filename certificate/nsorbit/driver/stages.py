




from __future__ import annotations

import importlib
from typing import NamedTuple


class Stage(NamedTuple):
    name: str
    reads: tuple[str, ...]
    cards: int | str
    units: str
    run: str
    merge: str | None = None
    fma_products: bool = False
    env: str = "plain"
    monitor: tuple[str, ...] = ()
    deterministic: bool = False
    may_have_no_units: bool = False
    per_card: int = 1


def target(spec: str):
    module, _, name = spec.partition(":")
    return getattr(importlib.import_module(module), name)


def _s(name, reads, cards, module, merge=True, fma=False, env="plain", monitor=(), deterministic=False):
    return Stage(name, tuple(reads), cards, module + ":units", module + ":run",
                 module + ":merge" if merge else None, fma, env, tuple(monitor), deterministic)


STAGES = (
    _s("data_hash", (), 0, "nsorbit.driver.data_hash"),
    _s("arithmetic", ("data_hash",), 1, "nsorbit.driver.arithmetic"),
    _s("format", ("arithmetic",), 0, "nsorbit.data.format"),
    _s("data_checks", ("format",), 0, "nsorbit.data.checks_stage"),
    _s("cell_suprema", ("data_checks",), "all", "nsorbit.cells.suprema_stage", env="count", deterministic=True),
    _s("bounds_second_model", ("format",), 1, "nsorbit.bounds.stage", env="count"),
    _s("weights", ("cell_suprema", "bounds_second_model"), 0, "nsorbit.weights.stage", env="count",
       monitor=("nsorbit.weights", "nsorbit.bounds", "nsorbit.cells")),
    _s("holds", ("format",), 1, "nsorbit.holds.stage", env="count"),
    _s("cell_models", ("bounds_second_model", "holds"), 1, "nsorbit.models.stage", env="count"),
    _s("input_checks", ("cell_models",), 0, "nsorbit.count.models_check", env="count"),
    _s("plane_patches", (), 0, "nsorbit.plane.patches_stage", env="count"),
    _s("leaves", ("data_hash", "cell_suprema", "input_checks"), "all", "nsorbit.count.leaf_stage", env="count", deterministic=True),
    Stage("tree_parts", ("leaves",), 1, "nsorbit.count.tree_stage:part_units", "nsorbit.count.tree_stage:part_run",
          "nsorbit.count.tree_stage:part_merge", False, "count", may_have_no_units=True),
    _s("trees", ("leaves", "tree_parts"), 1, "nsorbit.count.tree_stage", env="count"),
    _s("global_leaf", ("trees", "cell_suprema"), 0, "nsorbit.count.global_stage", env="count", deterministic=True),
    _s("exterior", ("cell_suprema", "weights", "global_leaf", "bounds_second_model"), 0, "nsorbit.exterior.stage",
       env="count", monitor=("nsorbit.weights", "nsorbit.bounds", "nsorbit.cells", "nsorbit.exterior", "nsorbit.plane")),
    _s("assembly", ("trees", "global_leaf", "exterior", "plane_patches", "weights", "cell_suprema"), "all",
       "nsorbit.count.assembly", env="count"),
    _s("count", ("assembly", "global_leaf", "trees", "weights", "exterior", "plane_patches", "cell_suprema"), 0,
       "nsorbit.count.count", env="count"),
    _s("selftest", ("format", "cell_suprema", "input_checks", "leaves", "trees", "global_leaf", "exterior",
                    "plane_patches", "weights", "assembly", "count"), 1, "nsorbit.checks.selftest_stage",
       env="count", deterministic=True),
    _s("conformity", ("format", "cell_suprema"), 0, "nsorbit.count.conformity", env="count"),
    _s("geometries", ("format",), 1, "nsorbit.count.geometry_stage", env="count"),
    _s("front_check", ("trees", "tree_parts"), 0, "nsorbit.checks.fronts_stage", env="count"),
    _s("free_count", ("format",), 0, "nsorbit.checks.free_count_stage", env="count"),
    _s("mode_rule", ("format",), 0, "nsorbit.checks.mode_rule_stage", env="count"),
    _s("underflow", ("cell_suprema",), 0, "nsorbit.checks.underflow_stage", env="count"),
    _s("defect", ("format",), 1, "nsorbit.defect.defect", fma=True),
    _s("second_model", ("format",), 1, "nsorbit.adjoint.second_model_stage", fma=True),
    _s("defect_projected", ("format",), 1, "nsorbit.defect.projected_stage", fma=True),
    _s("reader_check", ("format",), 0, "nsorbit.defect.reader_check"),
    _s("adjoint", ("format", "defect"), "all", "nsorbit.adjoint.adjoint_stage", fma=True),
    _s("norms", ("format",), "all", "nsorbit.adjoint.norms_stage", fma=True),
    _s("ranges", ("defect", "second_model", "adjoint", "norms"), 1, "nsorbit.defect.ranges"),
    _s("final", ("format", "count", "conformity", "geometries", "front_check", "free_count", "mode_rule", "underflow", "input_checks", "weights", "exterior", "plane_patches", "holds",
                 "cell_models", "bounds_second_model", "defect", "second_model", "defect_projected",
                 "reader_check", "adjoint", "norms", "ranges", "arithmetic", "data_checks", "selftest",
                 "data_hash"), 0, "nsorbit.final"),
    _s("clauses", ("format", "count", "conformity", "geometries", "front_check", "free_count", "mode_rule", "underflow",
                   "input_checks", "weights", "exterior", "plane_patches", "holds", "cell_models", "bounds_second_model",
                   "defect", "second_model", "defect_projected", "reader_check", "adjoint", "norms", "ranges", "final",
                   "cell_suprema", "global_leaf", "arithmetic", "data_checks", "selftest", "data_hash"), 0,
       "nsorbit.checks.clauses",
       env="count",
       monitor=("nsorbit.weights", "nsorbit.bounds", "nsorbit.cells", "nsorbit.exterior")),
    _s("side_conditions", ("format", "count", "conformity", "geometries", "front_check", "free_count", "mode_rule",
                           "underflow", "input_checks", "weights", "exterior", "plane_patches", "holds", "cell_models",
                           "bounds_second_model", "defect", "second_model", "defect_projected", "reader_check",
                           "adjoint", "norms", "ranges", "final", "cell_suprema", "assembly", "trees", "arithmetic",
                           "data_checks", "global_leaf", "selftest", "data_hash", "clauses"), 0,
       "nsorbit.checks.side_conditions", env="count"),
)

BY_NAME = {s.name: s for s in STAGES}


def readers(name: str) -> list[str]:

    return [s.name for s in STAGES if name in s.reads]
