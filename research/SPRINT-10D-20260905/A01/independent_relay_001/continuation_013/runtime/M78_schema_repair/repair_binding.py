"""Prepare, or explicitly apply once, the M78 export-binding schema repair.

Default prepares only this NEW private directory. --apply is root-owned.
No mathematical payload, submitted request, old preparation, or validator is
modified. No Git/network/verifier/certificate execution is performed.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, importlib.util, json, sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
DEST = RELAY/'continuation_013/second_order_realization'
PREP = RELAY/'.runtime/c013_m78_prepare'
VALIDATOR = RELAY/'continuation_013/runtime/validate_continuation.py'
REQUEST = RELAY/'continuation_013/verification/M78_complete_second_order_range_and_full_load_bound/request.json'
REQUEST_SHA = 'fb7af38ccb3f2567856d25e633e88b87c68b0d14f421c68d0f325da4a4e8aa86'
BINDING = 'EXPORT_BINDING.json'
MANIFEST = 'EXPORT_CHECKSUMS.sha256'
OLD_BINDING = 'EXPORT_BINDING_PRE_SCHEMA_REVIEW.json'
OLD_MANIFEST = 'EXPORT_CHECKSUMS_PRE_SCHEMA_REVIEW.sha256'

def sha(raw): return hashlib.sha256(raw).hexdigest()
def encode(value): return (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def relative(p): return p.resolve().relative_to(RELAY.resolve()).as_posix()
def safe(base,name):
    assert isinstance(name,str) and name and '\\' not in name and ':' not in name
    assert all(part not in ('','.','..') for part in name.split('/'))
    p=(base/name).resolve(); assert p.is_relative_to(base.resolve())
    return p

def validator():
    spec=importlib.util.spec_from_file_location('m78_schema_validator',VALIDATOR)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
    return mod

def inspect(prepared_at):
    assert not (DEST/OLD_BINDING).exists() and not (DEST/OLD_MANIFEST).exists(), 'One-shot: history already exists.'
    v=validator()
    files={p.relative_to(DEST).as_posix():p.read_bytes() for p in DEST.rglob('*') if p.is_file()}
    rows=v.checksum_rows(files[MANIFEST],MANIFEST)
    assert len(rows)==116 and set(rows)==set(files)-{MANIFEST}
    assert all(sha(files[name])==digest for name,digest in rows.items())
    original=json.loads(files[BINDING])
    assert len(original['files'])==115
    assert all(sha(files[r['export_relative']])==r['sha256'] and len(files[r['export_relative']])==r['bytes'] for r in original['files'])
    payload={r['export_relative']:r['sha256'] for r in original['files']}
    assert len(payload)==115 and set(payload)==set(files)-{BINDING,MANIFEST}
    plan_path=DEST/'controller_records/EXPORT_PLAN.json'
    assert plan_path.read_bytes()==(PREP/'EXPORT_PLAN.json').read_bytes()
    plan=load(plan_path)
    source_map={r['export_relative']:r['source_relative'] for r in plan['files']}
    assert len(source_map)==102
    controllers=[n for n in payload if n.startswith('controller_records/')]
    assert len(controllers)==12
    for name in controllers:
        source_map[name]=relative(safe(PREP,name.removeprefix('controller_records/')))
    assert len(source_map)==114
    canonical_rows=[]
    for old in original['files']:
        name=old['export_relative']
        if name not in source_map: continue
        source=safe(RELAY,source_map[name]); raw=source.read_bytes()
        assert raw==files[name], 'Source/export mismatch: '+name
        canonical_rows.append({'source_relative':relative(source),'export_relative':name,
                               'source_sha256':sha(raw),'export_sha256':sha(files[name]),
                               'bytes':len(raw),'byte_exact':True})
    assert len(canonical_rows)==114
    excerpt=plan['bounded_failure_excerpt']
    assert original['bounded_failure_excerpt']==excerpt
    assert set(payload)-set(source_map)=={excerpt['export_relative']}
    source=safe(RELAY,excerpt['source_relative']); raw=source.read_bytes()
    start,end=excerpt['source_byte_start'],excerpt['source_byte_end_exclusive']
    assert sha(raw)==excerpt['source_full_sha256']
    assert raw[start:end]==files[excerpt['export_relative']]
    canonical_excerpt={'source_relative':relative(source),'export_relative':excerpt['export_relative'],
                       'source_file_sha256':sha(raw),'source_file_bytes':len(raw),
                       'source_start_byte':start,'source_end_byte_exclusive':end,
                       'export_sha256':sha(raw[start:end]),'bytes':end-start,
                       'byte_exact_contiguous_excerpt':True,
                       'source_first_line':excerpt['source_first_line'],'source_last_line':excerpt['source_last_line']}
    assert sha(REQUEST.read_bytes())==REQUEST_SHA, 'Submitted request changed.'
    canonical={k:value for k,value in original.items() if k not in ('files','bounded_failure_excerpt','noncyclic')}
    canonical.update(destination_relative_to_relay=relative(DEST),files=canonical_rows,excerpts=[canonical_excerpt])
    canonical['schema_repair']={'prepared_at_utc':prepared_at,
        'scope':'Canonical metadata fields only. All 115 original payload bytes and the already-submitted request remain unchanged.',
        'preserved_original_binding':OLD_BINDING,'preserved_original_binding_sha256':sha(files[BINDING]),
        'preserved_original_export_manifest':OLD_MANIFEST,'preserved_original_export_manifest_sha256':sha(files[MANIFEST]),
        'original_export_manifest_rows_verified':116,'original_payload_count_preserved':115,
        'whole_file_rows':114,'excerpt_rows':1,'existing_request_sha256':REQUEST_SHA,
        'validator_source_sha256':sha(VALIDATOR.read_bytes()),
        'export_time_metadata_note':'Other retained export metadata records the original export before the later native request; this schema repair neither submits nor changes that request.'}
    canonical['noncyclic']='EXPORT_CHECKSUMS.sha256 excludes only itself. It includes both byte-exact pre-schema history files and the corrected binding. The corrected binding hashes only the old manifest, never the enclosing new manifest; the old manifest predates both history copies.'
    proposed=dict(files)
    proposed[OLD_BINDING]=files[BINDING]; proposed[OLD_MANIFEST]=files[MANIFEST]
    proposed[BINDING]=encode(canonical)
    prospective={relative(DEST)+'/'+name:raw for name,raw in proposed.items()}
    report=v.check_exports(prospective,require_current=False)
    assert report['complete_selected_binding_rows_checked']==114 and report['selected_excerpt_rows_checked']==1
    assert report['private_provenance_files_opened']==0
    checksum_names=sorted(set(proposed)-{MANIFEST})
    assert len(checksum_names)==118
    proposed[MANIFEST]=''.join(sha(proposed[n])+'  '+n+'\n' for n in checksum_names).encode('utf-8')
    assert len(proposed)==119
    old_schema_error=None
    try:
        v.check_exports({relative(DEST)+'/'+n:raw for n,raw in files.items()},require_current=False)
    except v.ValidationError as exc: old_schema_error=str(exc)
    assert old_schema_error and 'binding destination differs' in old_schema_error
    audit={'prepared_at_utc':prepared_at,'original_export_manifest_count':116,'original_export_manifest_all_match':True,
           'old_binding_sha256':sha(files[BINDING]),'old_manifest_sha256':sha(files[MANIFEST]),
           'canonical_binding_sha256':sha(proposed[BINDING]),'new_manifest_sha256':sha(proposed[MANIFEST]),
           'new_manifest_count':118,'new_directory_file_count':119,'payload_count':115,'payload':payload,
           'old_schema_failure':old_schema_error,'unchanged_validator_isolated_schema_check':report,
           'validator_source_sha256':sha(VALIDATOR.read_bytes()),'request_sha256':REQUEST_SHA,
           'validation_scope':'In-memory call of unchanged check_exports(require_current=False) on this isolated packet; not a Git/index publication validation.',
           'public_repair_executed':False,'native_request_submitted_by_repair':False}
    return files,proposed,audit

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--apply',action='store_true'); args=parser.parse_args()
    if args.apply:
        frozen=load(HERE/'REPAIR_PLAN.json')
        before,after,audit=inspect(frozen['prepared_at_utc'])
        assert audit==frozen,'Prepared inputs or intent changed.'
        assert (HERE/'EXPORT_BINDING.CANONICAL.json').read_bytes()==after[BINDING]
        assert (HERE/'EXPORT_CHECKSUMS.CANONICAL.sha256').read_bytes()==after[MANIFEST]
        for name in (OLD_BINDING,OLD_MANIFEST):
            with (DEST/name).open('xb') as f: f.write(after[name])
        # These two metadata files are the only existing public files changed.
        (DEST/BINDING).write_bytes(after[BINDING])
        (DEST/MANIFEST).write_bytes(after[MANIFEST])
        actual={p.relative_to(DEST).as_posix():p.read_bytes() for p in DEST.rglob('*') if p.is_file()}
        assert actual==after
        assert all(sha(actual[n])==h for n,h in frozen['payload'].items())
        assert sha(REQUEST.read_bytes())==REQUEST_SHA
        result={'applied':True,'all_115_original_payloads_byte_unchanged':True,
                'original_history_snapshots_byte_exact':True,'new_manifest_rows':118,
                'canonical_binding_sha256':sha(actual[BINDING]),'new_manifest_sha256':sha(actual[MANIFEST]),
                'existing_request_sha256_unchanged':REQUEST_SHA,'submitted_native_request':False}
        (HERE/'APPLY_RESULT.json').write_bytes(encode(result)); print(json.dumps(result)); return
    assert not (HERE/'REPAIR_PLAN.json').exists(),'Preparation already exists; preserve it.'
    before,after,audit=inspect(datetime.now(timezone.utc).isoformat())
    (HERE/'REPAIR_PLAN.json').write_bytes(encode(audit))
    (HERE/'EXPORT_BINDING.CANONICAL.json').write_bytes(after[BINDING])
    (HERE/'EXPORT_CHECKSUMS.CANONICAL.sha256').write_bytes(after[MANIFEST])
    text='''Schema-only repair is PREPARED, not applied. Existing 116/116 export rows match.
The unchanged validator's isolated check_exports accepts the proposed 114 whole
file rows and one separately typed excerpt. The real old-schema failure is
retained in REPAIR_PLAN.json. This is not a Git/index publication validation.

Root execution from the relay root:
  python.exe -B .runtime/c013_m78_schema_repair/repair_binding.py --apply

The script first rechecks every old file/source, both reviewed proposed files,
the unchanged validator, and submitted request hash. It preserves original
binding and manifest bytes under the requested PRE_SCHEMA_REVIEW names, then
changes only those two active metadata files. New checksums have 118 rows and
include both histories, excluding only themselves. All 115 payloads remain
byte-exact; old frozen preparation, mathematical sources, spec, request and
validator are never modified. Root owns the already-authorized public repair.
No native verifier, Git, network, installation or certificate is invoked.
'''
    (HERE/'README.txt').write_text(text,encoding='utf-8')
    print(json.dumps({k:audit[k] for k in ['original_export_manifest_count','new_manifest_count','payload_count','canonical_binding_sha256','new_manifest_sha256','old_schema_failure']}))
    print(json.dumps(audit['unchanged_validator_isolated_schema_check']))

if __name__=='__main__': main()
