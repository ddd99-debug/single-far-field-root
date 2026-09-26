from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, sys

root=Path(__file__).resolve().parent
workspace=root
while not (workspace/'AGENTS.md').is_file():
    if workspace.parent==workspace:
        raise RuntimeError('Workspace marker missing')
    workspace=workspace.parent
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
files=[root/'STATEMENT_v2.md',root/'PROOF_v2.md',
       workspace/'results/c018_original/C018_NATIVE_LEAD_001/phase_059/S.md',
       workspace/'results/c018_original/C018_NATIVE_LEAD_001/phase_059/P.md']
binding={"created_utc":datetime.now(timezone.utc).isoformat(),
         "scope":"Immutable author v2 review binding; no verifier acceptance asserted",
         "files":[{"path":p.relative_to(workspace).as_posix(),"sha256":sha(p)} for p in files]}
(root/'REVIEW_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
run=subprocess.run([sys.executable,str(root/'exact_polynomial_tests.py')],capture_output=True,text=True)
(root/'EXACT_TEST_RUN.log').write_text('exit_code='+str(run.returncode)+'\nSTDOUT\n'+run.stdout+'\nSTDERR\n'+run.stderr,encoding='utf-8')
if run.returncode:
    raise RuntimeError('Exact diagnostic failed')
lines=[sha(p)+'  '+p.relative_to(root).as_posix() for p in sorted(root.rglob('*'))
       if p.is_file() and p.name!='CHECKSUMS.sha256']
(root/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(binding,indent=2))
print('Owned packet and actual exact-test log saved.')
