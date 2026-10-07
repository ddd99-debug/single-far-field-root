from pathlib import Path
import hashlib,json,datetime,re
relay=Path(r'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001')
out=Path(__file__).resolve().parent
pub=relay/'continuation_012/verification/M73_exact_ATD_cone_identity_and_curvature_countertests'
native=relay/'.runtime/verification/results/20260909T061726Z_1bec7f4651ae'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:p.read_text(encoding='utf-8-sig')
obj=lambda p:json.loads(read(p))
norm=lambda s:s.replace('\r\n','\n').replace('\r','\n').strip()
checks=[]; sources={}
def bind(p):
    sources[p.relative_to(relay).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
    return p
def check(name,ok,details=None):checks.append({'check':name,'pass':bool(ok),'details':details})
b=obj(bind(pub/'NATIVE_RUN_BINDING.json')); req=obj(bind(pub/'request.json')); res=obj(bind(pub/'response.raw.json')); tr=obj(bind(pub/'TRANSPORT.json'))
nv=obj(bind(native/'verification.json')); prompt=read(bind(native/'prompt.md'))
st=norm(prompt.split('Statement:',1)[1].split('Proof:',1)[0]); pf=norm(prompt.split('Proof:',1)[1].rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])
check('original pending request unchanged',sha(pub/'request.json')=='259d90b7f3c910a01486e65334420656443530e29eaa66e89e1b6ae593a65eff')
check('complete statement request public prompt binding',norm(req['statement'])==norm(read(bind(pub/'statement.md'))) and st.startswith(norm(req['statement'])) and st[len(norm(req['statement'])):].strip() in ('','.'))
check('complete proof request public prompt binding',norm(req['proof'])==norm(read(bind(pub/'proof.md'))) and pf==norm(req['proof']))
check('response equals actual native verdict',res==nv)
check('actual correct zero errors zero gaps',nv['verdict']=='correct' and nv['verification_report']['critical_errors']==[] and nv['verification_report']['gaps']==[])
check('transport FINISHED and hash fields bind actual input/output',tr['state']=='FINISHED' and tr['request_sha256']==sha(pub/'request.json') and tr['response_sha256']==sha(pub/'response.raw.json'),tr)
check('native run identity and prompt/verdict binding',b['run_id']==native.name and b['request_sha256']==sha(pub/'request.json') and b['native_prompt_sha256']==sha(native/'prompt.md') and b['native_verdict_sha256']==sha(native/'verification.json'))
for group in ['native_artifacts','complete_audits']:
    ex=obj(bind(pub/group/'EXPORT_BINDING.json'))
    for row in ex['files']:
        source=bind(relay/row['source_relative']); export=bind(pub/group/row['export_relative'])
        check('byte-exact export '+group+'/'+row['export_relative'],source.read_bytes()==export.read_bytes() and sha(source)==row['source_sha256']==row['export_sha256'] and source.stat().st_size==row['bytes'])
manifest=bind(native/'CHECKSUMS.sha256'); rows=[]
for line in read(manifest).splitlines():
    expected,path=line.split('  ',1); p=(native/path).resolve();assert p.is_relative_to(native.resolve())
    actual=sha(p);rows.append({'path':path,'expected':expected,'actual':actual,'match':expected==actual})
