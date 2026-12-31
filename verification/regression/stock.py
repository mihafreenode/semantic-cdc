# SPDX-License-Identifier: Apache-2.0
import tempfile,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'examples'))
from receipt import exercise,Store,EvidenceGap,changes
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    exercise(folder)
    s=Store(folder/'case.sqlite','extra',folder)
    def reject(batch,why):
        pos=s.position()
        try:s.apply(batch,pos)
        except EvidenceGap as exc:
            assert why in str(exc) and pos==s.position()
        else:raise AssertionError(why)
    reject(changes('10.0000000000000000000000000001'),'precision')
    bad=changes()
    bad[1]['after']['partner_id']='not numeric'
    reject(bad,'identifier')
    s.apply(changes(),1)
    party=dict(changes()[1]['after'],partner_id='99')
    reject([dict(op='B',final=30,xid=2,ordinal=0),dict(op='U',table='stock_picking',after=party,xid=2,ordinal=1),dict(op='C',commit=30,end=31,xid=2,ordinal=2)],'edited')
    s.close()
    print('Precision, identity and post-completion rewrite controls passed')
