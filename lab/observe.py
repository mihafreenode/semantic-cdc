# SPDX-License-Identifier: Apache-2.0
import json,re,subprocess
import pg
db='workshop'
def state(snapshot=''):
    q="begin isolation level repeatable read read only;"
    if snapshot:q+=f"set transaction snapshot '{snapshot}';"
    q+="""select json_build_object('orders',(select json_agg(json_build_array(id,partner_id,state,name) order by id) from purchase_order),
    'lines',(select json_agg(json_build_array(id,order_id,product_id,product_qty) order by id) from purchase_order_line));commit;"""
    return json.loads(pg.sql(db,q))
def enroll(container,d):
    pg.sql(db,'create publication obs_pub for table purchase_order (id,partner_id,state,name), purchase_order_line (id,order_id,product_id,product_qty)')
    with subprocess.Popen(['docker','exec','-i',container,'psql','-XqAt','-v','ON_ERROR_STOP=1','-U','postgres','-d','dbname=workshop replication=database'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as p:
        p.stdin.write("CREATE_REPLICATION_SLOT obs_slot LOGICAL pgoutput (SNAPSHOT 'export');\n")
        p.stdin.flush()
        slot,pos,snap,plugin=p.stdout.readline().strip().split('|')
        assert slot=='obs_slot' and plugin=='pgoutput' and re.fullmatch('[0-9A-F-]+',snap)
        assert re.fullmatch('[0-9A-F]+/[0-9A-F]+',pos)
        initial=state(snap)
        (d/'initial.json').write_text(json.dumps(dict(start=pos,state=initial)))
        p.stdin.close()
    assert p.returncode==0
def finish(d):
    from reconstruct import verify
    info=json.loads((d/'initial.json').read_text())
    assert pg.sql(db,"select confirmed_flush_lsn from pg_replication_slots where slot_name='obs_slot'")==info['start']
    (d/'final.json').write_text(json.dumps(state()))
    pg.capture(db,d)
    result=verify(d)
    (d/'events.jsonl').write_bytes((json.dumps(result,sort_keys=True)+'\n').encode())
    print(json.dumps(result,sort_keys=True))
