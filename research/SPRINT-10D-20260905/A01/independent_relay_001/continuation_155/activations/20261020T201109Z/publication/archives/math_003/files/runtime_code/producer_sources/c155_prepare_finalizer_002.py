from pathlib import Path
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
R=A/'runtime'
s=Path('G:/c155_finalize_math_001.py').read_text(encoding='utf8').replace("V=O/'review_001'","V=O/'review_002'").replace('../review_001/','../review_002/').replace('math/review_001/','math/review_002/')
s=s.replace('This is RETHLAS_VERIFIED_NONFORMAL, not Lean.', 'This is RETHLAS_VERIFIED_NONFORMAL, not Lean. The first full native review returned wrong: the submitted dual test normalizations were incomplete and one Hilbert residual used the wrong conjugation. Those original bytes and return remain in ../review_001/. A single concentrated repair supplied the exact physical test identities, corrected the bilinear residual and clarified alpha; ../review_002/REPAIR.md and PROOF_DIFF.patch record every change. The revised full chain was re-reviewed independently; no old correct was inherited.')
s=s.replace('## First unproved arrow and next decision', 'The native theorem-search MCP reported an approval-policy refusal; that record is preserved. No permission was changed or rejected endpoint retried. The reviewer separately used the already available public web tool for primary-source checks. These tool observations are distinct from the mathematical rejection and repair.\n\n## First unproved arrow and next decision')
s=s.replace('- ../packet_001/ — original author freeze, unchanged.', '- ../packet_001/ — original author freeze, unchanged.\n- ../review_001/ — first actual wrong return and full original submitted bytes.\n- ../review_002/REPAIR.md, PROOF_DIFF.patch and REPAIR_BINDING.json — single concentrated revision with exact byte bindings.')
p=Path('G:/c155_finalize_math_002.py');assert not p.exists();p.write_text(s,encoding='utf8',newline='\n')
p=R/'finish_c155_controls_001.py';s=p.read_text(encoding='utf8').replace('O / "review_001/ACCEPTANCE.json"','O / "review_002/ACCEPTANCE.json"');p.write_text(s,encoding='utf8',newline='\n')
prod=R/'producer_sources';prod.mkdir(exist_ok=True)
files=[]
import hashlib,json
for p in sorted(Path('G:/').glob('c155_*.py')):
 target=prod/p.name
 if target.exists():assert target.read_bytes()==p.read_bytes()
 else:target.write_bytes(p.read_bytes())
 files.append({'source_name':p.name,'copy_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'source_byte_equal':True})
(R/'PRODUCER_SOURCES_BINDING.json').write_text(json.dumps({'files':files,'scope':'Task-local producer code only; presence is not evidence that every prepared script was executed. Actual operations and receipts are authoritative.'},indent=2)+'\n',encoding='utf8')
print('Finalizer prepared for review_002; not executed and no acceptance presumed.')
