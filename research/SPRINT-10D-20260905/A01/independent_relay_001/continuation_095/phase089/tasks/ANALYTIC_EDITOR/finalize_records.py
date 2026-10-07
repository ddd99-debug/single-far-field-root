from pathlib import Path
import json,hashlib,datetime,difflib
task=Path(__file__).resolve().parent
phase=task.parents[1];root=phase.parent
names=[
'USER_ATTACHMENT.md','BOUNDARY.json','INPUT_BINDING.json',
'input/frozen_candidate/SUBMITTED_STATEMENT_REQ1.md',
'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md','input/frozen_candidate/ERRATA.md',
'input/c093_evidence/RETURN_BINDING_REQ1.json','input/c093_evidence/resp1_structured.json',
'input/c094_audit/AUDIT_REPORT.md','input/c094_audit/PROOF_OBLIGATION_LEDGER.md',
'input/c094_audit/PARAMETER_DEPENDENCY.md','input/c094_audit/J1364_EXPOSITION_SCOPE.md',
'input/c094_audit/EXPERT_READING_GUIDE.md',
'input/c094_audit/reviews/B_SECTION/FIRST_REPORT.md',
'input/c094_audit/reviews/B_SECTION/POST_FIRST_CROSSCHECK.md',
'input/c094_audit/reviews/E_TERMINAL/FIRST_REPORT.md',
'input/c094_audit/reviews/E_TERMINAL/POST_FIRST_COMPARISON.md',
'input/c094_audit/reviews/A_MATRIX/FIRST_REPORT.md',
'input/c094_audit/reviews/A_MATRIX/EXPOSURE_LOG.json',
'input/c094_audit/reviews/A_MATRIX/INDEPENDENT_DERIVATION.md',
'input/c094_audit/reviews/A_MATRIX/INFINITE_TAIL_AND_HILBERT_AUDIT.md',
'input/c094_audit/reviews/A_MATRIX/independent_matrix_certificate.py',
'input/c094_audit/reviews/A_MATRIX/independent_run_001.log',
'phase089/COMMON_INPUT.md'
]
binding=json.loads((root/'INPUT_BINDING.json').read_text(encoding='utf-8'))['files']
items=[]
for name in names:
    data=(root/name).read_bytes();h=hashlib.sha256(data).hexdigest()
    expected=binding.get(name,{}).get('sha256')
    if expected: assert h==expected,(name,h,expected)
    # INPUT_BINDING is parsed structurally in full, not all of its source-file
    # contents read semantically. Other listed documents were read in full.
    coverage='FULL_STRUCTURED_BINDING_PARSED; manifest introduction read' if name=='INPUT_BINDING.json' else 'FULL_TEXT_READ'
    items.append({'path':name,'bytes':len(data),'lines':len(data.decode('utf-8').splitlines()),'sha256':h,'matches_pinned_binding':h==expected if expected else None,'coverage':coverage})
record={'role':'ANALYTIC_EDITOR','RH_MODE':'RETHLAS_ONLY','requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','effective_backend_identity':'UNKNOWN','history_visibility':'HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES','strict_blind':False,'scope':'Finite E0/E1 editing; no fresh mathematical discovery, search, model session, service operation, Git, Goal, install, or descendants.','read_order_note':'Read current attachment/boundary and binding introduction, frozen statement/errata and full proof in sequential chunks; read designated J/P1-P8/B crosscheck and full A/B/E reports. Truncated proof output was covered by narrower subsequent reads. Later read A exposure/independent derivation/tail/source/full interval stdout and old return files. Favorable historical findings were visible but not mathematical premises.','frozen_proof_read_ranges':'1-2034 inclusive, complete narrative, code, JSON and historical scope text','scope_limits':'Physical III-V were read as part of full frozen proof but this editor did not independently rewrite their assigned torus/degree fragments. Entire 716501-byte A_MATRIX INDEPENDENT_CERTIFICATE.json was not semantically read; its full interval stdout and source plus analytic audit were read. Lead owns fresh replay. No claim to new independent matrix execution.','path_errors':['Attempted A_MATRIX/EXPOSURE_LOG.md; actual file is EXPOSURE_LOG.json, subsequently read.','Attempted separate manuscript/preamble.tex; actual preamble is inside lead main.tex, subsequently read.'],'items':items}
(task/'READ_COVERAGE.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
original=(root/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_bytes()
minimal=(phase/'revision/CORRECTED_PROOF_MINIMAL.md').read_bytes()
a=original.decode().splitlines(); b=minimal.decode().splitlines()
ops=[{'tag':tag,'old_lines':[i+1,j],'new_lines':[k+1,l]} for tag,i,j,k,l in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_opcodes() if tag!='equal']
assert len(ops)==2 and ops[0]['old_lines']==[1364,1364],ops
(task/'MINIMAL_DIFF_QA.json').write_text(json.dumps({'source_unchanged_sha256':hashlib.sha256(original).hexdigest(),'minimal_sha256':hashlib.sha256(minimal).hexdigest(),'non_equal_spans':ops,'no_other_line_changes':True},indent=2)+'\n',encoding='utf-8')
owned=[phase/'revision/CORRECTED_PROOF_MINIMAL.md',phase/'revision/MINIMAL_CORRECTION.diff',phase/'revision/ERRATUM_1364.md',phase/'manuscript/sections/central.tex',phase/'manuscript/appendices/infinite_inverse.tex',phase/'manuscript/appendices/analytic_foundations.tex']
inventory=[]
for p in owned:
    d=p.read_bytes();inventory.append({'file':str(p.relative_to(phase)).replace('\\','/'),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()})
(task/'OUTPUT_BINDING.json').write_text(json.dumps({'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_EDIT_COMPLETE_PENDING_NONAUTHOR_REVISION_REVIEW','outputs':inventory},indent=2)+'\n',encoding='utf-8')
(task/'AUTHOR_FREEZE.json').write_text(json.dumps({'frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'freeze':'C095_ANALYTIC_AUTHOR_DRAFT_V1','status':'FROZEN_FOR_NONAUTHOR_REVISION_REVIEW','outputs':inventory,'changes_after_freeze':'No TeX or minimal-proof changes without notifying lead and preserving review binding.','build_note':'Lead reported exact updated full manuscript compiled twice at 2026-10-01T19:43:56Z with exit 0; 47 pages, no overfull/undefined/changed-label warnings, five underfull paragraph warnings across assembled draft. This editor did not independently execute that build.'},indent=2)+'\n',encoding='utf-8')
allfiles=owned+[p for p in task.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256']
(task/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(phase)).replace('\\','/')+'\n' for p in sorted(allfiles)),encoding='utf-8')
print(json.dumps({'inputs_bound':len(items),'minimal_changes':ops,'owned_output_files':len(owned),'manifest_files':len(allfiles)},indent=2))
