# SPDX-License-Identifier: Apache-2.0
"""Provision a unique project. No existing database names or Compose stack accepted."""
import json,sys,secrets,os,subprocess,re
from pathlib import Path
import pg,build

root=Path(__file__).resolve().parent
def run(*cmd,data=None):
    return subprocess.run(cmd,input=data,text=True,stdout=subprocess.PIPE,check=True,timeout=1000).stdout.strip()
def compose(*args):
    return run('docker','compose','-p',project,'-f',str(root/'workshop.yaml'),*args)
def main(v,d):
    global project
    if not __debug__ or v not in ('13','15','17','18'):raise SystemExit('use unoptimized Python and a supported profile')
    os.environ["PYTHONUTF8"]="1"
    d.mkdir(parents=True,exist_ok=False)
    project='scdc'+secrets.token_hex(6)
    os.environ['LAB_IMAGE']=build.image(v)
    os.environ['RELAY_CODE']=(root/'forward.py').read_text()
    os.environ['LAB_MODULES']='l10n_generic_coa' if v in ('13','15') else 'base,sale_management,purchase_stock,mrp,account,stock_account'
    ident=run('docker','image','inspect',os.environ['LAB_IMAGE'],'--format','{{.Id}}')
    print('Project',project,'image',ident,flush=True)
    (d/'run.json').write_text(json.dumps(dict(profile=v,image=ident,project=project)))
    try:
        compose('up','--wait','db')
        db=os.environ['LAB_DB_CONTAINER']=compose('ps','-q','db')
        run('docker','exec',db,'createuser','-U','postgres','-S','-D','-R','atelier')
        run('docker','exec',db,'createdb','-U','postgres','-O','atelier','workshop')
        if v in ('13','15'):
            compose('run','--rm','--no-deps','app','--db_host=db','--db_user=atelier','-d','workshop',
                    '--without-demo=all','--max-cron-threads=0','--log-level=critical','--stop-after-init',
                    '-i','base,sale_management,purchase_stock,mrp,account,stock_account')
        compose('up','-d','app')
        app=compose('ps','-q','app')
        secret=secrets.token_urlsafe(27)
        fixture=json.loads(run('docker','exec','-i',app,'python3','-B','-c',(root/'company.py').read_text(),data=json.dumps([v,secret])+'\n'))
        (d/'intent.json').write_text(json.dumps(fixture))
        print('Company ready',fixture,flush=True)
        from history import enroll,finish
        enroll(db,d)
        compose('up','-d','relay')
        address=compose('port','relay','8069')
        assert re.fullmatch('127[.]0[.]0[.]1:[0-9]+',address)
        os.environ['LAB_PYTHON']=sys.executable
        browser=run('node',str(root/'drive.cjs'),data=json.dumps([address,secret,str(d),v]))
        (d/'browser.json').write_text(browser)
        compose('stop','-t','10','relay','app')
        finish(d,v)
    finally:
        compose('down','--volumes','--timeout','5')
if __name__=='__main__':main(sys.argv[1],Path(sys.argv[2]).resolve())
