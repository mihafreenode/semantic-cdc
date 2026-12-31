# SPDX-License-Identifier: Apache-2.0
"""Acceptance for one bounded workshop per process. No live service required."""
import json,sys,tempfile,hashlib
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

root=Path(__file__).resolve().parent
# buy, first receipt, panel details, first output, extra feet, first shipment,
# unit price, first payment, correction ordinal, return, buyer
plans={
 '13':([15,16,58],[15,16,34],6,5,3,7,45,225,1,2,'North Quay Office'),
 '15':([19,20,72],[19,12,72],9,9,2,11,48,432,2,2,'Stonebank Design'),
 '17':([16,13,60],[16,13,29],5,7,2,8,D('42.5'),208,1,3,'Stonebank Design'),
 '18':([10,9,38],[10,9,17],4,3,1,4,40,102,1,1,'Stonebank Design')}
output={'13':12,'15':15,'17':12,'18':7}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify(d,v,frames):
    buy,first,panel,q,extra,ship,price,paid,target,ret,buyer=plans[v]
    total=output[v]
    fixture=json.loads((d/'intent.json').read_bytes())
    supplier=fixture['parties']['Larch Components']
    customer=fixture['parties'][buyer]
    products=fixture['products']
    assert len(set(products))==4
    def rows(mark,t):
        return [r['row'] for r in map(lambda line:json.loads(line,parse_float=D),
                    (d/(mark+'.jsonl')).read_bytes().splitlines()) if r.get('table')==t]
    def single(mark,t):
        row,=rows(mark,t)
        return row
    for mark,state in [('rfq','draft'),('order','purchase'),('end','purchase')]:
        po=single(mark,'purchase_order')
        assert po['partner_id']==supplier and po['state']==state and po['currency_id']==fixture['eur']
        assert sorted((x['product_id'],x['product_qty'],x['price_unit']) for x in rows(mark,'purchase_order_line'))==list(zip(products,buy,[12,6,D('.5')]))
    for mark,state in [('quote','draft'),('sale','sale')]:
        order=single(mark,'sale_order')
        line=single(mark,'sale_order_line')
        assert order['state']==state and order['partner_id']==customer and (line if v=='13' else order)['currency_id']==fixture['eur']
        assert (line['product_id'],line['product_uom_qty'],line['price_unit'])==(products[3],total,price)
    mo=single('mo','mrp_production')
    assert (mo['product_id'],mo['product_qty'],mo['bom_id'])==(products[3],total,fixture['bom'])
    def stock(mark):
        return [sum(r['quantity'] for r in rows(mark,'stock_quant') if r['location_id']==8 and r['product_id']==p) for p in products]
    def made(n):
        return [buy[0]-n,buy[1]-n,buy[2]-4*n-extra,n]
    assert stock('first')==first+[0] and stock('receipt')==buy+[0]
    if v=='13':
        assert stock('partok')==stock('second')==buy+[0]
        assert sum(r['qty_done'] for r in rows('partok','stock_move_line') if r['location_id']==8 and r['product_id']==products[2])==4*q+extra
    else:assert stock('partial')==made(q)
    for mark,n in [('produced',total),('reserved',total),('shipone',total-ship),('dispatched',0),('returned',ret),('end',ret)]:
        assert stock(mark)==made(total)[:3]+[n],mark
    assert sum(x['reserved_quantity'] for x in rows('reserved','stock_quant') if x['product_id']==products[3] and x['location_id']==8)==total
    net=price*total
    gross=net*D('1.2')
    amounts=[paid,gross-paid]
    due=[gross,gross-paid,0,amounts[target-1],0]
    key='type' if v=='13' else 'move_type'
    def doc(mark,kind):
        row,=[r for r in rows(mark,'account_move') if r[key]==kind]
        return row
    invoice=doc('posted','out_invoice')
    for mark,amount in zip(['posted','final','full','undo','redo'],due):
        inv=doc(mark,'out_invoice')
        assert inv['id']==invoice['id'] and inv['state']=='posted' and inv['amount_residual']==amount
    assert doc('draft','out_invoice')['state']==doc('creditdraft','out_refund')['state']=='draft'
    payments=sorted(rows('full','account_payment'),key=lambda x:x['id'])
    assert [x['amount'] for x in payments]==amounts
    def edges(mark):
        return {r['id']:r for r in rows(mark,'account_partial_reconcile')}
    old=edges('full')
    remaining=edges('undo')
    restored=edges('redo')
    assert len(old)==len(restored)==2 and len(remaining)==1
    removed,=old.keys()-remaining.keys()
    added,=restored.keys()-remaining.keys()
    assert removed!=added and remaining.keys()<=old.keys()&restored.keys()
    def endpoints(edge):return tuple(edge[k] for k in ('debit_move_id','credit_move_id','amount'))
    assert endpoints(old[removed])==endpoints(restored[added])
    for mark in ['undo','redo']:
        for table,cols in [('account_move_line','id move_id account_id debit credit'),('account_payment','id partner_id amount'),('stock_quant','id quantity reserved_quantity')]:
            def fixed(stage):return sorted(tuple(x[k] for k in cols.split()) for x in rows(stage,table))
            assert fixed(mark)==fixed('full')
    events=[e for f in frames for e in f['events']]
    assert all(f['contract']=='workshop/1' for f in frames)
    expected={'GoodsReceived':2,'GoodsDelivered':2,'GoodsReturned':1,'PaymentAllocated':3,'AllocationRemoved':1,
              'PaymentPosted':2,'InvoicePosted':1,'SupplierBillPosted':1,'CreditNotePosted':1,'OpenAmountChanged':7,
              'StockChanged':11 if v=='13' else 15,'MaterialsConsumed':1 if v=='13' else 2,'ProductionCompleted':1 if v=='13' else 2}
    assert Counter(e['type'] for e in events)==expected
    assert len({e['id'] for e in events})==len(events)
    def of(kind):return [e for e in events if e['type']==kind]
    def movement(kind,expected):
        actual=[]
        for e in of(kind):
            lines=e['data']['lines']
            actual.append([sum(D(x['quantity']) for x in lines if x['product']==str(p)) for p in products])
        assert actual==expected,(kind,actual,expected)
    movement('GoodsReceived',[first+[0],[a-b for a,b in zip(buy,first)]+[0]])
    assert sorted(D(x['quantity']) for x in of('GoodsReceived')[0]['data']['lines'] if x['product']==str(products[0]))==sorted([panel,buy[0]-panel])
    parts=[total] if v=='13' else [q,total-q]
    movement('MaterialsConsumed',[[n,n,4*n+(0 if i else extra),0] for i,n in enumerate(parts)])
    movement('ProductionCompleted',[[0,0,0,n] for n in parts])
    movement('GoodsDelivered',[[0,0,0,n] for n in (ship,total-ship)])
    movement('GoodsReturned',[[0,0,0,ret]])
    for p,n in zip(products,stock('end')):
        assert sum(D(x['data']['delta']) for x in of('StockChanged') if x['key']==str(p))==n
    for kind,typ,party,base,mark in [('SupplierBillPosted','in_invoice',supplier,buy[0]*12+buy[1]*6+D('.5')*buy[2],'bill'),
                    ('InvoicePosted','out_invoice',customer,net,'posted'),('CreditNotePosted','out_refund',customer,price*ret,'credit')]:
        row=doc(mark,typ)
        event,=of(kind)
        data=event['data']
        assert row['state']=='posted' and event['key']==str(row['id']) and str(party)==data['party']==str(row['partner_id'])
        assert data['currency']=='EUR' and [D(data[k]) for k in ('net','tax','gross')]==[base,base*D('.2'),base*D('1.2')]
        assert row['amount_total']==D(data['gross'])
    assert of('CreditNotePosted')[0]['data']['invoice']==str(invoice['id'])
    assert [D(e['data']['amount']) for e in of('OpenAmountChanged') if e['key']==str(invoice['id'])]==due
    assert [(e['key'],D(e['data']['amount'])) for e in of('PaymentPosted')]==[(str(p['id']),p['amount']) for p in payments]
    changes=[e for e in events if e['type'] in ('PaymentAllocated','AllocationRemoved')]
    assert [e['type'] for e in changes]==['PaymentAllocated']*2+['AllocationRemoved','PaymentAllocated']
    for e,i in zip(changes,[1,2,target,target]):
        data=e['data']
        assert data['payment']==str(payments[i-1]['id']) and data['invoice']==str(invoice['id'])
        assert D(data['amount'])==amounts[i-1]
        assert (int(data['debitLine']),int(data['creditLine']),D(data['amount']))==endpoints((old|restored)[int(e['key'])])
    assert [e['key'] for e in changes[-2:]]==[str(removed),str(added)]
    return dict(version=v,transactions=len(frames),events=len(events),counts=dict(Counter(e['type'] for e in events)),
                stock=stock('end'),invoiceBalances=due,correctedPayment=target)

