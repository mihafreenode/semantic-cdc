# SPDX-License-Identifier: Apache-2.0
"""Transparent comparisons at different evidence budgets. No case labels used."""
from collections import Counter,defaultdict
from decimal import Decimal as D
import json,itertools,copy
def delivery(rows):
    seen={};out=[]
    for row in rows:
        k=row['source'],row['cursor']
        if k in seen:
            if row!=seen[k]:raise ValueError('conflicting retry')
            continue
        seen[k]=row;out.append(row)
    return out
def normal(rows):
    def canonical(v,key=None):
        if isinstance(v,list):
            return sorted([canonical(x) for x in v],key=lambda x:json.dumps(x,sort_keys=True))
        if isinstance(v,dict):return {k:canonical(x,k) for k,x in v.items()}
        if key in ('quantity','amount','gross','net','tax','delta'):return str(D(v).normalize())
        return v
    return [canonical(r) for r in delivery(rows)]
def simple(rows):
    """No source access. Check exact line arithmetic and per-commit warehouse conservation."""
    failures=[]
    totals={};identities=set()
    for r in delivery(rows):
        qty=defaultdict(D);stock=defaultdict(D)
        for e in r['events']:
            a=e['data'];k=e['key'];t=e['type']
            if e['id'] in identities:failures.append('repeated id')
            identities.add(e['id'])
            if 'items' in a:
                if sum(D(i['net']) for i in a['items'])!=D(a['net']) or D(a['net'])+D(a['tax'])!=D(a['gross']):failures.append('document arithmetic')
                totals[k]=D(a['gross'])
            if t=='StockChanged':stock[a['product']]+=D(a['delta'])
            for l in a.get('lines',[]):qty[l['product']]+=D(l['quantity'])*(1 if l['destination']=='8' else -1)
        for e in r['events']:
            if e['type']=='OpenAmountChanged':
                a=e['data'];v=D(a['amount'])
                if a['status']!=('covered' if v==0 else 'open' if totals.get(e['key'])==v else 'partial'):failures.append('status')
        if any(qty[p]!=stock[p] for p in set(qty)|set(stock)):failures.append('stock conservation')
    return failures
def finite():
    # Identification by source witnesses rather than a unique solution presumed from totals.
    worlds=list(itertools.product([0,1],repeat=3))
    tests={'total':lambda w:0,'parent':lambda w:w[0],'journal':lambda w:w[1],'dated unit':lambda w:w[2]}
    def partitions(selected):
        return len({tuple(tests[k](w) for k in selected) for w in worlds})
    pairs=[subset for n in range(5) for subset in itertools.combinations(tests,n) if partitions(subset)==len(worlds)]
    assert pairs[0]==('parent','journal','dated unit')
    assert partitions(['parent','journal','total'])==4
    print('finite',len(worlds),'worlds, smallest separating set',pairs[0],'without dated unit',4,'classes')
    for count in range(2,7):
        a=[dict(line=i,net='6') for i in range(count)]
        row=dict(source='s',cursor='1',items=a)
        for order in itertools.permutations(a):
            b=dict(row,items=list(order))
            assert normal([row])==normal([b,b])
            assert normal([row])!=normal([dict(row,items=list(order[:-1])+[order[0]])])
    print('872 item permutations across sizes 2..6 and duplicate substitutions checked')
if __name__=='__main__':finite()
