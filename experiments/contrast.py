# SPDX-License-Identifier: Apache-2.0
"""Post-review sensitivity check. One paired comparison per shared error, no iid tests."""
from pathlib import Path
import json
from itertools import product,combinations
from collections import Counter
data=json.loads(Path(__file__).with_name('phase12.json').read_text())
truth=tuple(r['y'] for r in data[:6])
assert all(r['y']==truth[r['probe']-1] for r in data)
for role in ('select','receive'):
    t=[r for r in data if r['role']==role]
    print(role,Counter((r['start'],'defer' if r['defer'] else 'direct' if r['direct'] else 'indirect') for r in t))
same=[(a,b) for a,b in zip(data,data[6:]) if a['role']=='select' and a['start']==b['start']=='wrong']
print('same prior errors',Counter((a['recovered'],b['recovered']) for a,b in same))
assert len(same)>0
assert all(a['support']==b['support'] and a['direct']==b['direct'] and a['defer']==b['defer'] for a,b in zip(data,data[6:]) if a['role']=='select')
print('same prior per product',sum(a['prior']==b['prior'] for a,b in zip(data[::2],data[1::2])))
worlds=list(product((0,1),repeat=6))
for cards in combinations('SFIQ',2):
    sizes=[]
    for bridge in (False,True):
        observed={'I':(2,3,4,5),'F':(2,3) if bridge else (),'S':(0,1),'Q':(4,5)}
        compatible=[w for w in worlds if all(w[i]==truth[i] for c in cards for i in observed[c])]
        sizes.append(len(compatible))
    print(''.join(cards),sizes)
    if cards==('S','F'):assert sizes==[16,4]
    if cards==('S','I'):assert sizes==[1,1]
assert all(truth[i]!=truth[i+1] for i in range(0,6,2))