def check(d,v):
    if not __debug__ or v not in plans:raise SystemExit('unsupported execution')
    sys.path.insert(0,str(root.parent/'integration'/'historical'/('v'+v)))
    import adapter
    assert json.loads((d/'run.json').read_bytes())['profile']==v
    source=json.loads((d/'run.json').read_bytes())['project']
    seal=json.loads((d/'seal.json').read_bytes())
    assert {'cdc.jsonl','start','coverage.jsonl','initial.jsonl','counts.json','run.json','intent.json','end.jsonl','actions.jsonl'}<=seal.keys()
    assert set(seal)=={f.name for f in d.iterdir() if f.name not in ('seal.json','events.jsonl') and (f.name=='start' or f.suffix in ('.json','.jsonl'))}
    assert all(digest(d/k)==h for k,h in seal.items())
    messages=[json.loads(line) for line in (d/'cdc.jsonl').read_bytes().splitlines()]
    assert [len(messages),sum(r['op']=='B' for r in messages),sum(r['op']=='C' for r in messages)]==json.loads((d/'counts.json').read_bytes())
    # Compare independently queried terminal row identities with the change stream.
    keys=set()
    for r in messages:
        if r['op'] in ('I','U','D'):
            key=(r['table'],int(r['before' if r['op']=='D' else 'after']['id']))
            if r['op']=='I':
                assert key not in keys
                keys.add(key)
            elif r['op']=='D':keys.remove(key)
            else:assert key in keys
    assert keys=={(r['table'],r['row']['id']) for r in map(json.loads,(d/'end.jsonl').read_bytes().splitlines())}
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'events.db'
        a=adapter.Store(path,source,d)
        try:
            with (d/'cdc.jsonl').open() as f:
                for batch in adapter.frames(f):
                    pos=a.position()
                    if any(r['op']=='D' for r in batch):
                        def interrupt():raise InterruptedError
                        try:a.apply(batch,pos,interrupt)
                        except InterruptedError:pass
                        else:raise AssertionError('missing interruption')
                        assert a.position()==pos
                        break
                    a.apply(batch,pos)
                else:raise AssertionError('expected a delete')
        finally:a.close()
        a=adapter.Store(path,source,d)
        try:
            adapter.replay(a,d)
            output=list(a.export())
            adapter.replay(a,d)
            assert list(a.export())==output
        finally:a.close()
        clean=adapter.Store(':memory:',source,d)
        try:
            adapter.replay(clean,d)
            assert list(clean.export())==output
        finally:clean.close()
    result=verify(d,v,list(map(json.loads,output)))
    payload=('\n'.join(output)+'\n').encode()
    dest=d/'events.jsonl'
    if dest.exists():assert dest.read_bytes()==payload
    else:dest.write_bytes(payload)
    print(json.dumps(result,default=str))

if __name__=='__main__':check(Path(sys.argv[2]),sys.argv[1])