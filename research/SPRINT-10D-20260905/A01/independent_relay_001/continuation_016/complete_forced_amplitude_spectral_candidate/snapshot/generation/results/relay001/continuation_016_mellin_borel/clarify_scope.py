"""Preserve the pre-clarification packet and explicitly delimit the W result."""
from pathlib import Path
import hashlib, json, difflib
from datetime import datetime, timezone
ROOT=Path.cwd().resolve()
PID='relay001/continuation_016_mellin_borel'
OUT=ROOT/'results'/PID
LOG=ROOT/'logs'/PID
ARCH=OUT/'archive'/'scope_clarification_v1'
assert not ARCH.exists()
ARCH.mkdir(parents=True)
names=['PROOF_NEW.md','blueprint.md','DEPENDENCY_BINDINGS.json','RESUME.md','STATE_DELTA.json']
old={name:(OUT/name).read_bytes() for name in names}
for name,raw in old.items():
    (ARCH/name).write_bytes(raw)

text=old['PROOF_NEW.md'].decode('utf-8')
before='W is the TOTAL leading endpoint amplitude defined by (W1), on the actual forced data at both radii. It is not the complete Psi0. The theorem proves no endpoint representation or no-cancellation statement for the residual below. No source or verifier status, and no generic head response, is used.'
after='W is the amplitude obtained by combining the leading comparison expressions in (W1), using the actual forced data at both radii. It is not a computed total effective analytic germ for the full Psi0. The residual below can contribute at exponential type b; the coefficient bounds alone do not identify its local Borel behavior, even after the constant cancellation in (W3). The theorem proves no full endpoint representation or noncancellation statement. No source or verifier status, and no generic head response, is used.'
assert text.count(before)==1
text=text.replace(before,after)
text=text.replace('# theorem forced:nonzero-total-endpoint-amplitude', '# theorem forced:nonzero-combined-comparison-amplitude')
new_proof=text.encode('utf-8')
assert old['blueprint.md'].startswith(old['PROOF_NEW.md'])
new_blueprint=new_proof+old['blueprint.md'][len(old['PROOF_NEW.md']):]
binding=json.loads(old['DEPENDENCY_BINDINGS.json'])
delta=len(new_proof)-len(old['PROOF_NEW.md'])
binding['original_target']['start_byte_in_blueprint']+=delta
binding['original_target']['end_byte_exclusive']+=delta
binding['new_proof_sha256']=hashlib.sha256(new_proof).hexdigest()
binding['blueprint_sha256']=hashlib.sha256(new_blueprint).hexdigest()
binding['scope_clarified_utc']=datetime.now(timezone.utc).isoformat()
target=binding['original_target']
assert hashlib.sha256(new_blueprint[target['start_byte_in_blueprint']:target['end_byte_exclusive']]).hexdigest()==target['sha256']

resume=old['RESUME.md'].decode('utf-8')
before='The checksums are a final snapshot of the exact matching results, logs, native memory and reference inputs. Their paths are relative to the generation workspace.'
after='The checksums seal the listed matching results, mathematical logs, native memory and reference inputs. CHECKSUM_SCOPE.json records the exact coverage. Supervisor-owned native.log, run_status.json and launch.lock can continue changing after this turn, so their byte snapshots are sealed under logs/.../runtime_snapshot/ instead of the live originals. All manifest paths are relative to the generation workspace.'
assert resume.count(before)==1
resume=resume.replace(before,after)
state=json.loads(old['STATE_DELTA.json'])
state['new_scoped_derivations'][0]='For the actual forced x, the amplitude combining the leading comparison expressions has eventually negative Taylor coefficients and exact order 1/3; the full effective endpoint germ is not computed.'
new={'PROOF_NEW.md':new_proof,'blueprint.md':new_blueprint,
     'DEPENDENCY_BINDINGS.json':(json.dumps(binding,indent=2,ensure_ascii=False)+'\n').encode(),
     'RESUME.md':resume.encode('utf-8'),
     'STATE_DELTA.json':(json.dumps(state,indent=2)+'\n').encode()}
changes=[]
for name,raw in new.items():
    diff=''.join(difflib.unified_diff(old[name].decode('utf-8').splitlines(True),raw.decode('utf-8').splitlines(True),fromfile='before/'+name,tofile='after/'+name))
    (ARCH/(name+'.diff')).write_text(diff,encoding='utf-8',newline='')
    (OUT/name).write_bytes(raw)
    changes.append({'path':(OUT/name).relative_to(ROOT).as_posix(),'old_sha256':hashlib.sha256(old[name]).hexdigest(),'new_sha256':hashlib.sha256(raw).hexdigest()})
report={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'purpose':'Clarify that W is not the uncomputed total effective endpoint germ; preserve prior text and exact diffs. Mathematical formulas and conclusions unchanged. Also delimit live-log checksum coverage.','changes':changes,'original_target_byte_identity_rechecked':True,'blueprint_bytes':len(new_blueprint)}
(LOG/'scope_clarification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
