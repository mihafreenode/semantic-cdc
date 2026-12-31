# SPDX-License-Identifier: Apache-2.0
"""Finite version spaces. Counts are conditional on specified models only."""
from itertools import product,combinations
from time import perf_counter
import json
start=perf_counter()
def distinguish(h):
    return sum(a!=b for a,b in combinations(h,2))
def outcome(r,q):
    # one kit uses 4 feet. Receipts, consumption, bills are separate observations.
    return {'receipt':[20,r], 'bill':[20,r,4*q], 'use':[40,4*q,4*q,r],
            'sale':[q,q,q]}
def score(r,q):
    return sum(distinguish(v) for v in outcome(r,q).values())
space=[(r,q) for r,q in product(range(8,20),[1,2]) if 4*q<=r]
best=max(score(*p) for p in space)
winners=[p for p in space if score(*p)==best]
# Previously 48 ordered and received, 10 planned/completed and sold.
# With prior evidence the bill-by-consumption and use-by-receipt options
# already failed. Re-score using only survivors.
def refined(r,q):
    return distinguish([20,r])*2+distinguish([40,4*q,4*q])
# Two possible worlds satisfy detail -> move and move -> order relationships.
# A global bijection is NOT required by those relationships.
worlds=[[(4,4,3,7)],[(4,4,3,2),(5,4,3,5)]]
def signature(rows):
    return {'total':sum(v for d,m,p,v in rows),'detail':len(set(x[0] for x in rows)),
            'move':len(set(x[1] for x in rows)),'order':len(set(x[2] for x in rows))}
assert signature(worlds[0])['total']==signature(worlds[1])['total']
assert signature(worlds[1])['move']!=signature(worlds[1])['detail']
assert (12,2) in winners
assert len(set(refined(*p) for p in space))==1
print(json.dumps(dict(candidates=len(space),broad_best=best,broad_ties=len(winners),
    manual_score=score(12,2),manual_predictions=outcome(12,2),
    surviving_pair_separations=refined(12,2),surviving_ties=len(space),
    identity_countermodels=worlds,signatures=list(map(signature,worlds)),
    seconds=perf_counter()-start),indent=2))
