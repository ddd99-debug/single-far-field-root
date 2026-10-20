"""Coordinator code/readback check; not a fresh mathematical/service review."""
from pathlib import Path
import json,hashlib,shutil,subprocess,datetime,time
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'results/frozen/C_003'
DST=ROOT/'results/coordinator_c003_replay_013'
assert not DST.exists()
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
assert time.time()<clock['hard_end_epoch']-1800
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
DST.mkdir()
names=['interval_certificate_003.cjs','dual_exact_003.json']
for name in names:shutil.copyfile(SRC/name,DST/name)
binding={'started_at_utc':now(),'reader':'outer coordinator /root','mathematical_body_read':'3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4','script_read_in_full':True,'script_changes':None,'files':[{'name':n,'sha256':sha(SRC/n),'copied_bytes_equal':(SRC/n).read_bytes()==(DST/n).read_bytes()} for n in names],'scope':'Code and arithmetic reproduction; not two-fresh terminal review, formal proof or native verifier acceptance.'}
(DST/'INPUT_AND_READ_SCOPE.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
argv=[r'C:\Program Files\nodejs\node.exe',str(DST/'interval_certificate_003.cjs')]
x=subprocess.run(argv,cwd=DST,capture_output=True,timeout=55)
(DST/'stdout.log').write_bytes(x.stdout);(DST/'stderr.log').write_bytes(x.stderr)
actual=DST/'interval_certificate_003.json'
receipt={'completed_at_utc':now(),'argv':argv,'exit_code':x.returncode,'output_exists':actual.exists(),'output_sha256':sha(actual) if actual.exists() else None,'author_output_sha256':sha(SRC/actual.name),'exact_output_bytes_equal':actual.exists() and actual.read_bytes()==(SRC/actual.name).read_bytes(),'stdout_sha256':sha(DST/'stdout.log'),'stderr_sha256':sha(DST/'stderr.log'),'fresh_independent_acceptance':False}
(DST/'REPLAY_RETURN.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt))
assert x.returncode==0 and receipt['exact_output_bytes_equal']
