# SPDX-License-Identifier: Apache-2.0
"""Independent of browser logic, decoder, adapter and event contract."""
import json
from decimal import Decimal as D
from pathlib import Path
from collections import defaultdict

def read(path):
    t=defaultdict(list)
    for r in map(lambda x:json.loads(x,parse_float=D),path.open()):
        if 'table' in r:t[r['table']].append(r['row'])
    return t

def purchase(t,c,state):
    po,=t['purchase_order']
    assert (po['partner_id'],po['currency_id'],po['company_id'],po['state'])==(7,1,1,state)
    got=sorted((r['product_id'],r['product_qty'],r['price_unit'],r['product_uom'],r['order_id'],r['partner_id'],r['currency_id']) for r in t['purchase_order_line'])
    assert got==[(i+1,c['buy'][i],c['price'][i],1,po['id'],7,1) for i in range(3)]

def one(t,name,**keys):
    row,=[r for r in t[name] if all(r[k]==v for k,v in keys.items())]
    return row

def binding(t,c,ordinal):
    assert ordinal in (1,2) and len(t['account_payment'])>=ordinal
    inv=one(t,'account_move',move_type='out_invoice',company_id=1,currency_id=1,state='posted',partner_id=c['customer'])
    gross=c['sell']*c['unit']*D('1.2')
    assert inv['amount_total']==gross
    paid=[c['paid'],gross-c['paid']][ordinal-1]
    # The first snapshot establishes the ordinal. Later snapshots must retain it.
    p=one(t,'account_payment',id=ordinal,currency_id=1,partner_id=c['customer'],amount=paid)
    m=one(t,'account_move',id=p['move_id'],payment_id=p['id'],company_id=1,partner_id=c['customer'],state='posted',currency_id=1,ref=inv['name'])
    cr=one(t,'account_move_line',move_id=m['id'],account_id=6,credit=paid)
    dr=one(t,'account_move_line',move_id=inv['id'],account_id=6,debit=gross)
    return (p['id'],m['name'],inv['name'],paid,dr['id'],cr['id'])

def edges(t):
    return {r['id']:(r['amount'],r['debit_move_id'],r['credit_move_id']) for r in t['account_partial_reconcile']}

def frozen(t):
    return {name:sorted(tuple(r[k] for k in keys.split()) for r in t[name]) for name,keys in {
        'account_payment':'id move_id partner_id amount currency_id',
        'account_move':'id name partner_id amount_total state currency_id',
        'account_move_line':'id move_id account_id debit credit product_id quantity',
        'stock_quant':'id product_id location_id quantity reserved_quantity',
        'purchase_order_line':'id product_id product_qty price_unit',
        'sale_order_line':'id product_id product_uom_qty price_unit'}.items()}

def before(t,c):
    assert len(t['account_payment'])==2 and len(edges(t))==2
    assert one(t,'account_move',move_type='out_invoice')['amount_residual']==0
    a,b=[binding(t,c,i) for i in (1,2)]
    assert a[1]!=b[1] and sorted(edges(t).values())==sorted([a[3:],b[3:]])
    assert c['remove'] in (1,2)
    return (a,b)[c['remove']-1]

def effects(pre,post,c,restored=False):
    target=before(pre,c)
    assert frozen(pre)==frozen(post)
    old=edges(pre)
    key,=[k for k,v in old.items() if v==target[3:]]
    current=edges(post)
    assert key not in current
    del old[key]
    assert all(current.get(k)==v for k,v in old.items())
    assert sorted(current.values())==sorted(edges(pre).values() if restored else old.values())
    assert one(post,'account_move',move_type='out_invoice')['amount_residual']==(0 if restored else target[3])

def recovery(observation):
    # No automatic resubmission without a separate idempotency guarantee.
    return {'verified':'record once','conflict':'quarantine','pending':'abstain','absent':'abstain'}[observation]

def history(changes,target):
    assert changes==[('delete',target),('insert',target)]

def permission(intent,actual,authorized,fresh):
    return bool(authorized and fresh and intent and actual==intent)
