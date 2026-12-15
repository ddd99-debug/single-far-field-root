"""Offline self-check. No requests, account, model, original repository or verifier installation required."""
from pathlib import Path
from hashlib import sha256
import json
base=Path(__file__).resolve().parent
def verify(flag,which):
    if not flag:raise ValueError(which)
def h(b):return sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
files=(base/'SHA256SUMS').read_text('utf8').splitlines()
for row in files:
    digest,name=row.split('  ',1)
    path=(base/name).resolve()
    verify(base in path.parents and path.is_file() and h(path.read_bytes())==digest,name)
state=read(base/'state.json')
for a in state['native_checks']:
    p=base/a['folder']
    request=read(p/'request.json')
    res=read(p/'verification.json')
    binding=read(p/'binding.json')
    proof=(base/a['file']).read_bytes()
    verify(proof==request['proof'].encode('utf8') and h(proof)==binding['proof_sha256']==a['proof_sha256'],a['file'])
    verify(h(request['statement'].encode())==binding['statement_sha256'],a['label'])
    verify(res==read(p/'response-body.json') and h((p/'response-body.json').read_bytes())==binding['body_sha256'],a['label'])
    verify(a['run']==binding['run_id'] and a['verdict']==res['verdict']==binding['verdict'],a['run'])
    prompt=(p/'prompt.md').read_bytes().decode().replace('\r\n','\n')
    verify(all(v in prompt for v in (request['statement'],request['proof'])),a['run'])
    for name,digest in binding['service_sources_sha256'].items():
        if name!='log.md':verify(h((p/name).read_bytes())==digest,a['run'])
    for key in ('critical_errors','gaps'):
        verify(res['verification_report'][key]==binding[key],key)
    if a['file'] in state['verified_partial_proofs']:
        verify(a['verdict']=='correct' and not binding['critical_errors'] and not binding['gaps'],a['run'])
    print(a['run'],a['verdict'],a['file'])
verify(read(base/'layout-check.json')['pdf_sha256']==h((base/'output/pdf/CB-axial-stage.pdf').read_bytes()),'pdf')
print('OK',len(files),'files. General axial status',state['general_axial'])
