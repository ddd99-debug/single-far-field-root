"""Seal only this private package; no mathematical upstream program is run."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
B=D.parent.parent
def sha(raw): return hashlib.sha256(raw).hexdigest()
def put(name,obj):
    p=D/name
    assert not p.exists(),str(p)
    p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())
old=json.loads((D/'SOURCE_RECEIPT.json').read_bytes())
current=B/'.runtime/generation/data/relay001/continuation_016_explicit_source.refs/M02_COMPLETE_PROOF.md'
raw=current.read_bytes()
assert len(raw)==23238
target=D/'sources/M02_CURRENT_GENERIC_COMPLETE_PROOF.md'
assert not target.exists()
target.write_bytes(raw)
assert target.read_bytes()==current.read_bytes()
rows=old['sources']+[{'snapshot':'sources/M02_CURRENT_GENERIC_COMPLETE_PROOF.md','original':str(current),'bytes':len(raw),'sha256':sha(raw),
 'read_scope':'FULL read 1b30d7. Actually used: Lemmas1-4 at m=0 and scalar Lemma5. Different work from the 19886-byte standalone-linear antecedent; not claimed byte-equivalent.'}]
for row in rows:
    assert (D/row['snapshot']).read_bytes()==Path(row['original']).read_bytes()
    assert sha((D/row['snapshot']).read_bytes())==row['sha256']
put('SOURCE_BINDINGS_FINAL.json',{'classification':'FINAL_COMPLETE_ORIGINAL_BYTE_BINDINGS_NOT_VERDICT','at_utc':datetime.now(timezone.utc).isoformat(),'sources':rows,
 'prior_receipt_retained':{'path':'SOURCE_RECEIPT.json','sha256':sha((D/'SOURCE_RECEIPT.json').read_bytes())},
 'M02_filename_collision':'19886-byte standalone linear proof and 23238-byte generic quadratic proof are distinct original works, both complete. Current direct dependency is the latter at m=0 with the bound current mode02 source/report.',
 'no_source_rewritten':True,'B17_provisional':True})
files=[]
for path in sorted(D.rglob('*')):
    if path.is_file():
        data=path.read_bytes()
        files.append({'path':path.relative_to(D).as_posix(),'bytes':len(data),'sha256':sha(data)})
put('MANIFEST.json',{'classification':'PRIVATE_AUTHOR_CONDITIONAL_COMPOSITION_SEAL','at_utc':datetime.now(timezone.utc).isoformat(),
 'files':files,'source_snapshot_count':len(rows),'provisional_B17':True,
 'fresh_verifier_pass':False,'original_problem_or_QTAIL4_claim':False,
 'excluded_from_this_manifest':'This MANIFEST itself, its CHECKSUMS, and post-seal READBACK/SEAL receipts avoid recursive hashes.'})
check=''.join(row['sha256']+'  '+row['path']+'\n' for row in files)
(D/'CHECKSUMS.sha256').write_bytes(check.encode())
assert all(sha((D/r['path']).read_bytes())==r['sha256'] for r in files)
put('READBACK.json',{'classification':'ACTUAL_SEAL_BYTE_READBACK','at_utc':datetime.now(timezone.utc).isoformat(),
 'manifest_sha256':sha((D/'MANIFEST.json').read_bytes()),'checksums_sha256':sha((D/'CHECKSUMS.sha256').read_bytes()),
 'checked_manifest_files':len(files),'checked_full_original_snapshot_pairs':len(rows),
 'all_original_pairs_byte_equal':True,'all_manifest_bytes_equal':True,
 'saved_diagnostic_exit_code':json.loads((D/'EXACT_COMPOSITION_EXECUTION.json').read_bytes())['returncode'],
 'saved_exact_checks':json.loads((D/'exact_composition.stdout.json').read_bytes())['total_exact_checks'],
 'native_math_reexecutions':0,'model_or_verifier_calls':0,'public_edits':0})
core={}
for name in ['STATEMENT.md','PROOF.md','COUNTERATTACKS.md','SOURCE_BINDINGS_FINAL.json','MANIFEST.json','CHECKSUMS.sha256','READBACK.json']:
    data=(D/name).read_bytes();core[name]={'bytes':len(data),'sha256':sha(data)}
put('SEAL.json',{'classification':'SEALED_PRIVATE_CONDITIONAL_AUTHOR_RESULT','at_utc':datetime.now(timezone.utc).isoformat(),'core':core,
 'claim':'If the explicit full-source B17 holds, the original selected quadratic QTAIL fails via the exact actual-source maps. B17 remains provisional here.',
 'new_unresolved_actual_source_error_map_found':False})
print(json.dumps({'files':len(files),'source_pairs':len(rows),'root':str(D),'core':core},indent=2))
