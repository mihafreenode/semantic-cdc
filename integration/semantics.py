# SPDX-License-Identifier: Apache-2.0
"""Observed Community 18 workshop profile. Domain values are decimal strings."""
from collections import defaultdict
from decimal import Decimal as D, localcontext, Inexact, Rounded, DecimalException

TABLES=set('stock_picking stock_move stock_move_line stock_quant mrp_production account_move account_move_line account_payment account_partial_reconcile'.split())

class EvidenceGap(Exception):
    pass

def require(test,reason):
    if not test:raise EvidenceGap(reason)

def number(v):
    x=D(v)
    require(x.is_finite(),'non-finite amount')
    return '0' if not x else format(x.normalize(),'f')

def fetch(store,table,key):
    v=store.get(table,key)
    require(v is not None,'missing '+table+' '+str(key))
    return v

def event(kind,key,**data):
    return {'type':kind,'key':key,'data':data}

def physical(store,changes):
    """I1/I2/I3, P1/P2/P3, R1. A parent is a cross-check, never an extra line."""
    groups=defaultdict(list)
    signed=defaultdict(D)
    actual=defaultdict(D)
    parents=set()
    completing={k for t,k,v,a in changes if t=='stock_move' and a and a['state']=='done' and (not v or v['state']!='done')}
    for t,k,old,new in changes:
        if t=='stock_quant':
            for row,sign in ((old,-1),(new,1)):
                if row and row['location_id']=='8':
                    actual[row['product_id']]+=sign*D(row['quantity'])
        if t not in ('stock_move_line','stock_move','stock_picking','mrp_production'):continue
        if old and old['state']=='done':
            require(new and new['state']=='done','unsupported reopening')
            keys=('partner_id','backorder_id','procurement_group_id','backorder_sequence','product_qty','product_id','quantity','location_id','location_dest_id','move_id','picking_id','production_id','raw_material_production_id','origin_returned_move_id','product_uom_id','product_uom','sale_line_id','purchase_line_id')
            require(all(old.get(f)==new.get(f) for f in keys),'edited completed stock fact')
            continue
        if not new or new['state']!='done':continue
        if t in ('stock_picking','mrp_production'):
            parents.add((t,k))
        if t=='stock_move_line':
            parent=fetch(store,'stock_move',new['move_id'])
            require(parent['state']=='done' and new['move_id'] in completing,'unpaired detail completion')
        if t!='stock_move':continue
        f,to=new['location_id'],new['location_dest_id']
        kind={('4','8'):'GoodsReceived',('8','5'):'GoodsDelivered',('5','8'):'GoodsReturned',
              ('8','15'):'MaterialsConsumed',('15','8'):'ProductionCompleted'}.get((f,to))
        require(kind,'unsupported movement route')
        is_mo='15' in (f,to)
        doc=new['raw_material_production_id'] if to=='15' else new['production_id'] if is_mo else new['picking_id']
        require(doc,'missing operation identity')
        table='mrp_production' if is_mo else 'stock_picking'
        target=fetch(store,table,doc)
        require(target['state']=='done','uncommitted parent operation')
        require(new['product_uom']=='1','unsupported unit')
        origin=new['origin_returned_move_id']
        if kind=='GoodsReturned':
            ref=fetch(store,'stock_move',origin)
            require(ref['state']=='done' and ref['product_id']==new['product_id'] and ref['location_dest_id']=='5','return ancestry')
        else:require(not origin,'unexpected reverse movement')
        if kind=='GoodsReceived':require(new['purchase_line_id'],'missing purchase line')
        if kind=='GoodsDelivered':require(new['sale_line_id'],'missing sale line')
        total=D(0)
        for line in store.children('stock_move_line',k):
            require(line['state']=='done' and line['product_uom_id']=='1','unresolved movement detail')
            require(all(new[field]==line[field] for field in ('product_id','location_id','location_dest_id','picking_id')),'detail identity mismatch')
            qty=D(line['quantity'])
            require(qty>0,'nonpositive completed quantity')
            total+=qty
            signed[line['product_id']]+=qty if to=='8' else -qty
            groups[table,doc,kind].append(dict(detail=line['id'],movement=k,product=line['product_id'],
                quantity=number(qty),unit='each',origin=f,destination=to,purchaseLine=new['purchase_line_id'],
                salesLine=new['sale_line_id'],returnedMovement=origin))
        require(total==D(new['quantity'])>0,'detail total differs from executed movement')
    require(parents=={(t,k) for t,k,_ in groups},'missing or asynchronous operation')
    require(all(actual[p]==signed[p] for p in set(actual)|set(signed)),'unexplained physical stock delta')
    for table,k,kind in sorted(groups):
        parent=store.get(table,k)
        lines=sorted(groups[table,k,kind],key=lambda l:int(l['detail']))
        if table=='mrp_production':
            require(all((table,k,x) in groups for x in ('MaterialsConsumed','ProductionCompleted')),'incomplete production')
            if kind=='ProductionCompleted':
                require(sum(D(l['quantity']) for l in lines)==D(parent['product_qty']),'output mismatch')
            yield event(kind,k,lines=lines,productionGroup=parent['procurement_group_id'],sequence=parent['backorder_sequence'])
        else:
            yield event(kind,k,lines=lines,priorTransfer=parent['backorder_id'],party=parent['partner_id'])
    for p in sorted(actual):
        if actual[p]:yield event('StockChanged',p,product=p,location='8',delta=number(actual[p]),unit='each')

