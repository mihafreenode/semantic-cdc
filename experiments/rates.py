# SPDX-License-Identifier: Apache-2.0
def levy(cents, split):
    rates = (split, 20 - split) if split else (20,)
    return sum((cents * rate + 50) // 100 for rate in rates)


def quote(model, lines):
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
