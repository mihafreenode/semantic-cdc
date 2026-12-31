# SPDX-License-Identifier: Apache-2.0
# Runs inside the new disposable application container, before the relay starts.
import json,sys,time,datetime
from xmlrpc.client import ServerProxy,Fault
base='http://127.0.0.1:8069/xmlrpc/2/'
version,secret=json.loads(sys.stdin.readline())
user='admin'
def login(password):return ServerProxy(base+'common').authenticate('workshop',user,password,{})
for attempt in range(360):
    try:
        uid=login(user)
        if uid:
            time.sleep(3)
            if login(user)==uid:break
    except Exception:pass
    time.sleep(2)
else:raise SystemExit('application not ready')
password=user
def rpc(m,op,*args,**kw):
    try:return ServerProxy(base+'object').execute_kw('workshop',uid,password,m,op,args,kw)
    except Fault:raise SystemExit('fixture refused '+m+' '+op)
rpc('res.users','write',[uid],{'password':secret})
password=secret
assert login(secret)==uid
def make(model,**values):return rpc(model,'create',values)
partner=make('res.partner',name='Larch Components',is_company=True)
items=[]
for code,name,qty,cost in [('P','Birch Panel',12,12),('B','Folding Bracket',12,4),('F','Rubber Foot',48,1)]:
    mode={'is_storable':True} if version=='18' else {'type':'product'}
    key=make('product.product',name=name,default_code=code,**mode)
    items.append([key,name,qty,cost])
date=datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
lines=[[0,0,dict(name=n,product_id=k,product_qty=q,price_unit=c,product_uom=1,date_planned=date)] for k,n,q,c in items]
order=make('purchase.order',partner_id=partner,order_line=lines)
row=rpc('purchase.order','read',[order],fields=['name','state'])[0]
assert row['state']=='draft'
print(json.dumps(dict(id=order,name=row['name'],partner=partner,items=items)))
