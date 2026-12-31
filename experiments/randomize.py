# SPDX-License-Identifier: Apache-2.0
import random
for s in (41301,41302):
 r=random.Random(s)
 left=10
 reads=['a','bc','free','abc']
 result=[]
 while left and len(result)<5:
    options=(['read'] if reads else [])+(['new'] if left>=3 else [])
    if not options:break
    if r.choice(options)=='read':
        result.append(reads.pop(r.randrange(len(reads))))
        left-=1
    else:
        result.append([[r.choice("ABC"),r.randint(1,20),r.randint(1,5000)*2] for _ in range(r.randint(1,6))])
        left-=3
 print(s,result)
