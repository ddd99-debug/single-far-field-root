from pathlib import Path
import json,hashlib,difflib
from datetime import datetime,timezone
P=Path(__file__).resolve().parent;B=P.parent.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
old=(P/'SOURCE_PROOF.md').read_bytes();src=B/'continuation_016/root_tangential_borel/PROOF.md';new=src.read_bytes()
assert (B/'continuation_016/root_tangential_borel/PROOF_v1.md').read_bytes()==old
assert old.split(b'## 4.',1)[0]==new.split(b'## 4.',1)[0]
tail=b'The two primary literature checks'
assert old.split(tail,1)[1]==new.split(tail,1)[1]
assert not (P/'FINAL_SOURCE_PROOF.md').exists();(P/'FINAL_SOURCE_PROOF.md').write_bytes(new)
(P/'SOURCE_REVISION.diff').write_bytes(''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='original PROOF_v1',tofile='revised PROOF')).encode())
a=(P/'exact_attacks.py').read_bytes();b=(P/'exact_attacks_v2.py').read_bytes()
assert b==a.replace(b'*b**(n-m)/factorial(m) for m',b'*b**(n-m)/factorial(m)**2 for m')
(P/'CHECKER_REVISION.diff').write_bytes(''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile='failed checker v1',tofile='corrected checker v2')).encode())
binding={'source_path':str(src),'bytes':len(new),'sha256':sha(new),'old_bytes':len(old),'old_sha256':sha(old),'source_archive_old_exact_equal':True,'full_final_read_tool':'1bb07c','sections1_to3_byte_unchanged':True,'literature_suffix_byte_unchanged':True,'only_section4_paragraph_changed':True,'captured_utc':datetime.now(timezone.utc).isoformat()}
(P/'FINAL_SOURCE_BINDING.json').write_bytes((json.dumps(binding,indent=2)+'\n').encode())
receipt={'status':'BOUNDED_AUTHOR_REVIEW_COMPLETE','mathematical_verdict':'No error found in revised Sections1--3 and corrected Section4 within stated hypotheses; author review only, not fresh acceptance',
 'failed_check':{'tool':'9e844a','exit_code':1,'cause':'checker formula incorrectly used m! rather than (m!)^2; original math source correct; original code preserved'},
 'successful_check':{'tool':'4aeaab','exit_code':0,'coefficient_checks':243,'ode_checks':243,'I0_checks':61,'exact_finite_tangential_samples':10,'output_sha256':sha((P/'EXACT_OUTPUT.json').read_bytes())},
 'root_revision':'Source original snapshot and actual PROOF_v1 bytes equal. Final full read and exact diff show only the Section4 scope paragraph change.',
 'proof_hypotheses_imported_from_live_work':False,'native_model_POST_calls':False,'new_source_file_writes':False,'actual_source_lower_claimed':False}
(P/'ACTUAL_RECEIPT.json').write_bytes((json.dumps(receipt,indent=2)+'\n').encode())
rows=[]
for f in sorted(P.iterdir()):
 if f.is_file():rows.append({'path':f.name,'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())})
(P/'MANIFEST.json').write_bytes((json.dumps({'status':'FROZEN_PRIVATE_AUTHOR_REVIEW','files':rows},indent=2)+'\n').encode())
lines=[r['sha256']+'  '+r['path']for r in rows]+[sha((P/'MANIFEST.json').read_bytes())+'  MANIFEST.json']
(P/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode())
for r in rows:assert sha((P/r['path']).read_bytes())==r['sha256']
assert src.read_bytes()==new
print(json.dumps({'status':'SEALED_AUTHOR_REVIEW','files':len(rows)+2,'source':binding,
 'review_bytes':(P/'AUTHOR_REVIEW.md').stat().st_size,'review_sha256':sha((P/'AUTHOR_REVIEW.md').read_bytes()),
 'manifest_sha256':sha((P/'MANIFEST.json').read_bytes()),'checksums_sha256':sha((P/'CHECKSUMS.sha256').read_bytes())},indent=2))

