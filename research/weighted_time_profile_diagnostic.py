#!/usr/bin/env python3
"""Exact-rational audit of enstrophy-weighted profile threshold data.

Input CSV columns: B,A,D,H and optional dt. Values are exact rational strings.
This checks sampled/quadrature data only; it does not certify continuous space-time
integrals, spatial tails, or the global strain cap.
"""
from __future__ import annotations

import argparse
import csv
import json
from fractions import Fraction as F
from pathlib import Path
from typing import Iterable


def weighted_profile_diagnostic(
    samples: Iterable[dict[str, F]],
    nu: F,
    threshold: F,
    strain_cap: F,
    weight_power: int = 0,
) -> dict[str, F | bool | int]:
    """Evaluate the weighted necessary inequality on supplied time samples."""
    if nu <= 0:
        raise ValueError("nu must be positive")
    if strain_cap <= threshold:
        raise ValueError("strain_cap must exceed threshold")
    if type(weight_power) is not int:
        raise ValueError("weight_power must be an integer")

    mass = weighted_A = weighted_D = weighted_H = F(0)
    count = 0
    for sample in samples:
        B = F(sample["B"])
        A = F(sample["A"])
        D = F(sample["D"])
        H = F(sample["H"])
        dt = F(sample.get("dt", F(1)))
        if B <= 0 or A < 0 or D < 0 or H < 0 or dt <= 0:
            raise ValueError("require B, dt > 0 and A, D, H >= 0")
        wdt = dt * B ** (-weight_power)
        mass += wdt * B
        weighted_A += wdt * A
        weighted_D += wdt * D
        weighted_H += wdt * H
        count += 1

    if count == 0 or mass <= 0:
        raise ValueError("at least one sample with positive weighted mass is required")

    rhs = nu * weighted_A + (F(1, 4) - threshold) * mass + weighted_D
    lhs = (strain_cap - threshold) * weighted_H
    return {
        "samples": count,
        "weighted_mass": mass,
        "weighted_A": weighted_A,
        "weighted_D": weighted_D,
        "weighted_superlevel_mass": weighted_H,
        "lhs": lhs,
        "rhs": rhs,
        "residual": lhs - rhs,
        "weighted_superlevel_fraction": weighted_H / mass,
        "required_fraction": rhs / ((strain_cap - threshold) * mass),
        "sampled_inequality_holds": lhs >= rhs,
    }


def read_csv(path: Path) -> list[dict[str, F]]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        required = {"B", "A", "D", "H"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("CSV must contain columns B,A,D,H and optional dt")
        return [
            {key: F(value) for key, value in row.items() if key and value not in (None, "")}
            for row in reader
        ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--nu", type=F, required=True)
    parser.add_argument("--threshold", type=F, default=F(1, 4))
    parser.add_argument("--strain-cap", type=F, required=True)
    parser.add_argument("--weight-power", type=int, default=0,
                        help="integer q for w(B)=B**(-q); default 0 is unweighted")
    args = parser.parse_args()
    result = weighted_profile_diagnostic(
        read_csv(args.csv), args.nu, args.threshold, args.strain_cap, args.weight_power
    )
    print(json.dumps(
        {key: str(value) if isinstance(value, F) else value for key, value in result.items()},
        indent=2,
    ))
    if not result["sampled_inequality_holds"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
