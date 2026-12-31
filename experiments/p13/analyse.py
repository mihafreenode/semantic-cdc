# SPDX-License-Identifier: Apache-2.0
"""Mechanical policy identification from anonymous observations. Run from the export."""

import itertools
import json
from pathlib import Path


ROOT = DATA = Path(__file__).resolve().parent
KEYS = ["".join(bits) for bits in itertools.product("01", repeat=7)]
ALL = (1 << len(KEYS)) - 1
ARCHIVE = {
    name: [[sku, 1, price] for sku in skus]
    for name, skus, price in [
        ("A", "A", 1200), ("BC", "BC", 1200),
        ("ABC", "ABC", 1200), ("free", "ABC", 0),
    ]
}


def nearest(num, den):
    return (2 * num + den) // (2 * den)


def predict(key, lines):
    net = tax = pending = 0
    for sku, qty, unit in lines:
        if (sku not in ("A", "B", "C") or type(qty) is not int or qty <= 0
                or type(unit) is not int or unit < 0 or unit % 2):
            raise ValueError("Invalid line")
        i = 2 * "ABC".index(sku)
        rate = 2 if key[i] == "1" else 1
        amount = qty * unit
        if key[i + 1] == "1":
            base = nearest(amount * 10, 10 + rate)
            net += base
            tax += amount - base
        else:
            net += amount
            if key[6] == "1":
                pending += amount * rate
            else:
                tax += nearest(amount * rate, 10)
    tax += nearest(pending, 10)
    return [net, tax, net + tax]


def observation(ref, lines, header, cost):
    if len(header) != 3 or any(type(x) is not int for x in header):
        raise ValueError("Invalid header")
    mask = sum(1 << i for i, key in enumerate(KEYS) if predict(key, lines) == header)
    return ref, cost, mask


def survivors(rows):
    mask = ALL
    for _, _, compatible in rows:
        mask &= compatible
    return mask


def describe(mask, cost):
    worlds = [key for i, key in enumerate(KEYS) if mask & (1 << i)]
    fixed = "".join(
        col[0] if len(set(col)) == 1 else "?" for col in zip(*worlds)
    ) if worlds else "???????"
    return dict(cost=cost, worlds=worlds, fixed=fixed, inconsistent=not worlds)


def preserves(mask, fixed):
    return bool(mask) and all(
        bit == "?" or bit == actual
        for bit, actual in zip(fixed, describe(mask, 0)["fixed"])
    )


def cheapest(rows, fixed):
    # One minimum-cost witness per surviving set suffices for all future intersections.
    best = {ALL: (0, ())}
    for ref, price, compatible in rows:
        for mask, (cost, refs) in list(best.items()):
            after = mask & compatible
            if after and after != mask:
                candidate = (cost + price, refs + (ref,))
                if after not in best or candidate < best[after]:
                    best[after] = candidate

    def pick(test):
        choice = min((value for mask, value in best.items() if test(mask)), default=None)
        return None if choice is None else dict(cost=choice[0], requests=choice[1])

    return dict(same=pick(lambda m: preserves(m, fixed)),
                full=pick(lambda m: m.bit_count() == 1))


def score(own, pool):
    prefixes = [describe(ALL, 0)]
    mask, cost = ALL, 0
    no_change = []
    for ref, price, compatible in own:
        if mask and mask & compatible == mask:
            no_change.append(ref)
        mask &= compatible
        cost += price
        prefixes.append(describe(mask, cost))
    fixed = prefixes[-1]["fixed"]
    result = dict(prefixes=prefixes, no_change=no_change, purchased=None,
                  pooled=None, removable=[], archive={})
    if mask:
        result["purchased"] = cheapest(own, fixed)
        # Individual omissions, not necessarily safe to remove together.
        result["removable"] = [
            row[0] for i, row in enumerate(own)
            if preserves(survivors(own[:i] + own[i + 1:]), fixed)
        ]
    possible = describe(survivors(pool), 0)["worlds"]
    result["pool_inconsistent"] = not possible
    candidates = list(pool)
    for name, lines in ARCHIVE.items():
        headers = {tuple(predict(key, lines)) for key in possible}
        header = list(headers.pop()) if len(headers) == 1 else None
        result["archive"][name] = header
        if header is not None:
            candidates.append(observation(("archive", name), lines, header, 1))
    if possible:
        result["pooled"] = cheapest(candidates, fixed)
    return result


def main():
    packages, groups = [
        json.loads((ROOT / filename).read_text(encoding="utf-8-sig"))
        for filename in ("packages.json", "pools.json")
    ]
    if packages.keys() != groups.keys():
        raise ValueError("Mismatched ID sets")
    rows = {
        identity: [
            observation(("package", identity, index), entry["lines"], entry["header"],
                        {"read": 1, "new": 3}[entry["kind"]])
            for index, entry in enumerate(entries, 1)
        ]
        for identity, entries in packages.items()
    }
    results = {}
    for identity, own in rows.items():
        pool = [row for other in sorted(rows) if groups[other] == groups[identity]
                for row in rows[other]]
        results[identity] = score(own, pool)
    print(json.dumps(results,sort_keys=True))


if __name__ == "__main__":
    main()
