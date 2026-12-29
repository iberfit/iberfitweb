"""Restore the exact reviewed release from Git objects and the immutable 6.43.49 baseline."""
from pathlib import Path
import sys,io,zipfile,hashlib,json,subprocess,shutil
p=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve()
assert not out.exists(),out
out.mkdir(parents=True)
manifest=json.loads((p/'manifest.json').read_text())
archive=b''.join(f.read_bytes() for f in sorted(p.glob('v23.part.*')))
assert hashlib.sha256(archive).hexdigest()==(p/'archive.sha256').read_text().strip()
with zipfile.ZipFile(io.BytesIO(archive)) as z:
 assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
 assert set(z.namelist())<=set(manifest)
 for name,want in manifest.items():
  f=Path(name); assert not f.is_absolute() and '..' not in f.parts and f.as_posix()==name
  data=z.read(name) if name in z.namelist() else subprocess.check_output(['git','show','1534b514bf6f3038599efde43d27c4d3cb2e08fa:candidate/v628/'+name])
  overrides={'index.html': 'd33243b1fb4196d83a06e62e743ec76da6383edf809f71b80bb14c5837234791', 'en.html': 'bc4f3d373de6eeb6d48d9c0dedd31a195dbee3cc197605a2be200280c5793420', 'en/index.html': 'bc4f3d373de6eeb6d48d9c0dedd31a195dbee3cc197605a2be200280c5793420', 'assets/atelier.js': '943e5758f6e5475bc3bbb03ba9d03c2da7ceadc3b5ecaef8d79cd0bbf1284514', 'VERSION': 'ab67540ee3aef4fb64569108799913ac78c8e5e8bf016eac6f2d389c36ed0116', 'llms.txt': 'dae42204ca7dd7dd23f68c1054c8f4d9905a3b67632e24ae27b469d6d74d888e'}
  if name in overrides:
   assert hashlib.sha256(data).hexdigest()==overrides[name],name
   data=(p/"overrides"/name).read_bytes()
  assert hashlib.sha256(data).hexdigest()==want,name
  target=out/f;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
assert len(list(out.rglob('*.html')))==63
print('INTEGRITY PASS',len(manifest),'files')
