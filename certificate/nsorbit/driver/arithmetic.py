





from __future__ import annotations

from ..data import require


def units(ctx) -> list[str]:
    return [f"card_{i}" for i in range(len(ctx.cards))]


def run(ctx, unit: str) -> None:
    from ..arith import float_checks
    from .worker import _memory_errors
    require(len(ctx.cards) == 1, f"arithmetic: the unit {unit} runs on one card")
    float_checks.host()
    float_checks.card(0)
    state = _memory_errors(ctx.cards)
    require(len(state) == 1 and state[0][0] == "Enabled" and state[0][1] == "0",
            f"arithmetic: card {ctx.cards[0]} corrects memory errors and has had no uncorrected error")
    ctx.store.put("arithmetic", summary={"unit": unit, "card": ctx.cards[0], "host": True, "card_tests": True,
                                         "memory": list(state[0]), "passed": True})


def merge(ctx) -> dict:
    plan = ctx.store.plan("arithmetic")
    expected, cards = plan["units"], plan["cards"]
    require(len(expected) > 0 and len(expected) == len(cards), "arithmetic: one unit for every card of the run")
    results = {}
    for unit in expected:
        require(ctx.store.unit_done("arithmetic", unit), f"arithmetic: the unit {unit} is complete")
        _, r = ctx.store.get("arithmetic", unit, "arithmetic")
        require(r is not None and r.get("unit") == unit and r.get("passed") is True and r.get("host") is True
                and r.get("card_tests") is True, f"arithmetic: the tests of the unit {unit} passed")
        results[unit] = r
    tested = sorted(r["card"] for r in results.values())
    require(tested == sorted(cards), "arithmetic: every card of the run was tested, each by one unit")
    return {"units": expected, "cards": tested, "results": results, "passed": True}
