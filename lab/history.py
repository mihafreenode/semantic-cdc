# SPDX-License-Identifier: Apache-2.0
import json,re,subprocess
import pg
db='workshop'

tables='stock_picking stock_move stock_move_line stock_quant mrp_production account_move account_move_line account_payment account_partial_reconcile purchase_order purchase_order_line sale_order sale_order_line'.split()

def state(snapshot=''):
    q="begin isolation level repeatable read read only;"
    if snapshot:q+=f"set transaction snapshot '{snapshot}';"
    for t in tables:
        q+=f"select json_build_object('table','{t}','row',row_to_json(x)) from {t} x order by id;"
    return pg.sql(db,q+'commit;')

def enroll(container,d):
    pg.sql(db,'create publication obs_pub for table '+','.join(tables))
    covered=pg.sql(db,"select tablename from pg_publication_tables where pubname='obs_pub' and schemaname='public'").splitlines()
    assert sorted(covered)==sorted(tables)
    (d/'coverage.jsonl').write_bytes(b''.join((json.dumps(dict(name=t,eligible=True))+'\n').encode() for t in covered))
    with subprocess.Popen(['docker','exec','-i',container,'psql','-XqAt','-v','ON_ERROR_STOP=1','-U','postgres','-d','dbname=workshop replication=database'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as p:
        p.stdin.write("CREATE_REPLICATION_SLOT obs_slot LOGICAL pgoutput (SNAPSHOT 'export');\n")
        p.stdin.flush()
        slot,pos,snap,plugin=p.stdout.readline().strip().split('|')
        assert slot=='obs_slot' and plugin=='pgoutput' and re.fullmatch('[0-9A-F-]+',snap)
        assert re.fullmatch('[0-9A-F]+/[0-9A-F]+',pos)

        assert not state(snap),'expected empty workshop opening'
        (d/'initial.jsonl').write_bytes((json.dumps(dict(pos=pos))+'\n').encode())
        (d/'start').write_text(pos)
        p.stdin.close()
    assert p.returncode==0

def finish(d,v):
    assert pg.sql(db,"select confirmed_flush_lsn from pg_replication_slots where slot_name='obs_slot'")== (d/'start').read_text()
    (d/'end.jsonl').write_bytes(state().encode())
    messages=pg.capture(db,d)
    # Independent second peek. Compare each binary message to the saved frame count,
    # including transaction delimiters, with the application stopped.
    sql="""select count(*),count(*) filter(where get_byte(data,0)=66),
        count(*) filter(where get_byte(data,0)=67)
        from pg_logical_slot_peek_binary_changes('obs_slot',NULL,NULL,'proto_version','1','publication_names','obs_pub')"""
    counts=list(map(int,pg.sql(db,sql).split('|')))
    assert counts==[len(messages),sum(x['op']=='B' for x in messages),sum(x['op']=='C' for x in messages)]
    (d/'counts.json').write_text(json.dumps(counts))
    import audit
    files=[*d.glob('*.jsonl'),*d.glob('*.json'),d/'start']
    (d/'seal.json').write_text(json.dumps({f.name:audit.digest(f) for f in files}))
    audit.check(d,v)

if __name__=='__main__':
    import sys
    from pathlib import Path
    d,mark,v=sys.argv[1:]
    path=Path(d)/(mark+'.jsonl')
    with path.open('xb') as f:f.write(state().encode())
    if mark=='full' and v in ('13','15'):
        rows=[json.loads(line) for line in path.read_bytes().splitlines()]
        def one(table,**kw):
            row,=[r['row'] for r in rows if r['table']==table and all(r['row'][k]==a for k,a in kw.items())]
            return row
        key=1 if v=='13' else 2
        payment=one('account_payment',id=key)
        move=one('account_move',name=payment['move_name']) if v=='13' else one('account_move',id=payment['move_id'])
        invoice=one('account_move',**{('type' if v=='13' else 'move_type'):'out_invoice'})
        cr=one('account_move_line',move_id=move['id'],credit=payment['amount'])
        edge=one('account_partial_reconcile',credit_move_id=cr['id'])
        assert edge['amount']==payment['amount']==(225 if v=='13' else 432)
        assert one('account_move_line',id=edge['debit_move_id'])['move_id']==invoice['id']
        binding=[move['name']+' ('+invoice['name']+')',format(payment['amount'],'.2f')+' €',edge['id'],cr['id'],move['id']]
        (Path(d)/'binding.json').write_text(json.dumps(binding))
