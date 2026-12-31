# SPDX-License-Identifier: Apache-2.0
import itertools,json
from pathlib import Path
snapshots=json.loads(Path(__file__).with_name('phase11.json').read_text())
fields=[['id', 'qty_invoiced', 'product_uom_qty', 'qty_delivered'], ['id', 'state', 'amount_total', 'amount_residual'], ['id', 'move_id', 'amount'], ['id', 'move_id', 'debit', 'credit'], ['id', 'credit_move_id', 'debit_move_id', 'amount']]
def finite():
    # Assume exactly three cumulative quantity roles and only draft versus post recognition.
    cols0='dac'
    worlds=list(itertools.product(itertools.permutations(range(3)),['draft','post']))
    for m,shipped in [('full',15),('reserved',0),('shipone',11),('dispatched',15),('draft',15)]:
        row=snapshots[m][0][0][1:]
        worlds=[(p,mode) for p,mode in worlds if [row[j] for j in p]==[15,shipped,15 if m=='full' or (m=='draft' and mode=='draft') else 0]]
        print(m,len(worlds))
    assert len(worlds)==1
    # Alternative time of recognition can still be an unobserved action in the same interval.
    # Equal registrations can swap debit/credit labels globally without changing unlabeled incidence.
    for i in [3,4]:
        roles=fields[i]
        print('unlabelled pair orientations',len(list(itertools.permutations(roles[2:4] if i==3 else roles[1:3]))))
    # No correction is observed in AB. All combinations fit those windows.
    models=list(itertools.product(('survive','rebuild'),('new','reuse'),('symmetric','ordinal-sensitive')))
    assert len(models)==8
    print('Correction hypotheses AB',len(models),'AC',len([m for m in models if m[:2]==('survive','new')]))
if __name__=='__main__':
    finite()
