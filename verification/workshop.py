# SPDX-License-Identifier: Apache-2.0
"""Challenge a completed run offline. Never rewrite its evidence."""
from decimal import Decimal
import copy
import json
from pathlib import Path
import sys

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'lab'))
import audit

def details(v,d,frames):
    # Reconcile line identities directly, including two equal quantities.
    rows={}
    for line in (d/'end.jsonl').read_bytes().splitlines():
        record=json.loads(line,parse_float=Decimal)
        row=record['row']
        rows.setdefault(record['table'],{})[str(row['id'])]=row
    messages=list(map(json.loads,(d/'cdc.jsonl').read_bytes().splitlines()))
    commits=[m for m in messages if m['op']=='C']
    assert len(commits)==len(frames)
    seen=set()
    field='qty_done' if v in ('13','15') else 'quantity'
    for m,f in zip(commits,frames):
        assert (f['transaction'],f['cursor'])==(str(m['xid']),str(m['end']))
        for e in f['events']:
            assert e['id']=='/'.join((f['source'],f['cursor'],e['type'],e['key']))
            for item in e['data'].get('items',[]):
                row=rows['account_move_line'][item['line']]
                assert str(row['move_id'])==e['key'] and str(row['product_id'])==item['product']
                assert row['quantity']==Decimal(item['quantity'])
            for item in e['data'].get('lines',[]):
                key=item['detail']
                assert key not in seen
                seen.add(key)
                row=rows['stock_move_line'][key]
                assert row[field]==Decimal(item['quantity'])
                assert [str(row[k]) for k in ('move_id','product_id','location_id','location_dest_id')]==[
                    item[k] for k in ('movement','product','origin','destination')]
                parent=rows['stock_move'][item['movement']]
                if e['type']=='GoodsReturned':
                    assert str(parent['origin_returned_move_id'])==item['returnedMovement']
    assert seen=={k for k,r in rows['stock_move_line'].items() if r['state']=='done' and r[field]>0}
    print(len(seen),'movement details tied to completed stock lines')

def main(v,d):
    if not __debug__ or v not in audit.plans:
        raise SystemExit('use unoptimized Python and a workshop version')
    assert (d/'events.jsonl').is_file()
    audit.check(d,v)
    frames=list(map(json.loads,(d/'events.jsonl').read_bytes().splitlines()))
    details(v,d,frames)
    if '--schema' in sys.argv:
        from jsonschema import Draft202012Validator
        schema=json.loads((root/'contracts/workshop-v1.schema.json').read_bytes())
        Draft202012Validator.check_schema(schema)
        check=Draft202012Validator(schema)
        for envelope in frames:check.validate(envelope)
        print(len(frames),'envelopes passed the contract schema')

    # Match the runner's recorded checkpoints to the actual order of the plan.
    plan=(root/'lab'/(v+'.steps')).read_text().replace(';;','\n').splitlines()
    marks=[x[5:] for x in plan if x.startswith('mark ')]
    if 'reverseBound' in plan:marks.insert(marks.index('undo'),'selected')
    actions=list(map(json.loads,(d/'actions.jsonl').read_bytes().splitlines()))
    assert not any('failed' in x for x in actions)
    assert marks==[x['mark'] for x in actions if 'mark' in x]
    assert all((d/(mark+'.jsonl')).is_file() for mark in marks)
    print(len(marks),'ordered checkpoints')

    for fault in ['planned feet','wrong payment','missing return','wrong reopening']:
        changed=copy.deepcopy(frames)
        def events(kind):
            return [x for f in changed for x in f['events'] if x['type']==kind]
        if fault=='planned feet':
            feet=str(json.loads((d/'intent.json').read_bytes())['products'][2])
            line=next(x for x in events('MaterialsConsumed')[0]['data']['lines'] if x['product']==feet)
            line['quantity']=str(int(line['quantity'])-audit.plans[v][4])
        elif fault=='wrong payment':
            removal,=events('AllocationRemoved')
            payments=events('PaymentPosted')
            removal['data']['payment']=next(p['key'] for p in payments if p['key']!=removal['data']['payment'])
        elif fault=='missing return':
            for f in changed:f['events']=[e for e in f['events'] if e['type']!='GoodsReturned']
        else:
            invoice,=events('InvoicePosted')
            changes=[x for x in events('OpenAmountChanged') if x['key']==invoice['key']]
            changes[-2]['data']['amount']='0'
        try:audit.verify(d,v,changed)
        except AssertionError:print('Rejected',fault)
        else:raise AssertionError('undetected '+fault)

if __name__=='__main__':main(sys.argv[1],Path(sys.argv[2]))