# SPDX-License-Identifier: Apache-2.0
"""Business authorization witnesses for these fresh databases only."""
from intent import read,one,purchase,edges,D,Path,json
import contextlib,sys
def payments(t,c):
    invoice=one(t,'account_move',type='out_invoice',state='posted',partner_id=c['customer'])
    dr=one(t,'account_move_line',account_id=6,move_id=invoice['id'],debit=invoice['amount_total'])
    result={}
    for p in t['account_payment']:
        assert p['partner_id']==c['customer'] and p['currency_id']==1 and p['state']=='posted'
        line=one(t,'account_move_line',payment_id=p['id'],account_id=6,credit=p['amount'])
        posting=one(t,'account_move',id=line['move_id'],type='entry',state='posted',partner_id=c['customer'],ref=invoice['name'])
        assert posting['name']==p['move_name']
        result[p['id']]=(f"{posting['name']} ({invoice['name']})",f"{p['amount']:.2f} €",(p['amount'],dr['id'],line['id']))
    return result
def gate(d,s,c):
    snap=lambda v:read(d/(v+'.jsonl'))
    t=snap(s)
    gross=D('1.2')*c['unit']*c['sell']
    a=c['paid']
    if s in ('order','rfq'):purchase(t,c,'purchase' if s=='order' else 'draft')
    if s=='two':
        x=c['buy'][:]
        x[c['index']]=c['split']
        assert sorted((r['product_id'],r['qty_done']) for r in t['stock_move_line'])==sorted([(1,c['panel']),(1,x[0]-c['panel']),(2,x[1]),(3,x[2])])
    if s=='mo':one(t,'mrp_production',product_id=4,product_qty=c['make'],state='confirmed')
    if s in ('partok','second'):
        q=c['q'] if s=='partok' else c['make']
        assert [sum(r['qty_done'] for r in t['stock_move_line'] if r['product_id']==p and not r['picking_id']) for p in range(1,5)]==[q,q,4*q+c['extra'],q]
    if s in ('quote','sale'):
        so,=t['sale_order']
        assert so['pricelist_id']==1 and so['partner_id']==c['customer'] and so['amount_total']==gross
        one(t,'sale_order_line',product_id=4,price_unit=c['unit'],product_uom_qty=c['sell'],order_id=so['id'])
    if s=='ready':one(t,'stock_move_line',picking_id=3,product_id=4,qty_done=c['ship'])
    if s in ('draft','posted','allocation','final','full','selected','undo','redo','creditdraft','credit'):
        inv=one(t,'account_move',type='out_invoice',currency_id=1,partner_id=c['customer'],amount_total=gross)
        if s!='draft':assert inv['state']=='posted'
        if s in ('posted','allocation'):assert inv['amount_residual']==gross and not t['account_payment']
    if s in ('final','full','selected','undo','redo'):
        p=payments(t,c)
        first,=payments(snap('final'),c).items()
        assert p[first[0]]==first[1] and first[1][2][0]==a
        e=edges(t)
        if s=='final':
            assert list(e.values())==[first[1][2]] and inv['amount_residual']==gross-a
            return
        second,=set(p)-{first[0]}
        assert p[second][2][0]==gross-a and len(set(v[0] for v in p.values()))==2
        target=first[0] if c['remove']==1 else second
        m,b,link=p[target]
        full=snap('full')
        assert payments(full,c)==p
        k,=[i for i,v in edges(full).items() if v==link]
        assert inv['amount_residual']==(link[0] if s=='undo' else 0)
        if s in ('full','selected'):
            assert e==edges(full) and sorted(e.values())==sorted(v[2] for v in p.values())
            assert edges(snap('final')).items()<=e.items()
            return [m,b,k,target,*link[1:]]
        survivors={i:v for i,v in edges(full).items() if i!=k}
        assert k not in e
        if s=='undo':assert e==survivors
        else:assert survivors.items()<=e.items() and sorted(e.values())==sorted(edges(full).values())
    if s=='return_draft':
        origin=one(t,'stock_move',picking_id=3,state='done',product_id=4,product_qty=c['ship'])
        one(t,'stock_move',origin_returned_move_id=origin['id'],product_id=4,product_qty=c['ret'])
    if s in ('creditdraft','credit'):
        one(t,'account_move',type='out_refund',amount_total=D('1.2')*c['ret']*c['unit'],partner_id=c['customer'],reversed_entry_id=inv['id'],state='posted' if s=='credit' else 'draft')
