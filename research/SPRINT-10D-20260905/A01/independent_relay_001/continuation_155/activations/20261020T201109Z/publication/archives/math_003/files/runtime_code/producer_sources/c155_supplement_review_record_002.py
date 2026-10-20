from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
P=A/'native/generation/results/c155/review_002';rid=json.loads((P/'NATIVE_CALL_STARTED.json').read_bytes())['native_run_id'];V=A/'native/verification';src=V/'results'/rid
sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat()
rows=[]
for line in (src/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 h,name=line.split('  ',1);source=src/name;raw=source.read_bytes();assert sha(raw)==h
 target=P/'native_report'/name;target.parent.mkdir(parents=True,exist_ok=True)
 if target.exists():assert target.read_bytes()==raw
 else:target.write_bytes(raw)
 rows.append({'path':'native_report/'+name,'bytes':len(raw),'sha256':h,'original_relative_path':name,'copy_byte_equal':True})
(P/'native_report/CHECKSUMS.sha256').write_bytes((src/'CHECKSUMS.sha256').read_bytes())
(P/'SUPPLEMENTAL_NATIVE_REPORT_BINDING.json').write_text(json.dumps({'at':now(),'native_run_id':rid,'verified_native_manifest':True,'files':rows,'full_private_transcript_exported':False},indent=2)+'\n',encoding='utf8')
raw=(src/'log.md').read_bytes();lines=raw.decode('utf8',errors='replace').splitlines();traces=[]
for i,line in enumerate(lines):
 if line.strip()=='Traceback (most recent call last):':
  block=[]
  for j in range(i,min(i+18,len(lines))):
   block.append(lines[j])
   if lines[j].startswith('AssertionError'):
    traces.append({'source_start_line':i+1,'source_end_line':j+1,'actual_tool_traceback':'\n'.join(block)});break
(P/'native_report/VERIFICATION_HARNESS_FAILURES.json').write_text(json.dumps({'at':now(),'native_run_id':rid,'source_log_sha256':sha(raw),'source_log_retained_locally':True,'source_log_exported':False,'selected_assertion_tracebacks':traces,'scope':'Verifier exact-check script corrections are tool/harness history, not new mathematical rejections; the original full log is retained locally. No private reasoning or full transcript is exported.'},indent=2)+'\n',encoding='utf8')
(P/'OPERATIONAL_SCOPE_CORRECTION.md').write_text('''# Operational attribution correction; native report preserved

The actual mathematical verdict is the unchanged installed native runner's
return. The complete source/output binding and role-control records are separate.

The native RESULT says the configured MCP server was outside the workspace.
That sentence reflects the unchanged on-disk base config, not the launcher's
complete effective argument vector. ACTUAL_FINAL_NATIVE_CAPABILITY.json and
ACTUAL_NATIVE_ARGV.json show the invocation-local args/cwd override to this
activation's verification directory, with recursive roles disabled. This
correction concerns operational attribution, not a mathematical claim.

The native role actually received approval-policy blocks for theorem-search
and MCP memory calls. No successful MCP memory transport is claimed. It used
the already available public web reader for primary references and the unchanged
workspace-local verification functions for authorized local record persistence.
No service/configuration/permission change, retry of a rejected endpoint with
expanded permissions, or approval-bypass launch flag was added. The returned
verdict is recorded as a native implementation call, not an HTTP/MCP response.

The exact arithmetic's initial harness assertion errors are retained in the
local native log and the selected traceback record. Corrected exact tests and
their actual output are bound separately. This does not delete the first
review's mathematical wrong verdict or grant it partial acceptance.

No provider backend identity is inferred from the model's self-description;
the external attestation remains UNKNOWN. No canonical or Goal mutation follows.
''',encoding='utf8',newline='\n')
archive=A/'publication/archive_nonmodel_002.py';s=archive.read_text(encoding='utf8')
s=s.replace("'COORDINATOR_RECONSTRUCTION.json','PROOF_DIFF.patch'):","'COORDINATOR_RECONSTRUCTION.json','PROOF_DIFF.patch','INPUT_CHECKSUMS.json','validation.json','report_summary.txt'):")
archive.write_text(s,encoding='utf8',newline='\n')
p=Path('G:/c155_finalize_math_003.py');s=p.read_text(encoding='utf8').replace('The native theorem-search MCP reported an approval-policy refusal;', 'The native theorem-search and memory MCP calls reported approval-policy refusals;').replace('These tool observations are distinct from the mathematical rejection and repair.', 'Audit records were persisted by the unchanged workspace-local verification functions; no successful MCP memory call is claimed. The original native report and a separate OPERATIONAL_SCOPE_CORRECTION.md distinguish on-disk from invocation-effective configuration. These tool observations are distinct from the mathematical rejection and repair.')
p.write_text(s,encoding='utf8',newline='\n')
print(json.dumps({'copied_native_manifest_files':len(rows),'selected_harness_assertions':len(traces),'mathematical_verdict_unchanged':True}))
