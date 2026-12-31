# SPDX-License-Identifier: Apache-2.0
"""Recompute finite analyses and historical rule predictions without any services."""
from pathlib import Path
import csv,hashlib,json,sys,subprocess
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'verification'))
from replay import predict,compare

def run():
    if not __debug__:raise SystemExit('enable assertions')
    def execute(f):return subprocess.check_output([sys.executable,'-IB',here/f]).strip()
    q=json.loads(execute('quantities.py'))
    print('Phase 3',q['candidates'],'quantity contrasts',q['surviving_ties'],'ties after refinement')
    for phase in ('p13','p14','p15'):
        raw=execute(phase+'/analyse.py')
        assert hashlib.sha256(raw).hexdigest()==(here/phase/'expected.sha256').read_text().strip(),phase
        print(phase,len(json.loads(raw)),'evidence packages, frozen analysis matched')
    root=here.parent/'research/scorecards'
    def rows(name):
        with (root/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
    for phase in (14,15):
        for r in rows(str(phase)+'-forecasts.csv'):
            if r['role']=='investigator' and r['domain']=='price' and r.get('group')=='C' and r['actual']!=r['prediction']:
                print('P14 miss',r['confidence'],r['prediction'],'vs',r['actual'])
    curves=rows('16-curves.csv')
    for domain in ('price','factory'):
        history={}
        def data(s):return json.loads((here/'p16'/(domain+s+'.json')).read_text())
        archive=data('')
        tests=data('-validation')
        final={}
        for r in curves:
            if r['domain']!=domain:continue
            rule=json.loads(r['rule'])
            target='header' if domain=='price' else 'observed'
            pairs=[(predict(rule,t),t[target]) for t in tests]
            assert sum(a==b for a,b in pairs)==int(r['exact'])
            assert sum(i==j for a,b in pairs for i,j in zip(a,b))==int(r['fields'])
            role=r['role']
            keys=history.setdefault(role,['1','2'] if domain=='price' else ['N3'])
            if int(r['joint']):
                for peer,seen in history.items():
                    if peer[0]==role[0]:keys.extend(k for k in seen if k not in keys)
            result=compare(rule,{k:archive[k] for k in keys})
            assert sorted(result['wrong'])==sorted(json.loads(r['counterexamples']))
            if r['read'] in archive:keys.append(r['read'])
            if r['read']=='STOP' and (role[0] in 'AB' or int(r['joint'])):final[role[0]]=r['exact']
        print('P16',domain,'exact A B C D',*(final[k] for k in 'ABCD'))
if __name__=='__main__':run()
