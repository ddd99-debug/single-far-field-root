from pathlib import Path
import subprocess,sys,json
root=Path(__file__).resolve().parent/'computations'
command=[sys.executable,'-B',str(root/'independent_certificate_audit.py'),'--output','INDEPENDENT_CERTIFICATE_AUDIT_CAPTURED.json']
proc=subprocess.run(command,cwd=root,capture_output=True)
for suffix,raw in [('stdout',proc.stdout),('stderr',proc.stderr)]:
    with (root/('independent_certificate_audit.'+suffix+'.txt')).open('xb') as f:f.write(raw)
record={'command':command,'returncode':proc.returncode,'reason':'Preserve actual raw streams for the independent exact-tail and complex-error computation.'}
with (root/'INDEPENDENT_CAPTURE_RUN.json').open('x',encoding='utf-8') as f:json.dump(record,f,indent=2)
print(json.dumps(record))
assert proc.returncode==0
assert json.loads((root/'INDEPENDENT_CERTIFICATE_AUDIT.json').read_text())==json.loads((root/'INDEPENDENT_CERTIFICATE_AUDIT_CAPTURED.json').read_text())
