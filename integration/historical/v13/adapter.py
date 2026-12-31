# SPDX-License-Identifier: Apache-2.0
# Historical comparison only. Synthetic empty opening. See limitations.
"""One source epoch per SQLite store. Only committed frames may update the outbox."""
import argparse
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path
from semantics import derive, require, EvidenceGap, TABLES

PROFILE = '13.0.20221005-workshop-7'
BASE = hashlib.sha256(b'').hexdigest()
PARENT = {'stock_move_line':'move_id','account_move_line':'move_id',
          'account_partial_reconcile':'debit_move_id'}

def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',',':'), allow_nan=False)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def frames(lines):
    batch=[]
    for line in lines:
        r=json.loads(line)
        require((r['op']=='B') == (not batch), 'missing or nested begin')
        batch.append(r)
        if r['op']=='C':
            yield batch
            batch=[]
    require(not batch,'unfinished transaction')

class Store:
    def __init__(self,path,source,fixture):
        require(re.fullmatch(r'[A-Za-z0-9_-]{1,80}',source),'invalid source epoch')
        self.source=source
        fixture=Path(fixture)
        initial=(fixture/'initial.jsonl').read_bytes()
        header,_,body=initial.partition(b'\n')
        require(digest(body)==BASE,'unapproved baseline')
        pos=json.loads(header)['pos']
        require((fixture/'start').read_text().strip()==pos,'baseline and slot mismatch')
        eligible=[json.loads(line) for line in (fixture/'coverage.jsonl').read_text().splitlines()]
        require(TABLES <= {r['name'] for r in eligible if r['eligible']},'missing publication coverage')
        self.db=sqlite3.connect(path)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS epoch(source TEXT PRIMARY KEY, baseline TEXT, profile TEXT, position INTEGER);
        CREATE TABLE IF NOT EXISTS facts(kind TEXT, id TEXT, parent TEXT, value TEXT, PRIMARY KEY(kind,id));
        CREATE INDEX IF NOT EXISTS children ON facts(kind,parent);
        CREATE TABLE IF NOT EXISTS outbox(position INTEGER PRIMARY KEY, fingerprint TEXT NOT NULL, envelope TEXT NOT NULL);
        """)
        baseline=digest(initial)
        meta=self.db.execute('SELECT source,baseline,profile FROM epoch').fetchone()
        if meta:
            require(meta==(source,baseline,PROFILE),'wrong epoch, baseline or profile')
        else:
            hi,lo=pos.split('/')
            with self.db:
                self.db.execute('INSERT INTO epoch VALUES(?,?,?,?)',(source,baseline,PROFILE,int(hi,16)*2**32+int(lo,16)))

    def get(self,t,k):
        hit=self.db.execute('SELECT value FROM facts WHERE kind=? AND id=?',(t,str(k))).fetchone()
        return json.loads(hit[0]) if hit else None

    def children(self,t,k):
        return [json.loads(v) for v, in self.db.execute(
            'SELECT value FROM facts WHERE kind=? AND parent=? ORDER BY CAST(id AS INTEGER)',(t,str(k)))]

    def position(self):
        return self.db.execute('SELECT position FROM epoch').fetchone()[0]

    def apply(self,batch,previous,failpoint=None):
        begin,end=batch[0],batch[-1]
        require(begin['op']=='B' and end['op']=='C' and begin['final']==end['commit']<end['end'],'commit framing')
        pos=end['end']
        fingerprint=digest(encode([previous,batch]).encode())
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            seen=self.db.execute('SELECT fingerprint FROM outbox WHERE position=?',(pos,)).fetchone()
            if seen:
                require(seen[0]==fingerprint,'conflicting redelivery')
                return False
            require(previous==self.position() and previous<=end['commit'],'discontinuous or stale source cursor')
            before={}
            for i,r in enumerate(batch):
                op=r['op']
                require(r['ordinal']==i and r['xid']==end['xid'],'lost or reordered frame')
                if i in (0,len(batch)-1) or op in ('R','Y'):continue
                require(op in ('I','U','D'),'unsupported frame or truncate')
                t=r['table']
                if t not in TABLES:continue
                v=r['before'] if op=='D' else r['after']
                k=v['id']
                require(isinstance(k,str) and k.isdigit(),'invalid primary key')
                old=self.get(t,k)
                require((old is None)==(op=='I'),'missing prior or duplicate insert: '+t)
                before.setdefault((t,k),old)
                if op=='D':
                    self.db.execute('DELETE FROM facts WHERE kind=? AND id=?',(t,k))
                else:
                    self.db.execute('INSERT OR REPLACE INTO facts VALUES(?,?,?,?)',
                                    (t,k,v.get(PARENT.get(t)),encode(v)))
            for t,k in before:
                v=self.get(t,k)
                if not v:continue
                if t=='account_payment':
                    links=[json.loads(r[0]) for r in self.db.execute("SELECT value FROM facts WHERE kind='account_move_line'") if json.loads(r[0])['payment_id']==k]
                    if v['state']=='draft':
                        require(not links and not v['move_name'],'linked draft payment')
                        continue
                    require(len(links)==2 and len({l['move_id'] for l in links})==1 and v['state']=='posted','payment witnesses')
                    posting=self.get('account_move',links[0]['move_id'])
                    require(posting and posting['company_id']=='1' and posting['name']==v['move_name'] and posting['state']=='posted','payment link')
                elif t!='stock_quant' or v['location_id']=='8':
                    require(v['company_id']=='1','unexpected company: '+t)
                if t in PARENT and t!='account_payment':require(v[PARENT[t]] or (
                    t=='stock_move_line' and v['state'] is None and
                    (self.get('stock_picking',v['picking_id']) or {}).get('state')=='assigned'
                ),'missing parent')
            if any(t=='mrp_production' for t,k in before):
                groups=[json.loads(r[0])['procurement_group_id'] for r in self.db.execute("SELECT value FROM facts WHERE kind='mrp_production'")]
                require(all(groups) and len(groups)==len(set(groups)),'unsupported family')
            events=derive(self,before)
            for e in events:
                e['id']='/'.join([self.source,str(pos),e['type'],e['key']])
            require(len({e['id'] for e in events})==len(events),'event collision')
            out=dict(contract='workshop/1',source=self.source,previous=str(previous),
                     cursor=str(pos),transaction=str(end['xid']),events=events)
            self.db.execute('INSERT INTO outbox VALUES(?,?,?)',(pos,fingerprint,encode(out)))
            self.db.execute('UPDATE epoch SET position=?',(pos,))
            if failpoint:failpoint()
        return True

    def export(self,after=0):
        for row, in self.db.execute('SELECT envelope FROM outbox WHERE position>? ORDER BY position',(after,)):
            yield row

    def close(self):
        self.db.close()

def replay(store,folder):
    hi,lo=(Path(folder)/'start').read_text().strip().split('/')
    prev=int(hi,16)*2**32+int(lo,16)
    with (Path(folder)/'cdc.jsonl').open(encoding='utf-8') as f:
        for batch in frames(f):
            store.apply(batch,prev)
            prev=batch[-1]['end']
    require(prev==store.position(),'input ends before durable cursor')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capture',type=Path)
    parser.add_argument('epoch')
    parser.add_argument('database')
    parser.add_argument('--after',type=int,default=0)
    args=parser.parse_args()
    store=None
    try:
        store=Store(args.database,args.epoch,args.capture)
        replay(store,args.capture)
        for row in store.export(args.after):print(row)
    except (EvidenceGap,KeyError,ValueError,TypeError,ArithmeticError,OSError,sqlite3.Error) as exc:
        print(encode(dict(error='processing_blocked',reason=str(exc),resume=str(store.position()) if store else None)),file=sys.stderr)
        return 2
    finally:
        if store:store.close()
    return 0

if __name__=='__main__':sys.exit(main())
