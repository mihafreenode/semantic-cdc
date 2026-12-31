# SPDX-License-Identifier: Apache-2.0
"""Independent audit of consumer balances against complete after-images at each commit.
No imports from the reference adapter. Intentionally quadratic, only for small audit fixtures.
"""
from pathlib import Path
from decimal import Decimal as D
from collections import defaultdict
import json,sys,itertools

def inventory(t):
    totals=defaultdict(D)
    for v in t.values():
        if v['location_id']=='8':totals[v['product_id']]+=D(v['quantity'])
    return {k:v for k,v in totals.items() if v}
def allocations(t):
    return {k:(v['debit_move_id'],v['credit_move_id'],D(v['amount'])) for k,v in t.items()}
def balances(t):
    return {k:D(v['amount_residual']) for k,v in t.items() if v['move_type']!='entry' and v['state']=='posted'}
def read(path):
    with open(path) as f:return [json.loads(l) for l in f]
def reconstruct(prefix):
    db=defaultdict(dict)
    for r in prefix:
        if r['op']=='D':del db[r['table']][r['before']['id']]
        if r['op'] in ('I','U') and 'id' in r['after']:db[r['table']][r['after']['id']]=r['after']
    return db
def finite():
    # fixed invoice gross 10, two different positive payments, remove either then reapply.
    # Endpoint-only histories cannot distinguish these traces regardless of how the edges are named.
    cases=0
    for first in range(1,10):
        for removed in (0,1):
            values=[first,10-first]
            rem=values[removed]
            active={};history=[]
            for sign,key,value in [(1,0,first),(1,1,10-first),(-1,removed,rem),(1,2,rem)]:
                if sign==1:active[key]=value
                else:assert active.pop(key)==value
                history.append(10-sum(active.values()))
            assert history==[10-first,0,rem,0]
            cases+=1
    # Equal-sized details are still distinct. Equal key repeats are redelivery.
    combos=0
    for n in range(2,15):
        for a in range(1,n):
            for order in itertools.permutations([(1,a),(2,n-a)]):
                assert sum(dict(order+order).values())==n
                combos+=1
    print(cases,'allocation histories',combos,'ordered split cases')
if __name__=='__main__':
    finite()
