"""Check the stopped R003 assembly and exact frozen review inputs by bytes.

This is an integrity check, never a mathematical verification verdict.
"""
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent
G=R/'native/generation'
P=G/'results/cb2d/CB2D-R001-20261016'
assert (R/'NATIVE_PROCESS_STOP.json').is_file(), 'Final assembly is not frozen.'
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
manifest=read(P/'PROOF_MANIFEST.json')
compiled=(P/'PROOF.md').read_bytes()
original=(G/'data/cb2d/CB2D-R001-20261016.md').read_bytes()
parts=[]
for row in manifest['parts']:
    source=G/row['path'].replace('\\','/')
    assert source.resolve().is_relative_to(G.resolve()), source
    data=source.read_bytes()
    parts.append({'path':row['path'],'expected_sha256':row['sha256'],
      'actual_sha256':sha(data),'bytes_equal_manifest':len(data)==row['bytes'],
      'hash_matches':sha(data)==row['sha256'].lower(),
      'full_source_bytes_present_in_compendium':data in compiled})
frozen=[]
for fp in sorted((P/'reviews').rglob('frozen/MANIFEST.json')):
    fm=read(fp)
    rows=fm if isinstance(fm,list) else fm.get('files',[])
    if isinstance(rows,dict): rows=[dict(v,path=k) for k,v in rows.items()]
    assert rows, 'Empty or unsupported frozen-input manifest: '+str(fp)
    for row in rows:
        source=Path(row['path'])
        if not source.is_absolute():
            candidates=[G/source,fp.parent/source,fp.parent/source.name]
            source=next((c for c in candidates if c.is_file()),candidates[0])
        assert source.resolve().is_relative_to(G.resolve()), source
        b=source.read_bytes()
        frozen.append({'manifest':fp.relative_to(P).as_posix(),
          'source':source.relative_to(G).as_posix(),
          'hash_matches':sha(b)==row['sha256'].lower(),
          'bytes_match':len(b)==row['bytes']})
reports=[]
for rp in sorted((P/'reviews').rglob('FIRST_REPORT*.md')):
    b=rp.read_bytes()
    reports.append({'path':rp.relative_to(P).as_posix(),'bytes':len(b),'sha256':sha(b)})
report_freezes=[]
supplement_freezes=[]
for fp in sorted((P/'reviews').rglob('FREEZE_MANIFEST.json')):
    fm=read(fp)
    if not fm.get('report_sha256'): continue
    rp=fp.parent/fm['report']
    b=rp.read_bytes()
    report_freezes.append({'manifest':fp.relative_to(P).as_posix(),
      'report':rp.relative_to(P).as_posix(),'hash_matches':sha(b)==fm['report_sha256'].lower(),
      'bytes_match':len(b)==fm['report_bytes'],'frozen_at_utc':fm.get('frozen_at_utc')})
for fp in sorted((P/'reviews').rglob('FIRST_REPORT_FREEZE.json')):
    fm=read(fp)
    rp=G/fm['path'] if fm.get('path') else fp.parent/'FIRST_REPORT.md'
    assert rp.resolve().is_relative_to(G.resolve()),rp
    b=rp.read_bytes()
    report_freezes.append({'manifest':fp.relative_to(P).as_posix(),
      'report':rp.relative_to(P).as_posix(),'hash_matches':sha(b)==fm['sha256'].lower(),
      'bytes_match':len(b)==fm['bytes'],'frozen_at_utc':fm.get('frozen_utc',fm.get('frozen_at_utc',fm.get('utc')))})
    if fm.get('supplement_path'):
        sp=G/fm['supplement_path']
        assert sp.resolve().is_relative_to(G.resolve()),sp
        sb=sp.read_bytes()
        supplement_freezes.append({'manifest':fp.relative_to(P).as_posix(),
          'supplement':sp.relative_to(P).as_posix(),
          'hash_matches':sha(sb)==fm['supplement_sha256'].lower(),
          'bytes':len(sb),
          'independently_approved_in_this_receipt':fm.get('supplement_independently_approved',False)})
log=(R/'VERIFIER_SERVER.log').read_text(encoding='utf-8',errors='replace')
result=(P/'RESULT.md').read_text(encoding='utf-8-sig')
evidence={
 'observed_at_utc':datetime.now(timezone.utc).isoformat(),
 'verification_kind':'Integrity and explicit scope flags only; not a mathematical proof verdict.',
 'compendium_sha256_matches':sha(compiled)==manifest['compiled_sha256'].lower(),
 'original_problem_sha256_matches':sha(original)==manifest['original_target_sha256'].lower(),
 'original_problem_matches_fixed_baseline':sha(original)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876',
 'complete_original_problem_bytes_present':original in compiled,
 'parts':parts,'frozen_review_inputs':frozen,'scoped_first_report_files':reports,'first_report_freeze_checks':report_freezes,
 'reviewer_supplement_freeze_checks':supplement_freezes,
 'every_first_report_has_freeze_receipt':all(x['path'] in {y['report'] for y in report_freezes} for x in reports),
 'result_explicitly_unresolved':'UNRESOLVED' in result and 'NOT_COVERED' in result,
 'verified_blueprint_absent':not (P/'blueprint_verified.md').exists(),
 'owned_verifier_post_verify_log_count':sum('POST /verify' in s for s in log.splitlines()),
 'limits':'Frozen scope review is not whole-target Rethlas or Lean verification; the POST count concerns only the owned 8193 access log.'}
evidence['all_assembly_checks_pass']=all([
 evidence['compendium_sha256_matches'],evidence['original_problem_sha256_matches'],
 evidence['original_problem_matches_fixed_baseline'],evidence['complete_original_problem_bytes_present'],
 evidence['result_explicitly_unresolved'],evidence['verified_blueprint_absent'],
 bool(parts),bool(frozen),bool(reports),bool(report_freezes),evidence['every_first_report_has_freeze_receipt'],
 all(x['hash_matches'] and x['bytes_equal_manifest'] and x['full_source_bytes_present_in_compendium'] for x in parts),
 all(x['hash_matches'] and x['bytes_match'] for x in frozen),
 all(x['hash_matches'] and x['bytes_match'] for x in report_freezes),
 all(x['hash_matches'] for x in supplement_freezes)])
(R/'FINAL_PACKET_AUDIT.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(evidence,ensure_ascii=False))
assert evidence['all_assembly_checks_pass']
