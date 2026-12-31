# SPDX-License-Identifier: Apache-2.0
"""Finite offline comparison of evidence-compatible hypotheses.

Read retired evaluation data beside this script and print the analysis.
Codes identify parameter settings, including observationally equivalent ones.
"""

import json
from itertools import combinations, product
from pathlib import Path


ROOT = DATA = Path(__file__).resolve().parent
MANDATORY = {"price": ("1", "2"), "factory": ("N3",)}


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8-sig"))


def hypotheses(domain):
    if domain == "price":
        # A and B split points (0 = single), rounding scope, discount policy.
        return product(range(11), range(11), ("line", "unit", "sku", "header"),
                       ("honor", "ignore"))
    if domain == "factory":
        # Posting, partial recording, positive and negative variance, split rule.
        return product(("first", "full", "close"), ("recipe", "actual"),
                       ("offset", "keep"), ("offset", "keep"),
                       ("always", "never", "excess", "variance"))
    raise ValueError(domain)


def levy(cents, split):
    rates = (split, 20 - split) if split else (20,)
    return sum((cents * rate + 50) // 100 for rate in rates)


def price(model, lines):
    a, b, scope, discount = model
    splits = {"A": a, "B": b}
    totals = {"A": 0, "B": 0}
    tax = 0
    for sku, qty, unit, pct in lines:
        if unit < 0 or unit % 8 or pct not in (0, 25, 50) or qty < 0:
            raise ValueError("outside pricing grid")
        each = unit * (100 - pct) // 100 if discount == "honor" else unit
        line = each * qty
        totals[sku] += line
        if scope == "line":
            tax += levy(line, splits[sku])
        elif scope == "unit":
            tax += qty * levy(each, splits[sku])
    net = sum(totals.values())
    if scope == "sku":
        tax = sum(levy(value, splits[sku]) for sku, value in totals.items())
    if scope == "header":
        tax = levy(net, 0)
    return net, tax, net + tax


def factory(model, inputs):
    posting, partial, excess, shortfall, split = model
    planned, first, feet = inputs
    delta = feet - 3 * first
    recorded = feet if partial == "actual" else 3 * first
    policy = excess if delta > 0 else shortfall
    total = 3 * planned + (delta if policy == "keep" else 0)
    two = {"always": True, "never": False, "excess": delta > 0,
           "variance": delta != 0}[split]
    return (recorded if posting == "first" else 0, recorded,
            0 if posting == "close" else total, total, total, 2 if two else 1)


def compatible(prediction, visible):
    return all(y is None or x == y for x, y in zip(prediction, visible, strict=True))


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def consensus(mask, forecasts):
    if not mask:
        return [None] * len(forecasts[0])
    columns = zip(*(forecasts[i] for i in indices(mask)), strict=True)
    return [col[0] if all(x == col[0] for x in col) else None for col in columns]


def intersect(mask, tags, masks):
    for tag in tags:
        mask &= masks[tag]
    return mask


def minimum(tags, mandatory, masks, universe, forecasts, target=None):
    """Minimize distinct read count, breaking ties in supplied order."""
    base = intersect(universe, mandatory, masks)
    if not base:
        return None
    # Any pair surviving the whole archive also survives each subset.
    full = intersect(base, tags, masks)
    if target is None and full and None in consensus(full, forecasts):
        return None
    # Equal masks after mandatory reads are interchangeable.
    choices = {}
    for tag in tags:
        remaining = base & masks[tag]
        if remaining and remaining != base:
            choices.setdefault(remaining, tag)
    for size in range(len(choices) + 1):
        for extra in combinations(choices.values(), size):
            mask = intersect(base, extra, masks)
            if mask:
                answers = consensus(mask, forecasts)
                if (None not in answers if target is None else answers == target):
                    return [*mandatory, *extra]
    return None


def evaluate(domain, archive, trials, packages):
    predict, field, outcome = (price, "lines", "header") if domain == "price" else (
        factory, "inputs", "observed")
    models = list(hypotheses(domain))
    codes = ["/".join(map(str, model)) for model in models]
    universe = (1 << len(models)) - 1
    masks = {
        tag: sum(1 << i for i, model in enumerate(models)
                 if compatible(predict(model, row[field]), row[outcome]))
        for tag, row in archive.items()
    }
    forecasts = []
    for model in models:
        rows = [predict(model, trial[field]) for trial in trials]
        forecasts.append(rows if domain == "price" else [x for row in rows for x in row])
    mandatory = MANDATORY[domain]
    best = minimum(archive, mandatory, masks, universe, forecasts)
    results = {}
    for package, reads in packages.items():
        if not set(mandatory).issubset(reads):
            raise ValueError(f"missing mandatory reads in {package}")
        prefixes = []
        mask = universe
        for n, tag in enumerate(reads, 1):
            mask &= masks[tag]
            survivors = list(indices(mask))
            answers = consensus(mask, forecasts)
            prefixes.append(dict(reads=reads[:n], count=len(survivors),
                                 survivors=[codes[i] for i in survivors], answers=answers))
        acquired = minimum(reads, mandatory, masks, universe, forecasts, answers) if mask else None
        results[package] = dict(domain=domain, prefixes=prefixes,
                                minimum_archive=best, minimum_acquired=acquired)
    # Trial outcomes are consulted only after evidence filtering and subset search.
    key = [y for row in trials for y in row[outcome]]
    for result in results.values():
        for prefix in result["prefixes"]:
            def matches(i):
                values = forecasts[i]
                if domain == "price":
                    values = [v for header in values for v in header]
                return compatible(values, key)
            remaining = intersect(universe, prefix["reads"], masks)
            prefix["joint"] = any(matches(i) for i in indices(remaining))
    return results


def main():
    registry = load("registry.json")
    archive = load("archive.json")
    trials = load("trials.json")
    results = {}
    for domain in dict.fromkeys(entry["domain"] for entry in registry.values()):
        packages = {name: entry["reads"] for name, entry in registry.items()
                    if entry["domain"] == domain}
        results.update(evaluate(domain, archive[domain], trials[domain], packages))
    print(json.dumps(results,sort_keys=True))


if __name__ == "__main__":
    main()
