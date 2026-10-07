from pathlib import Path
import hashlib,json,datetime,difflib
relay=Path(r'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001')
out=Path(__file__).resolve().parent
pub=relay/'continuation_012/verification/M73_exact_ATD_cone_identity_and_curvature_countertests'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:p.read_text(encoding='utf-8-sig')
reports=['continuation_012/RESULT.md','continuation_012/VERIFICATION_INDEX.md','PR_BODY.md','continuation_012/ISSUE_REPORT.md']
expected=['2ec9ac49bf878ee65677500787f1ddc807cc41d0027cface3fd289abbdb28947','d99b4724e4b72ac60f8bca26dafa96e4e65d32fbc844b71429833135aa63ebaa','97d44a1e32d98f5ee4ba0d7d768e8c08ca7f9c08475396faca7cbe5a91e69874','e8f351b75cb66b7d01d7c406dae89d20a368d9fa047fcaea48167386d5caec68']
sources=[relay/p for p in reports]+sorted(p for p in pub.rglob('*') if p.is_file())+[relay/'continuation_012/runtime/COMPLETED_NATIVE_VERIFICATIONS.json',relay/'continuation_012/atd_2026_exact_countertest/STATEMENT.md',relay/'continuation_012/atd_2026_exact_countertest/PROOF.md']
sources+=sorted((relay/'continuation_012/verification').glob('M7[012]*/NATIVE_RUN_BINDING.json'))+sorted((relay/'continuation_012/verification').glob('M69*/NATIVE_RUN_BINDING.json'))
rows=[]
for i,p in enumerate(sources,1):
    b=p.read_bytes();q=out/'inputs'/f'{i:02d}_{p.name}'
    q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(b)
    rows.append({'source':p.relative_to(relay).as_posix(),'snapshot':q.relative_to(out).as_posix(),'bytes':len(b),'sha256':sha(p)})
checks=[{'path':p,'expected':e,'actual':sha(relay/p),'match':sha(relay/p)==e} for p,e in zip(reports,expected)]
oldbind=json.loads(read(out.parent/'phase3_m73_pending/INPUT_BINDING.json'))
oldrow=next(x for x in oldbind['inputs'] if x['source']=='continuation_012/RESULT.md')
old=out.parent/'phase3_m73_pending'/oldrow['snapshot']
(out/'RESULT_FROM_PENDING.diff').write_text(''.join(difflib.unified_diff(read(old).splitlines(True),read(relay/reports[0]).splitlines(True),fromfile='M73_PENDING_RESULT',tofile='M73_FINAL_RESULT')),encoding='utf-8')
record={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Final document scope and M73 terminal receipt review only; not Git, CI or publication validation','inputs':rows,'root_expected_report_hashes':checks,'prior_phase1_manifest_sha256':sha(out.parent/'PHASE1_FREEZE_MANIFEST.json'),'prior_phase2_manifest_sha256':sha(out.parent/'phase2/PHASE2_FREEZE_MANIFEST.json'),'prior_phase3_manifest_sha256':sha(out.parent/'phase3_m73_pending/REVIEW_FREEZE_MANIFEST.json')}
(out/'INPUT_BINDING.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'reports':checks},ensure_ascii=False))
assert all(x['match'] for x in checks)
