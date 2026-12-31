# SPDX-License-Identifier: Apache-2.0
"""Inject a lost browser acknowledgement after a real committed operation in replay.
The dispatch counter is part of this test double, not a second database write."""
from intent import *
import sys
def decide(prior,observed,c,complete):
    if observed is None or not complete:return recovery('pending')
    if frozen(observed)==frozen(prior) and edges(observed)==edges(prior):
        return recovery('absent')
    try:effects(prior,observed,c)
    except (ValueError,AssertionError,KeyError):return recovery('conflict')
    return recovery('verified')
def test(d,c):
    snap=lambda s:read(d/(s+'.jsonl'))
    pre=snap('full')
    for post,complete,expected in [(snap('undo'),True,'record once'),(None,False,'abstain'),(pre,True,'abstain'),(snap('redo'),True,'quarantine'),(snap('undo'),False,'abstain')]:
        requests=[]
        try:
            requests.append(before(pre,c))
            raise TimeoutError('simulated browser reply lost')
        except TimeoutError:
            actual=decide(pre,post,c,complete)
        assert len(requests)==1 and actual==expected
    print(d.name,'5 withheld replies, no redispatch')
