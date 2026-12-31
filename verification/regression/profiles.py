# SPDX-License-Identifier: Apache-2.0
"""Exercise all four archived projections in separate interpreters."""
import sys,tempfile,subprocess,json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'examples'))
from receipt import exercise,changes
for v in [13,15,17,18]:
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        expected=json.loads(exercise(folder))
        batch=changes()
        if v<17:
            for r in batch:
                if r.get('table')=='stock_move_line':
                    a=r['after']
                    a['qty_done']=a.pop('quantity')
                if r.get('table')=='stock_move':
                    a=r['after']
                    a['product_qty']=a['product_uom_qty']=a.pop('quantity')
        (folder/'cdc.jsonl').write_text(''.join(json.dumps(m)+'\n' for m in batch))
        cmd=[sys.executable,'-B',root/'integration/historical'/('v'+str(v))/'adapter.py',folder,'sample',folder/'replay.sqlite']
        for _ in range(2):
            assert json.loads(subprocess.check_output(cmd))==expected
        print(v,'synthetic receipt and redelivery matched')
