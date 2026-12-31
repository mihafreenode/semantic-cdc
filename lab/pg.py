# SPDX-License-Identifier: Apache-2.0
"""Isolated observer. Binary pgoutput protocol v1. No application mappings."""
import json,struct,subprocess,sys,os,pathlib,hashlib
P=pathlib.Path
def sql(db,q,user="postgres"):
    cmd=["docker","exec","-i",os.environ["LAB_DB_CONTAINER"],"psql","-XqAt","-v","ON_ERROR_STOP=1","-U",user,"-d",db]
    return subprocess.run(cmd,input=q,encoding="utf-8",stdout=subprocess.PIPE,check=True).stdout.strip()
class Reader:
    def __init__(self,x):self.x=x;self.i=0
    def read(self,n):
        self.i+=n
        assert self.i<=len(self.x)
        return self.x[self.i-n:self.i]
    def u(self,n=4):return int.from_bytes(self.read(n),'big')
    def s(self):return self.read(self.x.index(0,self.i)-self.i+1)[:-1].decode()
    def char(self):return self.read(1).decode()
    def tup(self,names):
        assert self.u(2)==len(names)
        r={}
        for name in names:
            k=self.char()
            if k=='n':r[name]=None
            elif k=='u':r[name]={'unchanged_toast':True}
            elif k=='t':r[name]=self.read(self.u()).decode()
            else:raise ValueError(k)
        return r
def decode(rows):
    rel={};xid=None
    for line in rows:
        lsn,raw=line.split('|')
        r=Reader(bytes.fromhex(raw)); k=r.char(); a=dict(lsn=lsn,op=k)
        if k=='B':
            assert xid is None
            a.update(final=r.u(8),time=r.u(8));xid=r.u();i=0
        elif k=='C':a.update(flags=r.u(1),commit=r.u(8),end=r.u(8),time=r.u(8))
        elif k=='R':
            oid=r.u()
            a.update(oid=oid,schema=r.s(),table=r.s(),identity=r.char())
            a['columns']=[(r.u(1),r.s(),r.u(),r.u()) for _ in range(r.u(2))]
            rel[oid]=(a['table'],[c[1] for c in a['columns']])
        elif k in 'IUD':
            oid=r.u();table,names=rel[oid];a.update(table=table,oid=oid)
            t=r.char()
            if t in 'KO':
                a['before_kind']=t;a['before']=r.tup(names)
                if k=='U':t=r.char()
            if k!='D':
                assert t=='N';a['after']=r.tup(names)
        elif k=='T':
            count=r.u();a.update(flags=r.u(1),tables=[r.u() for _ in range(count)])
        elif k=='Y':a.update(oid=r.u(),schema=r.s(),type=r.s())
        else:raise ValueError(k)
        assert r.i==len(r.x) and xid is not None
        yield dict(a,xid=xid,ordinal=i)
        i+=1
        if k=='C':xid=None
    assert xid is None
def capture(db,d):
    q="""select lsn,encode(data,'hex') from pg_logical_slot_peek_binary_changes('obs_slot',NULL,NULL,'proto_version','1','publication_names','obs_pub')"""
    records=list(decode(sql(db,q).splitlines()))
    path=d/'cdc.jsonl'
    with path.with_suffix('.tmp').open('w') as f:
        for a in records:f.write(json.dumps(a,separators=(',',':'))+'\n')
        f.flush();os.fsync(f.fileno())
    path.with_suffix('.tmp').replace(path)
    print(len(records),'messages',sum(r['op']=='C' for r in records),'commits')
    return records
if __name__=='__main__':
    op,db,d=sys.argv[1:]
    {'capture':capture}[op](db,P(d))
