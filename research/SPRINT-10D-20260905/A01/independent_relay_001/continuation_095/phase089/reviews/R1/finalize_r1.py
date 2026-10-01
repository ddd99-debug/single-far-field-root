"""Bind only R1 outputs and the authorized final R1 review; no math execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os
root=Path.cwd()
if os.name=='nt' and not str(root).startswith('\\\\?\\'): root=Path('\\\\?\\'+str(root))
base=root/'staged_continuation/continuation_095'
o=base/'phase089'; out=o/'reviews/R1'; f=o/'review_freeze/v003'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.now(timezone.utc).isoformat()
items=[
 'USER_ATTACHMENT.md','BOUNDARY.json',
 'input/frozen_candidate/SUBMITTED_STATEMENT_REQ1.md',
 'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md','input/frozen_candidate/ERRATA.md',
 'input/c093_evidence/RETURN_BINDING_REQ1.json','input/c093_evidence/resp1_structured.json','input/c093_evidence/ACCEPT_REQ1.md',
]
for name in ['J1364_EXPOSITION_SCOPE.md','AUDIT_REPORT.md','PROOF_OBLIGATION_LEDGER.md','PARAMETER_DEPENDENCY.md','EXPERT_READING_GUIDE.md',
 'reviews/A_MATRIX/FIRST_REPORT.md','reviews/A_MATRIX/EXPOSURE_LOG.json','reviews/A_MATRIX/INDEPENDENT_DERIVATION.md',
 'reviews/A_MATRIX/INFINITE_TAIL_AND_HILBERT_AUDIT.md','reviews/A_MATRIX/independent_matrix_certificate.py',
 'reviews/A_MATRIX/INDEPENDENT_CERTIFICATE.json','reviews/A_MATRIX/independent_run_001.log',
 'reviews/B_SECTION/FIRST_REPORT.md','reviews/B_SECTION/POST_FIRST_CROSSCHECK.md',
 'reviews/C_TORUS/FIRST_REPORT.md','reviews/C_TORUS/dlmf_y_integer.tex',
 'reviews/D_DEGREE/FIRST_REPORT.md','reviews/E_TERMINAL/FIRST_REPORT.md',
 'reviews/E_TERMINAL/POST_FIRST_COMPARISON.md','reviews/E_TERMINAL/FINAL_CROSS_MODULE_SYNTHESIS.md']:
    items.append('input/c094_audit/'+name)
items += ['phase089/tasks/ANALYTIC_EDITOR/'+n for n in ['central_R1_SCOPE.diff','analytic_foundations_R1_SCOPE.diff','R1_SCOPE_RESPONSE.md','R1_SCOPE_RECEIPT.json']]
exposure=dict(utc=utc(),role='NONAUTHOR_REVISION_EQUIVALENCE',requested_model='gpt-6-astra',requested_effort='ultra',effective_backend='UNKNOWN',
 sequence=['Read complete user attachment and boundary','Complete frozen statement/errata/proof and every v002 manuscript include',
 'Independent carrying reconstruction, including P1364 before detailed C094 P1-P8','Relevant supplied C094 texts and complete source map/classification/historical transitions',
 'Immutable first report and two scope findings','Additional source/evidence checks including C093 exposed return, A separate source and certificate',
 'Same-context bounded v003 recheck of exact changes and all hashes/maps','Final portable report'],
 sequence_limitation='Individual read times are not invented. Successful check and report-save UTC timestamps are in the exact receipts.',
 inputs=[dict(path=n,sha256=sha(base/n),bytes=(base/n).stat().st_size) for n in items],
 frozen_source_read_coverage='All original P lines1-2034, complete S and ERRATA; full v002 main/all sections/all appendices/bibliography; full changed v003 scope contexts and certificate appendix, all other mathematics byte-identical.',
 map_coverage='All232 row source/spans and actual labels checked; all38 E1 records inspected; all11 historical quotes exact.',
 machine_only_details='All certificate JSON parsed, rational array dimensions and source binding checked; not every rational array entry independently recomputed. Large map evidence JSON parsed and validated, underlying mathematical sources fully read.',
 exposure_qualifications=['Mandatory ERRATA revealed old verdict metadata before proof reconstruction','Old source contains historical author prose','C094 old verdicts and C093 returned verdict were seen but not used as premises','A_MATRIX prior author-code exposure retained','No R2 read; no manuscript authoring; no spawned model or service'],
 not_reviewed=['New arithmetic/scattering replay','PDF pixels or a new build','New external literature and priority','Formalization','Unrestricted nonaxisymmetric torus inverse','Private services and absent raw HTTP/proof echo','Canonical or Goal status','R2'])
(out/'EXPOSURE_AND_READ_COVERAGE.json').write_text(json.dumps(exposure,indent=2)+'\n',encoding='utf-8')
first=out/'FIRST_REPORT.md'
assert sha(first)=='9bbba7353c2855ec87455ceee47f6a845e03aa75f63e0c7b773504460549a43e'
report=o/'reviews/REVISION_EQUIVALENCE.md'
binding=dict(utc=utc(),report=dict(path='phase089/reviews/REVISION_EQUIVALENCE.md',sha256=sha(report),bytes=report.stat().st_size),
 first_report_unchanged=True,first_report_sha256=sha(first),freeze='phase089/review_freeze/v003',
 freeze_binding_sha256=sha(f/'INPUT_BINDING.json'),pdf_sha256=sha(f/'manuscript/main.pdf'),
 outputs=[dict(path='phase089/reviews/R1/'+p.name,sha256=sha(p),bytes=p.stat().st_size) for p in sorted(out.iterdir()) if p.is_file() and p.name not in ['FINAL_REPORT_BINDING.json','CHECKSUMS.sha256']],
 limitation='R1 editorial comparison and read-only hash/diff checks; no original-goal, service or formal verdict.')
(out/'FINAL_REPORT_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
files=sorted(p for p in out.iterdir() if p.is_file() and p.name!='CHECKSUMS.sha256')
lines=[sha(p)+'  '+p.name for p in files]
lines.append(sha(report)+'  ../REVISION_EQUIVALENCE.md')
(out/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(dict(utc=binding['utc'],report=binding['report'],binding_sha256=sha(out/'FINAL_REPORT_BINDING.json'),checksums_sha256=sha(out/'CHECKSUMS.sha256'),first_report_unchanged=True),indent=2))
