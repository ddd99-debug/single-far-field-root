"""Document/hash inventory only; no mathematical computation or publication."""
from pathlib import Path
import json, hashlib, datetime
root=Path.cwd(); stage=root/'stages/20261011T164627Z'
ops=Path('/home/ddd/src/Pharos/runtime/ops/20261011T164627Z')
registry=json.loads((ops/'PUBLISHED_SNAPSHOTS.json').read_text())
byhash={}; receipts=[]
for item in registry['snapshots']:
    receipt=ops/item['readback_receipt']
    if not receipt.is_file():
        receipts.append({'name':receipt.name,'available':False});continue
    r=json.loads(receipt.read_text())
    receipts.append({'name':receipt.name,'available':True,'commit':r.get('payload_commit'),'all_paths_readback':r.get('all_paths_readback'),'files_count':r.get('files_count')})
    if not r.get('all_paths_readback'):continue
    for f in r.get('files',[]):
        if not (f.get('remote_bytes_equal') and f.get('path_bound')):continue
        byhash.setdefault(f['sha256'],[]).append({'commit':r['payload_commit'],'path':f['path'],'bytes':f['bytes'],'sha256':f['sha256'],'git_blob_sha1':f.get('git_blob_sha1'),'url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+r['payload_commit']+'/'+f['path'],'readback_receipt':receipt.name})
files=[]
for d in ('math-main','results','literature','delivery/dependencies'):
    for f in (stage/d).rglob('*'):
        if f.is_file() and f.suffix in ('.md','.mmd','.tex','.json','.txt','.py','.js'):
            files.append(f)
for name in ('BASELINE_USE.md','N_FRONTIER.md','X_FRONTIER.md','ROUTES.md','DEPENDENCY_GRAPH.mmd','SOURCE_ACCOUNTING.md','STATE_DELTA.json','PROGRESS.md'):
    files.append(stage/name)
files+=list((stage/'control').glob('FACT_BINDING_*_MAIN.json'))
files+=list((stage/'control').glob('MAIN_READING_*.json'))
files+=list((stage/'control').glob('*SOURCE*BINDING*.json'))
files+=list((stage/'control').glob('BEAT_*.md'))
files+=list((stage/'control').glob('OPS_HEARTBEAT*.md'))
files+=list((root/'computation').glob('max2_round19*'))
for worker in ('max','max2'):
    files += [f for f in (root/'worker_report'/worker).glob('20261011T*.md') if f.name>='20261011T165000Z.md']
files.append(stage/'RESULT.md')
files.append(stage/'control/FINAL_MACRO_ASSESSMENT.md')
files.append(stage/'control/MAIN_SHUTDOWN_HANDOFF.md')
files.append(stage/'control/FINAL_MAIN_DOCUMENT_CHECKS.json')
files.append(stage/'control/X23_MAIN_CHECKER_FORMAT_NOTE.md')
files+=list(stage.glob('CHECKPOINT_*.md'))
for f in (stage/'delivery').glob('*.md'):
    if f.name!='UNCONFIRMED_PUBLIC_BYTES.md':files.append(f)
if (stage/'ACTUAL_FACT_INDEX.json').exists():files.append(stage/'ACTUAL_FACT_INDEX.json')
records=[]
for f in sorted(set(files)):
    if not f.is_file():continue
    b=f.read_bytes();h=hashlib.sha256(b).hexdigest()
    rel=str(f.relative_to(stage)) if f.is_relative_to(stage) else '../../'+str(f.relative_to(root))
    if rel.startswith('math-main/'):category='main_unverified_derivation'
    elif rel.startswith('results/'):
        name=f.name
        if any(x in name for x in ('VERIFIER_LOG','COMPLETE_VERIFIER','VERIFICATION','NATIVE','BINDING','PAYLOAD','SHA256','INTEGRITY')):category='native_or_binding_evidence'
        elif name.startswith(('FACT_','PREDECESSOR_','DEPENDENCY_')):category='accepted_dependency_copy'
        elif any(x in name for x in ('READING','AUDIT','REPORT','SCOPE','ARROW')):category='author_scope_or_source_audit'
        else:category='candidate_or_mathematical_body'
    elif rel.startswith(('literature/','delivery/dependencies/','control/OPS_HEARTBEAT')):category='source_audit_or_advice'
    elif rel.startswith('../../computation/'):category='native_compute_script_or_evidence_not_proof'
    else:category='main_control_or_status'
    matches=[m for m in byhash.get(h,[]) if m['bytes']==len(b)]
    records.append({'local_path':rel,'category':category,'bytes':len(b),'sha256':h,'exact_current_bytes_in_confirmed_archive':bool(matches),'public_matches':matches})
unmatched=[x['local_path'] for x in records if not x['exact_current_bytes_in_confirmed_archive']]
out={'as_of_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Public mathematical bodies, sources/audits, exact review evidence and selected main status. NOT a mirror of the local filesystem. Private homes/memory/auth/raw worker transcripts, third-party PDFs and bulk old sources excluded.','status_semantics':'Publication matches are exact content bytes at recorded fixed paths/commits with all-path remote readback, including duplicate content at an alternate archive name. A match is not acceptance or cognitive reading. Unmatched means not confirmed by this registry snapshot, possibly pending publication.','registry':registry,'readback_receipts':receipts,'files':records,'unconfirmed_current_paths':unmatched,'summary':{'indexed_files':len(records),'exact_content_matches':len(records)-len(unmatched),'not_yet_confirmed_current_bytes':len(unmatched)},'no_next_stage':True}
(stage/'delivery/MATHEMATICS_INVENTORY.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
md='# Current public-mathematics inventory\n\nAs of '+out['as_of_utc']+'. This is a content-coverage index, not a complete filesystem mirror.\n\n'+json.dumps(out['summary'])+'\n\nThe exact fixed commit/path links and byte/hash matches are in MATHEMATICS_INVENTORY.json. Every unconfirmed current path follows; this does not assert it was never published in another version. Later worker files require an updated inventory before final archival.\n\n'
md+='\n'.join('- `'+x+'`' for x in unmatched)+'\n'
(stage/'delivery/UNCONFIRMED_PUBLIC_BYTES.md').write_text(md)
print(json.dumps(out['summary']))
