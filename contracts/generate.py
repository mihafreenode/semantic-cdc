# SPDX-License-Identifier: Apache-2.0
"""Generate the consumer schema. No source-specific field names."""
import json
from pathlib import Path
ID={'type':'string','pattern':'^[0-9]+$'}
nullable={'anyOf':[ID,{'type':'null'}]}
decimal={'type':'string','pattern':r'^-?(0|[1-9][0-9]*)(\.[0-9]*[1-9])?$'}
source={'type':'string','pattern':'^[A-Za-z0-9_-]{1,80}$'}
def obj(**kw):
    return {'type':'object','additionalProperties':False,'properties':kw,'required':list(kw)}
line=obj(detail=ID,movement=ID,product=ID,quantity=decimal,unit={'const':'each'},origin=ID,
         destination=ID,purchaseLine=nullable,salesLine=nullable,returnedMovement=nullable)
lines={'type':'array','minItems':1,'items':line}
eur={'const':'EUR'}
commercial=dict(party=ID,currency=eur,net=decimal,tax=decimal,gross=decimal,
                items={'type':'array','minItems':1,'items':obj(line=ID,product=ID,unit={'const':'each'},quantity=decimal,net=decimal)})
transfer=obj(lines=lines,priorTransfer=nullable,party=nullable)
factory=obj(lines=lines,productionGroup=ID,sequence=ID)
allocation=obj(invoice=ID,payment=ID,debitLine=ID,creditLine=ID,amount=decimal,currency=eur)
payloads=dict(GoodsReceived=transfer,GoodsDelivered=transfer,GoodsReturned=transfer,
    MaterialsConsumed=factory,ProductionCompleted=factory,
    StockChanged=obj(product=ID,location=ID,delta=decimal,unit={'const':'each'}),
    InvoicePosted=obj(**commercial),SupplierBillPosted=obj(**commercial),
    CreditNotePosted=obj(**commercial,invoice=ID),
    PaymentPosted=obj(posting=ID,party=ID,amount=decimal,currency=eur),
    PaymentAllocated=allocation,AllocationRemoved=allocation,
    OpenAmountChanged=obj(amount=decimal,currency=eur,status={'enum':['open','partial','covered']}))
types=[obj(id={'type':'string','pattern':r'^[A-Za-z0-9_-]+/[0-9]+/'+t+r'/[0-9]+$'},
           type={'const':t},key=ID,data={'$ref':'#/$defs/'+t}) for t in payloads]
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','$defs':payloads,
        **obj(contract={'const':'workshop/1'},source=source,cursor=ID,previous=ID,
              transaction=ID,events={'type':'array','items':{'oneOf':types}})}

if __name__=='__main__':print(json.dumps(schema,indent=2))
