# SPDX-License-Identifier: Apache-2.0
"""One effective interval, independent authoritative role statements only."""
def decide(assertions):
    required={'bill_currency':'EUR','invoice_currency':'EUR','bill_unit':1,'invoice_unit':1}
    effective={k:set() for k in required}
    for role,period,value in assertions:
        if role not in required or period not in {'prior','current','future','effective'}:
            raise ValueError('unsupported configuration vocabulary')
        if role.endswith('_unit'):
            if type(value)!=int or value<1:raise ValueError('invalid unit')
        elif not isinstance(value,str) or len(value)!=3:raise ValueError('invalid code')
        if period=='effective':effective[role].add(value)
    unresolved=[k for k,v in effective.items() if len(v)!=1]
    incompatible=[k for k,v in effective.items() if len(v)==1 and required[k] not in v]
    return dict(verdict='fault' if incompatible else 'unknown' if unresolved else 'clean',
                incompatible=incompatible,unresolved=unresolved)
if __name__=='__main__':
    from itertools import product
    count=0
    for a,b,c,d in product(range(4),repeat=4):
        facts=[]
        for role,state in zip(('bill_currency','invoice_currency','bill_unit','invoice_unit'),(a,b,c,d)):
            good,bad=(1,12) if role.endswith('_unit') else ('EUR','USD')
            if state&1:facts.append((role,'effective',good))
            if state&2:facts.append((role,'effective',bad))
        r=decide(facts)
        assert r==decide(facts[::-1]+facts+[('invoice_unit','future',50)])
        assert (r['verdict']=='clean')==((a,b,c,d)==(1,1,1,1))
        count+=1
    print(count,'bounded evidence assignments')
