from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

base=Path(__file__).resolve().parent
interpreter=Path('C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe')
record={
    'run_id':'20260910T130925Z_e83e41a12cd7',
    'role':'independent bounded certificate auditor',
    'RH_MODE':'AUDIT_RH',
    'requested_model':'gpt-6-astra',
    'requested_reasoning_effort':'ultra',
    'effective_backend_identity':'UNVERIFIED',
    'history_visibility':'current supplied packet and fresh verifier outputs only',
    'interpreter_path':str(interpreter),
    'interpreter_sha256':hashlib.sha256(interpreter.read_bytes()).hexdigest(),
    'interpreter_version':sys.version,
    'unchanged_source_execution':{
        'script':'verifier_root/results/relay001/continuation_016_tail_attack/certify_blocks.py',
        'argument':'02','exit_code':0,'stderr_empty':(base/'execution.stderr.log').stat().st_size==0,
        'stdout':'execution.stdout.log','stderr':'execution.stderr.log',
        'output':'verifier_root/logs/relay001/continuation_016_tail_attack/block_02_certificate.json'},
    'initial_extraction_attempt':{'exit_code':1,'cause':'asserted expected source hash did not match raw fence or usual newline variants','subsequent_action':'preserved raw fence unchanged, recorded mismatch and executed it'},
    'artifact_record_created_utc':datetime.now(timezone.utc).isoformat(),
    'scope':'Executable and finite mathematical certificate; no global theorem verdict',
}
(base/'execution_provenance.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
state={'terminal_verdict':'CHECKPOINT','scope':'bounded independent M02 finite certificate audit','mathematical_certificate_values':'all reproduced exactly','source_binding':'unresolved mismatch','first_open_arrow':'supplied source bytes => supplied certificate source_sha256','canonical_state_changes':[],'evidence':['AUDIT.md','comparison.json','extraction.json','execution_provenance.json']}
(base/'STATE_DELTA.json').write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
(base/'RESULT.md').write_text('CHECKPOINT\n\nThe unchanged supplied M02 source executes successfully. All 1,310 non-hash scalar certificate values match exactly, including interpreter metadata. The supplied source SHA-256 does not match the certificate source_sha256. See [AUDIT.md](AUDIT.md) for the full arithmetic audit and [comparison.json](comparison.json) for exhaustive comparison.\n\nFirst open arrow: supplied source bytes => supplied certificate source_sha256. This is a provenance gap; no finite mathematical interval discrepancy was found.\n',encoding='utf-8')
(base/'DEPENDENCY_GRAPH.mmd').write_text('flowchart TD\n  P[Current supplied prompt] --> S[Exact source fence]\n  P --> C[Full supplied raw certificate]\n  S --> E[Unchanged execution with installed Python]\n  E --> F[Fresh complete certificate]\n  C --> V[Recursive comparison of every value]\n  F --> V\n  V --> M[All 1310 non-hash leaves identical]\n  V --> H[Source SHA mismatch]\n  A[Arithmetic and Taylor enclosure proofs] --> I[Finite inverse bound less than 13]\n  E --> I\n  T[Separate all-degree tail argument] --> N[Infinite Neumann inverse]\n  I --> N\n',encoding='utf-8')
lines=[]
for path in sorted(base.rglob('*')):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        lines.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(base).as_posix())
(base/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'artifact_count':len(lines),'root':str(base)},indent=2))
