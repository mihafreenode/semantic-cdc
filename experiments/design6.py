# SPDX-License-Identifier: Apache-2.0
"""Finite witnesses for the integration, not proof about arbitrary ERP behavior."""
from itertools import product,combinations
def identified(candidates,observations):
    for n in range(len(observations)+1):
        for subset in combinations(observations,n):
            if len({tuple(f(x) for x in subset) for f in candidates})==len(candidates):
                return subset
# posted balance vs registration vs group label vs surviving reconciliation edges
# state tuple = gross, registered, allocated, group-complete
def payment_experiment():
    f=[lambda x:x[0]-x[1],lambda x:x[0]-x[2],lambda x:0 if x[3] else x[0]]
    states=[(10,0,0,False),(10,4,4,False),(10,10,10,True),(10,10,6,False)]
    print('smallest distinguishing balance observation',identified(f,states))
    assert len({g(states[2]) for g in f})==1
    assert len({g(states[3]) for g in f})==3
# fixed warehouse and unit. Compare amount dedup, id dedup and raw summation.
def split_experiment():
    f=[lambda x:sum(set(v for _,v in x)),lambda x:sum(dict(x).values()),lambda x:sum(v for _,v in x)]
    states=[[(1,a),(2,b)]+[(1,a)]*repeat for a,b,repeat in product(range(1,9),range(1,9),range(2))]
    print('smallest distinguishing split plus redelivery',identified(f,states))
# cursor is prior end, commit and end are positions. Prove strict progress on bounded domain.
def cursor():
    examples=[]
    for p,c,e in product(range(10),repeat=3):
        if p<=c<e:
            assert p<e
            if p==c:examples.append((p,c,e))
    print(len(examples),'adjacent ordered triples missed by strict predicate')
if __name__=='__main__':payment_experiment();split_experiment();cursor()
