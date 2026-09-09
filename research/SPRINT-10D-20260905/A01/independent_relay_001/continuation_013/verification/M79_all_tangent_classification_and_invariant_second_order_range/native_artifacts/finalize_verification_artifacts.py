"""Assemble immutable audit records after native verification output is written."""
from pathlib import Path
import hashlib
import json
import shutil

root=Path(__file__).resolve().parent
run_id=root.name
workspace=root.parent.parent
memory=workspace/'memory'/run_id
output=json.loads((root/'verification.json').read_text(encoding='utf-8'))
assert set(output)=={'verification_report','verdict','repair_hints'}
assert output['verdict']=='correct' and output['repair_hints']==''
assert output['verification_report']['critical_errors']==[]
assert output['verification_report']['gaps']==[]
snapshot=root/'review_records'
snapshot.mkdir(exist_ok=False)
counts={}
for channel in ['statement_checks','reference_checks','verification_reports','failed_checks','events']:
    source=memory/(channel+'.jsonl')
    data=source.read_bytes() if source.exists() else b''
    records=[json.loads(line) for line in data.decode('utf-8').splitlines() if line.strip()]
    counts[channel]=len(records)
    if channel in ['statement_checks','reference_checks']:
        for item in records:
            assert not item['record'].get('critical_errors')
            assert not item['record'].get('gaps')
    if channel=='failed_checks': assert not records
    (snapshot/(channel+'.jsonl')).write_bytes(data)
assert counts['statement_checks']>=29 and counts['reference_checks']>=4

audit=root/'certificate_audit'
checked=0
for line in (audit/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    digest,relative=line.split('  ',1)
    path=audit/relative
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,relative
    checked+=1
rowdata=json.loads((audit/'ALL_8253_ROW_COMPARISONS.json').read_text())
assert len(rowdata['rows'])==8253
assert all(row['independent_strict_comparison'] and row['replayed_strict_comparison'] for row in rowdata['rows'])
state={
 'run_id':run_id,'terminal_verdict':'PROVED','native_verdict':'correct',
 'acceptance_scope':'Entire six-item normalized scoped statement with explicit derivative amendment; no original endpoint promotion',
 'normalized_statement_sha256':'580127d1fc574e755092f03f07b98b80b7defe86fa3d8ff822f9bbd7b42d1093',
 'RH_MODE':'RETHLAS_ONLY','history_visibility':'Current input, reproduced retained dependencies, explicitly supplied references and fresh work',
 'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','effective_backend':'UNVERIFIED',
 'critical_errors':[],'gaps':[],
 'independent_finite_blocks':252,'independent_matching_inverse_rows':8253,
 'additional_first_order_and_side_inverse_rows':256,
 'strengthened_full_load_replayed':True,'fresh_finite_scan_rows':699,'fresh_finite_scan_ratios':599,
 'original_A_proved':False,'original_B_constructed':False,
 'actual_residual_rapid_decrease_decided':False,'nonlinear_continuation_established':False,
 'first_open_arrow':'ACTUAL complete invariant Delta_l/chi_l -> rapid decrease or a proved infinite-subsequence failure',
 'done_when_status':'Complete: entire submitted scoped proof audited, all required inverse rows independently compared, findings persisted and native verification.json written',
 'project_control_modified':False,'goal_modified':False,'git_modified':False,'B_modified':False,
 'frozen_author_or_dependency_files_modified':False,'runtime_installed_or_upgraded':False,
 'publication_performed':False,'formalization_claimed':False
}
(root/'STATE_DELTA.json').write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
report={'verification_output_sha256':hashlib.sha256((root/'verification.json').read_bytes()).hexdigest(),
        'review_record_counts':counts,'helper_manifest_entries_verified':checked,
        'all_8253_comparison_flags_verified':True,'manifest_exclusions':['root CHECKSUMS.sha256','live log.md'],
        'checks_passed':True}
(root/'FINAL_ARTIFACT_CHECK.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
paths=sorted(path for path in root.rglob('*') if path.is_file() and path.name!='log.md' and path!=root/'CHECKSUMS.sha256')
lines=[hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(root).as_posix() for path in paths]
(root/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
for line in lines:
    digest,relative=line.split('  ',1)
    assert hashlib.sha256((root/relative).read_bytes()).hexdigest()==digest
print(json.dumps({'verification_output':str(root/'verification.json'),'manifest_entries':len(lines),**report},indent=2))
