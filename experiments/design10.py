# SPDX-License-Identifier: Apache-2.0
"""Small prospective discriminators, independent of the application."""
from itertools import permutations,product
def panel(x,y):
    # sum, distinct, first or parent plus details
    return (x+y,sum(set([x,y])),x,2*(x+y))
def payment(x,y):
    return [(pair[0],x if pair[0]=='A' else y) for pair in permutations('AB')]
def check():
    for x,y in product(range(1,10),repeat=2):
        a,b,c,d=panel(x,y)
        assert (a!=b)==(x==y)
        assert a>c and a<d
        hypotheses=payment(x,y)
        assert len(set(v for _,v in hypotheses))==(1 if x==y else 2)
        assert len(set(k for k,_ in hypotheses))==2
        # Both compensation sequences close to the same set. Only one continuous survivor.
        assert all(({'A','B'}-{k})|{k}=={'A','B'} for k,_ in hypotheses)
    print('81 assignments. Equal details distinguish deduplication. Unequal payments distinguish by amount, equal require identity.')
if __name__=='__main__':check()
