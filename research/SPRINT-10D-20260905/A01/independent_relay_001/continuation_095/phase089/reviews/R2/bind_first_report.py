from pathlib import Path
import hashlib,json,datetime,os
W=Path.cwd().resolve()
if os.name=='nt': W=Path('\\\\?\\'+str(W))
S=W/'staged_continuation/continuation_095'
R=S/'phase089/reviews/R2'
F=S/'phase089/review_freeze/v002'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
bound=json.loads((F/'INPUT_BINDING.json').read_text(encoding='utf-8'))
files=[]
for x in bound['files']:
    p=F/x['path']; actual=sha(p)
    assert actual==x['sha256'] and p.stat().st_size==x['bytes']
    files.append(x)
full_read=['USER_ATTACHMENT.md','BOUNDARY.json','input/ORIGINAL_PROBLEM.md']
full_read += ['input/frozen_candidate/'+n for n in ['SUBMITTED_STATEMENT_REQ1.md','SUBMITTED_PROOF_REQ1.md','ERRATA.md']]
full_read += ['input/c093_evidence/'+n for n in ['ACCEPT_REQ1.md','resp1_structured.json','RETURN_BINDING_REQ1.json']]
full_read += ['input/c094_audit/'+n for n in ['AUDIT_REPORT.md','PROOF_OBLIGATION_LEDGER.md','PARAMETER_DEPENDENCY.md','J1364_EXPOSITION_SCOPE.md','EXPERT_READING_GUIDE.md','reviews/E_TERMINAL/POST_FIRST_COMPARISON.md','reviews/B_SECTION/POST_FIRST_CROSSCHECK.md']]
full_read += ['input/c094_audit/reviews/'+role+'/FIRST_REPORT.md' for role in ['A_MATRIX','B_SECTION','C_TORUS','D_DEGREE','E_TERMINAL']]
full_read += ['input/c094_audit/reviews/A_MATRIX/'+n for n in ['EXPOSURE_LOG.json','INDEPENDENT_DERIVATION.md','INFINITE_TAIL_AND_HILBERT_AUDIT.md','independent_matrix_certificate.py','independent_run_001.log']]
read_objects=[{'path':n,'sha256':sha(S/n),'bytes':(S/n).stat().st_size,'exposure':'complete text read'} for n in full_read]
jsonpath=S/'input/c094_audit/reviews/A_MATRIX/INDEPENDENT_CERTIFICATE.json'
read_objects.append({'path':jsonpath.relative_to(S).as_posix(),'sha256':sha(jsonpath),'bytes':jsonpath.stat().st_size,'exposure':'complete JSON parsed, all5302 decimal entries parsed; dimensions, source hash, bounds/endpoints inspected; not every numeral read visually'})
receipts=[]
for name in ['FROZEN_HASH_CHECK.json','REPLAY_CHECK.json','BUILD_CHECK.json','CONVERGED_BUILD_AND_SOURCE_CHECK.json','MAP_AND_PORTABILITY_CHECK.json','EMBEDDED_SOURCE_DIFF.txt','TWO_PASS_TEXT_DIFF.txt','check_delivery.py']:
    p=R/name;receipts.append({'path':name,'sha256':sha(p),'bytes':p.stat().st_size})
data={'utc':utc(),'freeze':'v002','freeze_binding_sha256':sha(F/'INPUT_BINDING.json'),'all66_files_rechecked':True,'first_report_sha256':sha(R/'FIRST_REPORT.md'),'report_bytes':(R/'FIRST_REPORT.md').stat().st_size,'reviewed_frozen_files':files,'pinned_input_read_binding':read_objects,'independent_receipts':receipts,'actual_exposure_order':['complete user attachment and boundary','frozen statement,ERRATA and complete proof; new complete LaTex sources','C094 designated scope/first reports and A implementation evidence as crosschecks','complete portable packet, exact correction and maps','independent certificate replay/clean build/fullPDF extraction and all47page contact-sheet review','old actual C093 return/binding for disclosure; no current service call'],'never_read':['R1 reports','outside-workspace files','private verifier logs'],'remaining_read_boundaries':['HISTORICAL_HEADING_MAP and SOURCE_MAP_EVIDENCE hashed, not independently read in full; primary proof/map read instead','third-party references not newly retrieved','final package/ZIP not yet created'],'tools_failures':['initial ordinary-path reviewer copy failed on long Windows path; extended path retry successful','Pillow not installed; existing .NET contact-sheet path used','two-pass clean build needed third pass to converge'],'no_author_proof_repair':True}
(R/'FIRST_REPORT_BINDING.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'report_sha256':data['first_report_sha256'],'binding_sha256':sha(R/'FIRST_REPORT_BINDING.json'),'utc':data['utc']},indent=2))
