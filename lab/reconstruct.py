# SPDX-License-Identifier: Apache-2.0
"""Closed-world projection for one laboratory PO. Intentionally separate wire type."""
from pathlib import Path
from decimal import Decimal
import sys,json

def verify(d):
    if not __debug__:raise RuntimeError('disable optimization')
    read=lambda n:json.loads((d/n).read_text(encoding='utf8'))
    intent=read('intent.json')
    opening=read('initial.json')
    before=opening['state']
    assert before['orders']==[[intent['id'],intent['partner'],'draft',intent['name']]]
    assert sorted([r[2],r[3]] for r in before['lines'])==sorted([k,q] for k,n,q,c in intent['items'])
    assert all(r[1]==intent['id'] for r in before['lines'])
    browser=read('browser.json')
    assert browser['reference']==intent['name'] and browser['action']=='Confirm Order'
    hi,lo=opening['start'].split('/')
    prev=int(hi,16)*2**32+int(lo,16)
    tx=None
    hits=[]
    for msg in map(json.loads,(d/'cdc.jsonl').read_text().splitlines()):
        op=msg['op']
        if op=='B':
            assert tx is None and msg['final']>=prev
            tx=msg
            ordinal=0
        assert tx and msg['xid']==tx['xid'] and msg['ordinal']==ordinal
        ordinal+=1
        if op=='C':
            assert tx['final']==msg['commit']<msg['end']
            prev=msg['end']
            tx=None
        elif op=='U':
            a=msg['after']
            if msg['table']=='purchase_order_line':
                projected=[int(a['id']),int(a['order_id']),int(a['product_id']),Decimal(a['product_qty'])]
                assert projected in before['lines'],'changed line'
                continue
            assert msg['table']=='purchase_order'
            assert [int(a['id']),int(a['partner_id']),a['name']]==[intent['id'],intent['partner'],intent['name']]
            if a['state']=='purchase':hits.append(tx['final'])
            else:assert not hits and a['state']=='draft'
        else:assert op in ('B','R','Y')
    assert tx is None and len(hits)==1
    assert read('final.json')==dict(orders=[[intent['id'],intent['partner'],'purchase',intent['name']]],lines=before['lines'])
    return dict(contract='purchase-demo/1',type='PurchaseConfirmed',order=intent['name'],commit=str(hits[0]),lines=[dict(item=n,units=q) for k,n,q,c in intent['items']])
if __name__=='__main__':print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'examples/purchase-17'),sort_keys=True))
