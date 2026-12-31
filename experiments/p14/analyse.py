# SPDX-License-Identifier: Apache-2.0
"""Offline bounded-world counts. Run from the workspace root with Python 3."""
import json
from fractions import Fraction
from itertools import product, zip_longest
from pathlib import Path


ROOT = DATA = Path(__file__).resolve().parent
TAXES = ("added20", "included20", "parallel10")
PRICES = tuple(product(TAXES, TAXES, ("discount", "ignore"), ("line", "header")))
FACTORIES = tuple(product(
    ("deferred", "immediate"),
    ("actual", "planned"),
    ("recorded", "zero"),
    ("accumulated", "capped"),
    ("split", "single"),
))


def quote(policy, lines):
    a, b, discount, rounding = policy
    net = tax = 0
    added = Fraction(0)
    for sku, qty, unit, pct in lines:
        mode = {"A": a, "B": b}[sku]
        amount = Fraction(qty * unit * (100 - pct if discount == "discount" else 100), 100)
        if amount.denominator != 1:
            raise ValueError("Expected whole cents after discount")
        if mode == "included20":
            base = round(amount * 5 / 6)
            net += base
            tax += int(amount) - base
        else:
            net += int(amount)
            components = 2 if mode == "parallel10" else 1
            component = amount / (5 * components)
            if rounding == "line":
                tax += components * round(component)
            else:
                added += components * component
    tax += round(added)
    return [net, tax, net + tax]


def factory(policy, q, p, rate, first):
    depletion, detail, output, total, moves = policy
    return [
        first if depletion == "immediate" else 0,
        first if detail == "actual" else p * rate,
        p if output == "recorded" else 0,
        first + (q - p) * rate if total == "accumulated" else q * rate,
        1 + int(moves == "split" and first > p * rate),
        q,
    ]


def matches_read(policy, tag):
    # Normal usage equals the plan, so it cannot distinguish either usage rule.
    # The second window assumes the aggregate survives closing unchanged.
    depletion, detail, output, total, moves = policy
    if tag in ("N1", "E1"):
        return (depletion == "deferred" and output == "recorded"
                and (tag == "N1" or detail == "actual"))
    if tag in ("N2", "E2"):
        return depletion == "deferred" and (tag == "N2" or total == "accumulated")
    if tag == "N3":
        return True
    if tag == "E3":
        return total == "accumulated" and moves == "split"
    raise ValueError(f"Unknown factory window {tag!r}")


def summarize(cost, worlds, expected):
    # Check joint agreement. The key never participates in world selection.
    fixed = None
    labels = []
    agrees = False
    for label, prediction in worlds:
        labels.append(label)
        agrees |= prediction == expected
        if fixed is None:
            fixed = prediction.copy()
        else:
            for i, value in enumerate(prediction):
                if value != fixed[i]:
                    fixed[i] = None
    return dict(cost=cost, remaining=len(labels), fixed=fixed or [None] * len(expected),
                worlds=labels, disagreement=not agrees)


def price_counts(evidence, key):
    expected = [doc["header"] for side in "XY" for doc in key[side]]
    predictions = {
        side: {policy: [quote(policy, doc["lines"]) for doc in key[side]]
               for policy in PRICES}
        for side in "XY"
    }
    surviving = dict.fromkeys("XY", PRICES)
    if not all(evidence[s] and evidence[s][0] is not None for s in "XY"):
        raise ValueError("Missing common price calibration")
    cost = 0
    for stage, pair in enumerate(zip_longest(evidence["X"], evidence["Y"])):
        for side, doc in zip("XY", pair):
            if doc is None:
                continue
            cost += 3 if stage else 1
            surviving[side] = [policy for policy in surviving[side]
                               if quote(policy, doc["lines"]) == doc["header"]]
        worlds = (
            ("X=" + "/".join(x) + ",Y=" + "/".join(y),
             predictions["X"][x] + predictions["Y"][y])
            for x, y in product(surviving["X"], surviving["Y"])
        )
        yield summarize(cost, worlds, expected)


def factory_counts(evidence, key):
    cases = key["factory"]
    expected = [value for *_, actual in cases for value in actual]
    # All policies agree with the common normal close summary.
    surviving = FACTORIES
    for cost, tag in enumerate([None] + evidence["reads"], start=1):
        if cost > 1:
            surviving = [policy for policy in surviving if matches_read(policy, tag)]
        worlds = (
            ("/".join(policy), [value for q, p, rate, first, _ in cases
                                for value in factory(policy, q, p, rate, first)])
            for policy in surviving
        )
        yield summarize(cost, worlds, expected)


def main():
    evidence = json.loads((DATA / "evidence.json").read_text(encoding="utf-8-sig"))
    key = json.loads((DATA / "key.json").read_text(encoding="utf-8-sig"))
    counters = {"price": price_counts, "factory": factory_counts}
    counts = {identifier: list(counters[record["domain"]](record, key))
              for identifier, record in evidence.items()}
    print(json.dumps(counts,sort_keys=True))


if __name__ == "__main__":
    main()
