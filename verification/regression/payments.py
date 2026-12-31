# SPDX-License-Identifier: Apache-2.0
"""Synthetic normalized frames, no database or outside data required."""
from pathlib import Path
import tempfile,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'examples'))
from receipt import exercise,Store,EvidenceGap

def apply(store, changes):
    pos=store.position()+10
    batch=[dict(op='B',final=pos)]
    for op,t,r in changes:
        x=dict(op=op,table=t)
        x['before' if op=='D' else 'after']=dict(r,company_id='1')
        batch.append(x)
    batch.append(dict(op='C',commit=pos,end=pos+1))
    store.apply([dict(r,ordinal=i,xid=pos) for i,r in enumerate(batch)],store.position())
    return json.loads(list(store.export())[-1])['events']

def case(folder,posted,rewrite):
    exercise(folder)
    s=Store(folder/'case.sqlite','test',folder)
    doc='account_move'
    line='account_move_line'
    link='account_partial_reconcile'
    common=dict(partner_id='3',currency_id='125',amount_total='10',amount_untaxed='10',amount_tax='0',reversed_entry_id=None,amount_residual='0',payment_state='paid')
    invoice=dict(common,id='11',move_type='out_invoice',name='INV',state='posted')
    state='posted' if posted else 'draft'
    entry=dict(common,id='22',name='PAY',move_type='entry',origin_payment_id='1',state=state)
    term=dict(id='31',move_id='11',display_type='payment_term',parent_state='posted',debit='10',credit='0',account_id='7',amount_residual='0',product_id=None,quantity='0',product_uom_id=None)
    product=dict(term,id='32',account_id='8',display_type='product',credit='10',debit='0',product_id='1',quantity='1',product_uom_id='1',price_subtotal='10')
    credit=dict(term,id='33',parent_state=state,move_id='22',display_type='other',debit='0',credit='10')
    debit=dict(credit,id='34',account_id='49',credit='0',debit='10')
    edge=dict(id='55',debit_move_id='31',credit_move_id='33',amount='10')
    ins=[(doc,invoice),(doc,entry),(line,term),(line,product),(line,credit),(line,debit),(link,edge)]
    if posted:
        ins.append(('account_payment',dict(id='1',partner_id='3',move_id='22',amount='10',payment_type='inbound',state='paid',currency_id='125')))
    try:a=apply(s,[('I',t,v) for t,v in ins])
    except EvidenceGap as err:
        assert not posted and str(err)=='allocation needs posted endpoints'
        assert s.position()==1
        s.close()
        return
    assert posted
    print(state,'payment exists',bool(s.get('account_payment','1')),[(x['type'],x['data'].get('payment')) for x in a])
    if posted:
        try:b=apply(s,[('U',doc,dict(entry,origin_payment_id='2' if rewrite else '1')),('D',link,edge),('U',line,dict(term,amount_residual='10')),('U',doc,dict(invoice,amount_residual='10',payment_state='not_paid'))])
        except EvidenceGap as err:
            assert rewrite and str(err)=='payment origin changed' and s.position()==12
            s.close()
            return
        assert not rewrite and [x['data']['payment'] for x in a+b if x['key']=='55']==['1','1']
        print('same edge',[(x['type'],x['key'],x['data'].get('payment')) for x in a+b if x['key']=='55'])
    s.close()

for flag,rewrite in [(False,False),(True,True),(True,False)]:
    with tempfile.TemporaryDirectory() as tmp:case(Path(tmp),flag,rewrite)
