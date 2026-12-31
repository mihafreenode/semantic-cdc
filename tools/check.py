# SPDX-License-Identifier: Apache-2.0
"""Run the offline release gates, without Docker, ERP or private evidence."""
from pathlib import Path
import subprocess,sys,json,shutil,tempfile
root=Path(__file__).resolve().parents[1]
def run(*args,output=False):
    return subprocess.run([sys.executable,'-E','-s','-B',*args],cwd=root,check=True,stdout=subprocess.PIPE if output else None).stdout
if not __debug__:raise SystemExit('enable assertions')
run('tools/render.py','--check')
run('tools/check_readme.py')
run('verification/check.py',*sys.argv[1:])
assert json.loads(run('contracts/generate.py',output=True))==json.loads((root/'contracts/workshop-v1.schema.json').read_text())
for name in ['design6','design10','masked','contrast']:
    run('experiments/'+name+'.py')
run('verification/historical/binding.py')
run('verification/historical/guards.py')
run('verification/historical/prefix.py')
for script in ('profiles','payments','stock'):
    run('verification/regression/'+script+'.py')
run('experiments/reproduce.py')
sys.path.insert(0,str(root/'lab'))
from reconstruct import verify
for v in [13,15,17,18]:
    d=root/'examples'/('purchase-'+str(v))
    actual=verify(d)
    assert actual==json.loads((d/'events.jsonl').read_text())
    print(v,actual['type'],'verified from sanitized pgoutput projection')
    for fault in ('change','gap','duplicate','incomplete'):
        with tempfile.TemporaryDirectory() as tmp:
            sample=Path(tmp)/'trial'
            shutil.copytree(d,sample)
            stream=sample/'cdc.jsonl'
            frames=list(map(json.loads,stream.read_text().splitlines()))
            if fault=='change':
                next(f for f in frames if f.get('table')=='purchase_order_line' and f['op']=='U')['after']['product_qty']='13'
            elif fault=='gap':del frames[2]
            elif fault=='duplicate':frames+=frames.copy()
            else:frames.pop()
            stream.write_text(''.join(json.dumps(f)+'\n' for f in frames))
            try:verify(sample)
            except AssertionError:continue
            raise AssertionError(fault)
print('Offline suite passed.')
