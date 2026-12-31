# SPDX-License-Identifier: Apache-2.0
import hashlib,sys,subprocess,tempfile,shutil,urllib.request
from pathlib import Path
pins={'18':'4684891a3a81f6f3fb9457d0bc8f042ca1b060f0cb9fddace662c5da42f1c312',
      '17':'22de7a675ea3b5f09f3f3c2efcb428f2b05ca482f6a7ce56554628ab5da42f5c',
      '15':'19e85b0f4359df008b66f5cf5d6c033af53a167682ca5d1714c6d3843a041d6c'}
legacy='odoo@sha256:487514270bff6f4a37cfb7532a2f513cfca7ea4ce996f628c6d9edd4502be2a6'
def image(v):
    return legacy if v=='13' else 'semantic-cdc:'+v
if __name__=='__main__':
    v=sys.argv[1]
    if v=='13':
        subprocess.run(['docker','pull',legacy],check=True)
    else:
        expected=pins[v]
        with tempfile.TemporaryDirectory() as tmp:
            dst=Path(tmp)/'odoo.deb'
            for file in ('Dockerfile','deps'):
                shutil.copyfile(Path(__file__).with_name(file),Path(tmp)/file)
            if len(sys.argv)>2:
                shutil.copyfile(sys.argv[2],dst)
            else:
                url=f'https://nightly.odoo.com/{v}.0/nightly/deb/odoo_{v}.0.20250101_all.deb'
                with urllib.request.urlopen(url,timeout=120) as src,dst.open('xb') as f:
                    shutil.copyfileobj(src,f)
            with dst.open('rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!=expected:raise SystemExit('package digest mismatch')
            subprocess.run(['docker','build','-t',image(v),tmp],check=True)