def money(store,changes):
    """A1-A4, C1. Reconciliation links carry amounts. Paid does not imply clearance."""
    affected=set()
    for t,k,old,new in changes:
        if t=='account_payment' and old and old['state'] in ('paid','in_process'):
            require(new and new['state'] in ('paid','in_process') and all(old[f]==new[f] for f in ('amount','partner_id','move_id','currency_id')),'payment cancellation or rewrite')
        if t=='account_move_line' and old and old['parent_state']=='posted':
            require(new and all(old[f]==new[f] for f in ('move_id','debit','credit','account_id','product_id','quantity','product_uom_id')),'posted journal rewrite')
        if t=='account_move':
            if old and old['state']=='posted':
                require(new and old.get('origin_payment_id')==new.get('origin_payment_id'),'payment origin changed')
                require(new and new['state']=='posted','posted document removed')
                require(all(new[f]==old[f] for f in ('partner_id','currency_id','move_type','amount_total','amount_tax','amount_untaxed','name','reversed_entry_id')),'posted values changed')
                if old['amount_residual']!=new['amount_residual'] or old['payment_state']!=new['payment_state']:affected.add(k)
                continue
            if not new or new['state']!='posted':continue
            require(new['currency_id']=='125' and new['partner_id'],'unsupported currency or party')
            lines=store.children('account_move_line',k)
            require(lines and sum(D(l['debit'])-D(l['credit']) for l in lines)==0,'posting unbalanced')
            kind={'out_invoice':'InvoicePosted','in_invoice':'SupplierBillPosted','out_refund':'CreditNotePosted','entry':'PaymentPosted'}.get(new['move_type'])
            require(kind,'unsupported posted document')
            gross=D(new['amount_total'])
            require(gross>0 and sum(D(l['debit']) for l in lines)==gross,'journal amount mismatch')
            if kind=='PaymentPosted':
                pay=fetch(store,'account_payment',new['origin_payment_id'])
                require(pay['move_id']==k and D(pay['amount'])==gross and pay['currency_id']==new['currency_id'] and pay['state'] in ('paid','in_process') and pay['payment_type']=='inbound' and pay['partner_id']==new['partner_id'],'unsupported payment')
                require(sum(D(l['credit']) for l in lines if l['account_id']=='7')==gross and sum(D(l['debit']) for l in lines if l['account_id']=='49')==gross,'unsupported payment accounts')
                yield event(kind,pay['id'],posting=k,party=new['partner_id'],amount=number(gross),currency='EUR')
                continue
            net,tax=D(new['amount_untaxed']),D(new['amount_tax'])
            require(net+tax==gross,'tax mismatch')
            data=dict(party=new['partner_id'],currency='EUR',net=number(net),tax=number(tax),gross=number(gross))
            items=[dict(line=l['id'],product=l['product_id'],unit='each',quantity=number(l['quantity']),net=number(l['price_subtotal'])) for l in lines if l['display_type']=='product']
            require(items and all(i['product'] and D(i['quantity'])>0 for i in items) and
                    all(l['product_uom_id']=='1' for l in lines if l['display_type']=='product') and
                    sum(D(i['net']) for i in items)==net,'commercial items')
            require(sum(abs(D(l['debit'])-D(l['credit'])) for l in lines if l['display_type']=='tax')==tax,'tax lines')
            data['items']=items
            if kind=='CreditNotePosted':
                ref=fetch(store,'account_move',new['reversed_entry_id'])
                require(ref['move_type']=='out_invoice' and ref['state']=='posted' and ref['partner_id']==new['partner_id'],'unlinked credit')
                data['invoice']=ref['id']
            yield event(kind,k,**data)
            affected.add(k)
        if t!='account_partial_reconcile':continue
        if old and new:
            require(all(old[f]==new[f] for f in ('debit_move_id','credit_move_id','amount')),'allocation edited in place')
            continue
        if not (old or new):continue
        edge=new or old
        debit=fetch(store,'account_move_line',edge['debit_move_id'])
        credit=fetch(store,'account_move_line',edge['credit_move_id'])
        inv=fetch(store,'account_move',debit['move_id'])
        entry=fetch(store,'account_move',credit['move_id'])
        require(inv['move_type']=='out_invoice' and entry['move_type']=='entry' and entry['origin_payment_id'] and
                debit['account_id']==credit['account_id']=='7' and inv['partner_id']==entry['partner_id'] and D(edge['amount'])>0,'unsupported allocation endpoints')
        require(inv['state']==entry['state']==debit['parent_state']==credit['parent_state']=='posted','allocation needs posted endpoints')
        pay=fetch(store,'account_payment',entry['origin_payment_id'])
        amount=D(edge['amount'])
        require(pay['move_id']==entry['id'] and pay['partner_id']==inv['partner_id'] and
                pay['payment_type']=='inbound' and pay['state'] in ('paid','in_process') and
                pay['currency_id']==inv['currency_id']==entry['currency_id']=='125','payment identity')
        require(debit['display_type']=='payment_term' and D(debit['debit'])>=amount and
                D(debit['credit'])==0 and D(credit['credit'])>=amount and D(credit['debit'])==0,'allocation direction')
        affected.add(inv['id'])
        yield event('PaymentAllocated' if new else 'AllocationRemoved',k,invoice=inv['id'],
                    payment=entry['origin_payment_id'],debitLine=debit['id'],creditLine=credit['id'],
                    amount=number(edge['amount']),currency='EUR')
    for k in sorted(affected):
        doc=store.get('account_move',k)
        if doc['move_type']=='entry':continue
        terms=[l for l in store.children('account_move_line',k) if l['display_type']=='payment_term']
        require(len(terms)==1,'unsupported payment terms')
        due=D(doc['amount_residual'])
        require(abs(D(terms[0]['amount_residual']))==due,'inconsistent open amount')
        if doc['move_type']=='out_invoice':
            edges=store.children('account_partial_reconcile',terms[0]['id'])
            require(D(doc['amount_total'])-sum(D(e['amount']) for e in edges)==due,'missing allocation history')
        require(0<=due<=D(doc['amount_total']),'open balance range')
        expected='paid' if due==0 else 'not_paid' if due==D(doc['amount_total']) else 'partial'
        require(doc['payment_state']==expected,'coverage inconsistent with residual')
        yield event('OpenAmountChanged',k,amount=number(due),currency='EUR',
                    status={'paid':'covered','not_paid':'open','partial':'partial'}[doc['payment_state']])

def derive(store,before):
    changes=[(t,k,v,store.get(t,k)) for (t,k),v in before.items()]
    with localcontext() as ctx:
        ctx.prec=28
        ctx.traps[Inexact]=ctx.traps[Rounded]=True
        try:
            return list(physical(store,changes))+list(money(store,changes))
        except DecimalException as exc:
            raise EvidenceGap('unsupported precision') from exc
