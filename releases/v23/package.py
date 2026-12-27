from pathlib import Path
import json,zipfile,hashlib,sys,subprocess
root=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
source=sys.argv[3]; assert (root/'VERSION').read_text().strip()=='23.0.0'
files={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob('*')) if p.is_file()}
with zipfile.ZipFile(out/'IBERFIT-WEB-23.0.0.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(root/p,p)
(out/'SHA256.json').write_text(json.dumps({'source':source,'files':files},sort_keys=True))
