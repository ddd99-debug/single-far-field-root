from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c136'
assert (A/'runtime/controller/STOP_EVIDENCE.json').is_file(), 'Inventory after safe stop only'
spec=importlib.util.spec_from_file_location('c136_archive',A/'publication/archive_nonmodel_v003.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
sha=lambda b:hashlib.sha256(b).hexdigest()
previous=json.loads((A/'publication/LAST_PUBLICATION.json').read_bytes())
rows=[];excluded=[]
for group,root in [('math',M),('input',A/'input')]:
    for p in sorted(root.rglob('*')):
        if not p.is_file():continue
        r=p.relative_to(root)
        if r.as_posix()=='ROOT_RESULTS_INDEX.json':continue
        if not mod.allowed_math(r):
            excluded.append({'logical_path':group+'/'+r.as_posix(),'reason':'outside artifact allowlist'});continue
        raw=p.read_bytes();mod.public_bytes(raw)
        logical=group+'/'+r.as_posix()
        row={'logical_path':logical,'bytes':len(raw),'sha256':sha(raw)}
        old=previous['files'].get(logical)
        if old and old.get('sha256')==row['sha256']:
            row.update({'fixed_commit':old['remote_commit'],'repository_path':old['remote_path'],'url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+old['remote_commit']+'/'+old['remote_path']})
        else:row['publication_location']='This final snapshot MANIFEST.json maps the logical path to immutable commit/path after publication.'
        if r.name in ('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md'):
            row['evidence']='NATIVE_CORRECT_EXACT_PACKET001'
        elif r.as_posix().startswith('review_001/'):
            row['evidence']='ACTUAL_NATIVE_REVIEW_OR_BINDING'
        elif r.name in ('PROOF.md','DEPENDENCIES.md'):
            row['evidence']='MIXED_EXPLICIT_SCOPE: frozen packet001 accepted; later 8A-8D AUTHOR_RESEARCH'
        else:row['evidence']='See stated object scope; no acceptance inferred from inclusion'
        rows.append(row)
value={'schema':'c136-complete-object-index-v1','created_utc':datetime.now(timezone.utc).isoformat(),'run_id':'C136_20261014T200122Z','N':'OPEN','CB':'OPEN','self_hash_excluded':True,'all_approved_math_and_input_objects':rows,'excluded_from_this_index':excluded,'runtime_and_controller_index':'Final archive MANIFEST.json also lists run prompt, role/config/status metadata and prior exact readback receipts. Private transcripts/reasoning and credentials are never archived.','acceptance_scope':'Only immutable packet001 (A)-(C), independent native correct; not general N, later author work, global novelty, Lean or human review.'}
(M/'ROOT_RESULTS_INDEX.json').write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'indexed_objects':len(rows),'excluded':len(excluded),'index_sha256':sha((M/'ROOT_RESULTS_INDEX.json').read_bytes())}))