check('all 73 actual native checksum rows match',len(rows)==73 and all(x['match'] for x in rows))
check('runtime live log excluded from native manifest',all(x['path']!='log.md' for x in rows) and 'excludes itself and the runtime-owned live log.md' in read(pub/'complete_audits/CHECKSUM_SCOPE.md'))
check('native checksum manifest preserved byte-exact',manifest.read_bytes()==bind(pub/'native_artifacts/native_CHECKSUMS.sha256').read_bytes() and sha(manifest)==b['actual_checksum_check']['checksum_sha256'])
labels=obj(bind(pub/'COMPLETION_AND_LANE_LABELS.json'))
check('label record matches actual terminal check',labels['actual_native_run']==native.name and labels['request_sha256']==sha(pub/'request.json') and labels['actual_native_checksum_check']==b['actual_checksum_check'] and labels['native_root_verdict']=='correct')
check('retained primary PDF hash present in matching native rows',any(x['actual']==labels['primary_pdf_sha256'] and x['path'].lower().endswith('.pdf') for x in rows))
check('source failure label scoped to source formula integrity','Terminal verdict for integrity of the audited source formulas: AUDIT_FAILED.' in read(pub/'complete_audits/source_audit/RESULT.md'))
check('portability checkpoint retains completed local deductions','This lane\'s CHECKPOINT records the unresolved original arrow; the bounded audit itself is complete.' in read(pub/'complete_audits/portability_audit/RESULT.md'))
check('exact final normal clarification in submitted request','for the upward graph unit normal' in req['proof'])
for path,expected in [('STATEMENT.md','1bec7f4651aeba669bfb6701eb8e3545c8e63d0b9f869f8f3d2219ae3a0bdcad'),('PROOF.md','654480d8e9182e1524c69734616e6cbaf9fec8863bb9dce0f9f9e72a0d7cb623')]:
    p=bind(relay/'continuation_012/atd_2026_exact_countertest'/path)
    check('author '+path+' unchanged since pending review',sha(p)==expected)
complete=obj(bind(relay/'continuation_012/runtime/COMPLETED_NATIVE_VERIFICATIONS.json'))
check('five completed actual groups M69--M73',len(complete)==5 and {x['candidate'].split('_')[0] for x in complete}=={'M69','M70','M71','M72','M73'} and all(x['verdict']=='correct' and x['critical_errors']==0 and x['gaps']==0 for x in complete))
check('M73 completion equals standalone binding',next(x for x in complete if x['candidate'].startswith('M73_'))==b)
old=obj(out.parent/'phase2/INPUT_BINDING.json')
for row in old['inputs']:
    if row['source'].endswith('NATIVE_RUN_BINDING.json'):
        p=bind(relay/row['source']);check('earlier binding unchanged '+p.parent.name,sha(p)==row['sha256'])
phase4=obj(out/'INPUT_BINDING.json')
for row in phase4['inputs']:
    p=relay/row['source']; check('snapshot remains current '+row['source'],sha(p)==row['sha256'])
resume=[]
for i,relative in enumerate(['RESUME.md','continuation_012/RESUME.md'],1):
    p=bind(relay/relative); q=out/f'RESUME_{i}_complete_bytes.md';assert not q.exists();q.write_bytes(p.read_bytes())
    prefix='\n'.join(read(p).splitlines()[:18])+'\n';(out/f'RESUME_{i}_read_prefix.txt').write_text(prefix,encoding='utf-8')
    check('current resume prefix disambiguates old running history '+relative,'all five complete fresh checks M69–M73 have finished' in prefix and 'every handle is consumed' in prefix and 'historical snapshots' in prefix and 'FINAL_READBACK.json' in prefix)
    resume.append({'source':relative,'snapshot':q.name,'bytes':p.stat().st_size,'sha256':sha(p),'read_scope':'First 18 lines only; complete bytes preserved and hashed, historical remainder not reread'})
for relative,expected in [('PHASE1_FREEZE_MANIFEST.json','8ba9cd2164beb07d3ab49089503db0244c59bff2c270d3610e1cfe84320ef8a3'),('phase2/PHASE2_FREEZE_MANIFEST.json','da4eb030e9533108c5271ea6bea121f9d2429dfdebe9c8e8c8171d77f36f1dc6'),('phase3_m73_pending/REVIEW_FREEZE_MANIFEST.json','064e98a95ce1bd728e945d819b989d97a4d3dcbba02853457a4c7a6308e46b87')]:
    check('prior review manifest unchanged '+relative,sha(out.parent/relative)==expected)
record={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Bounded final scope/receipt check, no native or mathematical replay, no Git/CI/publication','checks':checks,'all_checks_pass':all(x['pass'] for x in checks),'native_checksum_rows':rows,'resume_inputs':resume,'bound_sources':[{'source':p,**v} for p,v in sorted(sources.items())]}
target=out/'MECHANICAL_BINDING.json';assert not target.exists();target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'checks':len(checks),'all_checks_pass':record['all_checks_pass'],'failed':[x for x in checks if not x['pass']],'binding_sha256':sha(target)},ensure_ascii=False))
assert record['all_checks_pass']
