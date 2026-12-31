# SPDX-License-Identifier: Apache-2.0
"""Provision a unique project. No existing database names or Compose stack accepted."""
import json,sys,secrets,os,subprocess,re,shutil,time
from pathlib import Path
import pg,build

root=Path(__file__).resolve().parent
def run(*cmd,data=None):
    return subprocess.run(cmd,input=data,text=True,stdout=subprocess.PIPE,check=True,timeout=1000).stdout.strip()
def compose(*args):
    return run('docker','compose','-p',project,'-f',str(root/'compose.yaml'),*args)
def main(v,d):
    global project
    if not __debug__ or v not in ('13','15','17','18'):raise SystemExit('use unoptimized Python and a supported profile')
    d.mkdir(parents=True,exist_ok=False)
    project='scdc'+secrets.token_hex(6)
    os.environ['LAB_IMAGE']=os.environ.get('LAB_IMAGE',build.image(v))
    os.environ['RELAY_CODE']=(root/'forward.py').read_text()
    ident=run('docker','image','inspect',os.environ['LAB_IMAGE'],'--format','{{.Id}}')
    print('Project',project,'image',ident,flush=True)
    (d/'run.json').write_text(json.dumps(dict(profile=v,image=ident,project=project)))
    try:
        compose('up','--wait','db')
        db=os.environ['LAB_DB_CONTAINER']=compose('ps','-q','db')
        run('docker','exec',db,'createuser','-U','postgres','-S','-D','-R','atelier')
        run('docker','exec',db,'createdb','-U','postgres','-O','atelier','workshop')
        compose('up','-d','app')
        app=compose('ps','-q','app')
        secret=secrets.token_urlsafe(27)
        fixture=json.loads(run('docker','exec','-i',app,'python3','-B','-c',(root/'fixture.py').read_text(),data=json.dumps([v,secret])+'\n'))
        (d/'intent.json').write_text(json.dumps(fixture))
        print('Draft created',fixture['name'],flush=True)
        from observe import enroll,finish
        enroll(db,d)
        compose('up','-d','relay')
        address=compose('port','relay','8069')
        assert re.fullmatch('127[.]0[.]0[.]1:[0-9]+',address)
        browser=run('node',str(root/'confirm.cjs'),data=json.dumps([address,secret,fixture,v]))
        (d/'browser.json').write_text(browser)
        compose('stop','-t','10','relay','app')
        finish(d)
    finally:
        compose('down','--volumes','--timeout','5')
if __name__=='__main__':main(sys.argv[1],Path(sys.argv[2]).resolve())
