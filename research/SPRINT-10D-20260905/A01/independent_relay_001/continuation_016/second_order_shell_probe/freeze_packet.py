"""Mechanical byte/hash audit and freeze for this candidate packet."""
from pathlib import Path
import hashlib,json,datetime,difflib

P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
binding=json.loads((P/'SOURCE_BINDING.json').read_bytes())
for source,wanted in binding['source_files'].items():
    assert 'continuation_016_all_mode' not in source
    assert sha(Path(source).read_bytes())==wanted
old=(P/'spectral_diagnostics.source.py').read_bytes()
new=(P/'spectral_diagnostics_exposed.py').read_bytes()
needle=b"        'N_enforced': nmax,\n"
assert new==old.replace(needle,needle+b"        '_all_e_l': base_e,\n        '_all_c_l': [z.conj() for z in base_c],\n")
assert sha(new)==binding['modified_copy_sha256']
expected=''.join(difflib.unified_diff(old.decode().splitlines(keepends=True),new.decode().splitlines(keepends=True),fromfile='spectral_diagnostics.source.py',tofile='spectral_diagnostics_exposed.py'))
assert (P/'EXACT_RETURN_DIFF.patch').read_text(encoding='utf-8')==expected
assert sha(old) in binding['source_files'].values()
assert sha((P/'NATIVE_PROOF.source.md').read_bytes()) in binding['source_files'].values()
driver_sha=sha((P/'second_order_probe.py').read_bytes())
for precision in (480,640):
    summary=json.loads((P/f'SUMMARY_p{precision}.json').read_bytes())
    assert summary['script_sha256']==driver_sha
audit=json.loads((P/'NUMERICAL_AUDIT.json').read_bytes())
assert len(audit['precision_field_checks'])==79
assert all(x['fields_equal'] for x in audit['precision_field_checks'])
exclude={'MANIFEST.json','FREEZE.json','CHECKSUMS.sha256'}
files=sorted(x for x in P.iterdir() if x.is_file() and x.name not in exclude)
assert all(x.stat().st_size<500000 for x in files)
manifest={'schema':'second-order-shell-probe-v1','status':'CANDIDATE_AWAITING_FRESH_VERIFICATION',
          'original_target':'OPEN','numerical_status':'DIAGNOSTIC_ONLY',
          'basis':'Actual local bytes after the three completed compute/audit processes; no source manifest substituted for direct hashing.',
          'source_bytes_unchanged':True,'exact_exposed_copy_diff_verified':True,
          'all_79_cross_precision_field_checks_pass':True,
          'all_mode_files_read':False,'new_helpers_or_native_sessions_started':False,
          'files':[{'path':x.name,'length':x.stat().st_size,'sha256':sha(x.read_bytes())} for x in files]}
mb=(json.dumps(manifest,indent=2)+'\n').encode()
(P/'MANIFEST.json').write_bytes(mb)
freeze={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'manifest_sha256':sha(mb),'candidate_scope':'Conditional exact second-order equations/current cancellation/error bridge plus finite diagnostics; no physical pair or original uniqueness claim.',
        'fresh_verifier_result':None,'source_math_proof_sha256':sha((P/'PROOF.md').read_bytes()),
        'source_math_statement_sha256':sha((P/'STATEMENT.md').read_bytes()),
        'actual_process_receipts':'ACTUAL_RUN_RECEIPTS.json'}
(P/'FREEZE.json').write_text(json.dumps(freeze,indent=2)+'\n',encoding='utf-8')
cb=''.join(sha(x.read_bytes())+'  '+x.name+'\n' for x in sorted(P.iterdir()) if x.is_file() and x.name!='CHECKSUMS.sha256').encode()
(P/'CHECKSUMS.sha256').write_bytes(cb)
print(json.dumps({'status':'MECHANICAL_FREEZE_PASS','manifest_sha256':sha(mb),
                  'checksums_sha256':sha(cb),'proof_sha256':freeze['source_math_proof_sha256'],
                  'statement_sha256':freeze['source_math_statement_sha256'],
                  'driver_sha256':driver_sha,'source_files_unchanged':True,
                  'all_files_below_500000':all(x.stat().st_size<500000 for x in P.iterdir() if x.is_file()),
                  'all_file_count':sum(x.is_file() for x in P.iterdir())},indent=2))
