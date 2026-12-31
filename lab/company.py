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

def one(m,domain,fields='id'):
    row,=rpc(m,'search_read',domain,fields=fields.split())
    return row
def write(m,key,**kw):assert rpc(m,'write',[key],kw)
eur,=rpc('res.currency','search',[['name','=','EUR']],context={'active_test':False})
write('res.currency',eur,active=True)
company={'name':'Alder Bench Works','currency_id':eur}
if version in ('13','15'):
    assert one('res.company',[],'chart_template_id')['chart_template_id'][0]==1
    picking=one('stock.picking.type',[['name','=','Receipts']])
    write('stock.picking.type',picking['id'],show_operations=True,show_reserved=True)
    company['country_id']=one('res.country',[['code','=','US']])['id']
else:
    assert one('res.company',[],'chart_template')['chart_template']=='generic_coa'
write('res.company',1,**company)
for key in rpc('product.pricelist','search',[]):write('product.pricelist',key,currency_id=eur)
if version=='18':
    bank=one('account.journal',[['type','=','bank']])
    for way,label in [('inbound','Outstanding Receipts'),('outbound','Outstanding Payments')]:
        target=one('account.account',[['name','=',label]])
        line=one('account.payment.method.line',[['journal_id','=',bank['id']],['payment_type','=',way]])
        write('account.payment.method.line',line['id'],payment_account_id=target['id'])
parties={}
tax={}
for use in ('sale','purchase'):
    k=one('account.tax',[['type_tax_use','=',use]],'amount')['id']
    write('account.tax',k,name='20%',amount=20)
    tax[use]=k
for name,term,field in [('Larch Components','30 Days','property_supplier_payment_term_id'),('North Quay Office','15 Days','property_payment_term_id'),('Stonebank Design','15 Days','property_payment_term_id')]:
    parties[name]=make('res.partner',name=name,is_company=True,**{field:one('account.payment.term',[['name','=',term]])['id']})
p=[]
for name,sku in zip(['Birch Panel','Folding Bracket','Rubber Foot','Boxed Stand'],'PBFS'):
    vals=dict(default_code=sku,type='product',taxes_id=[[6,0,[tax['sale']]]],supplier_taxes_id=[[6,0,[tax['purchase']]]],invoice_policy='delivery' if sku=='S' else 'order',purchase_method='receive',list_price=48 if sku=='S' else 1)
    if version=='18':del vals['type'];vals['is_storable']=True
    k=make('product.template',name=name,**vals)
    p.append(one('product.product',[['product_tmpl_id','=',k]])['id'])


bom=make('mrp.bom',product_tmpl_id=k,product_qty=1,consumption='flexible' if version=='13' else 'warning',
         bom_line_ids=[[0,0,dict(product_id=pid,product_qty=q)] for pid,q in zip(p,[1,1,4])])
print(json.dumps(dict(products=p,parties=parties,bom=bom,eur=eur)))
