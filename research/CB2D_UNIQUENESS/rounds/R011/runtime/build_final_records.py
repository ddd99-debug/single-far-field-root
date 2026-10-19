"""Build additive R011 delivery indexes from completed, actual receipts."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'runtime'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,o):
 with Path(p).open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def info(p):
 p=Path(p);b=p.read_bytes();return {'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

read_specs=[
 ('PERSONAL_CONFLUENCE_003.md','5ed259fbdab286e8696d1f31d80f65e4ae59207c24073d68b2a029e90097dff5','Full frozen text, complementary lines 1-240 and 241-339 after freeze; earlier discarded/truncated output is not counted'),
 ('ROOT_ADJUDICATION_003.md','6de002b41d2bf12ac0069e4ff13de8af76ec2b1616910b32061449ebfaff1bef','Full frozen root adjudication'),
 ('ROUND_DECISION_003.md','4c07752a9004f87aed49107fd78a496bdebaa3266e893fb900706ff1b55d1bf5','Full frozen mathematical decision'),
 ('CASE_COVERAGE_003.md','3d7deda2e5a14bbf743a787193d8f6c1e499be0b3b134bb50691598699f46a8e','Full frozen coverage table'),
 ('STATE_DELTA_003.json',None,'Full frozen state; its +08:00 timestamp values denote the same fixed UTC instants despite _utc field names')
]
read_rows=[]
for name,sha,scope in read_specs:
 row=info(ROOT/'results/frozen/MAIN_003'/name)
 if sha:assert row['sha256']==sha,name
 row.update(reading_scope=scope,reading_itself_is_independent_acceptance=False);read_rows.append(row)
put(ROOT/'results/COORDINATOR_READ_LEDGER_004.json',{'recorded_at_utc':now(),'role':'outer coordinator; original native main has its separate actual full confluence','files':read_rows,'R1_scope_not_expanded':True,'decision':'Adopt bounded CHECKPOINT after executed distinct attacks; not theorem completion'})

proof_specs=[
 ('A_001','PERSONAL_DERIVATION_001.md','完整零图/相位与计数、谱、面积；仅原 §§5–7 经新 R1 限定重建后接纳；其余作者级'),
 ('B_001','PERSONAL_DERIVATION_001.md','单实相非延拓诊断、实际两相商及相位平均；AUTHOR_RESEARCH / D；非物理反例'),
 ('C_001','PERSONAL_DERIVATION_001.md','实际 N2 容量、相对相位、旋度和完整出射约束；AUTHOR_RESEARCH / D'),
 ('MAIN_001','PERSONAL_DERIVATION_001.md','亲算完整相位 cut action、非全纯 Hopf 图；AUTHOR_RESEARCH / D'),
 ('MAIN_002','PERSONAL_DERIVATION_002.md','实际互补壁流和负交叉项、全部外圆 Cauchy 零响应、全弧匹配缺口；AUTHOR_RESEARCH / D'),
 ('C_002','PERSONAL_DERIVATION_002.md','独立作者反攻击、商极点、联合分母曲率、具体夹持体源；AUTHOR_RESEARCH / D，不是新非作者审查'),
 ('MAIN_003','PERSONAL_CONFLUENCE_003.md','主控全文合流与亲算交叉源配对/全核正交；新计算作者级，限定 S 的裁决另列')
]
proofs=[]
for stage,name,scope in proof_specs:
 row=info(ROOT/'results/frozen'/stage/name);row.update(stage=stage,scope=scope);proofs.append(row)
reviews=[info(ROOT/'results/frozen/R1_002'/name) for name in ['FIRST_REPORT_002.md','RECONSTRUCTION_002.md','REVIEW_SCOPE_002.json']]
put(ROOT/'PROOF_INVENTORY.json',{'recorded_at_utc':now(),'author_proofs':proofs,'fresh_scoped_review':reviews,'complete_branch_candidate':False,'complete_original_blueprint':False})
lines=['# R011 证明和审查清单','', '七份作者证明均为实际完成并冻结的版本。旧阶段原件保留；后续复制的同名旧稿字节不变，不算新增证明。源与派发索引各自独立。','', '| 阶段/正文 | 字节 | SHA256 | 准确范围 |','|---|---:|---|---|']
for row in proofs:lines.append(f"| [{row['stage']}]({row['path']}) | {row['bytes']} | `{row['sha256']}` | {row['scope']} |")
lines+=['','## 唯一新非作者限定检查','']
for row in reviews:lines.append(f"- [{Path(row['path']).name}]({row['path']})：{row['bytes']} 字节；SHA256 `{row['sha256']}`。")
lines+=['','被审对象是 A001 原 §§5–7 的完整限定链及实际前件。主控裁决见 [ROOT_ADJUDICATION_003](results/frozen/MAIN_003/ROOT_ADJUDICATION_003.md)，接受等级 AUDIT_FINDING_ONLY，不是完整 X0 或原题验收。其他作者稿、C 的挑战、审查者新增展开不继承接纳。','', '## 失败、修正与复现证据','', '- MAIN001/002/003 和 C002 保留失败的完整公式；不以文档数量表示进展。','- `results/COORDINATOR_COMPLEMENTARY_BALANCE_002.md` 原错误行保留；`results/COORDINATOR_COMPLEMENTARY_BALANCE_002_ERRATUM_001.md` 单列修正平面法向项符号。最终采用 js·n=-∂nb+k d·n。该修正不是独立验收。','- B 的七项 BigInt 多项式恒等检查有真实公开工具输出，见 `runtime/dispatches/B_001/PUBLIC_TOOL_CALLS_AUDIT.json`；此前 Python 9009 失败仍在。代数检查不等于 PDE 或完整分支验证。','- 八次派发的准确原文、实际可见传输、请求模型及真实 turn context 见 `DISPATCH_LEDGER.json`；原 main 身份未替换。','- `delivery/MATH_FINAL_004_FROZEN_AND_PROMPT_AUDIT.json` 检查 8 个冻结阶段和 8 条提示；`MATH_FINAL_004_EARLIER_STAGE_PRESERVATION.json` 检查 MAIN001→002→003、C001→002 的原件保存。','- 读取范围见协调者 002/003/004 账本和每位角色自己的 READ_LEDGER。读取、hash 和模型一致都不等于独立数学接受。','', '完整 X0/X2/N2/M/原题均 UNPROVED。无完整候选，未触发两份新非作者全分支重建；无完整原题 blueprint，未调用整题验证。','']
(ROOT/'PROOF_INVENTORY.md').write_text('\n'.join(lines),encoding='utf-8')

rows=[];events=[]
for p in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 stage=p.parent.name;d=load(p);c=load(p.parent/'COMPLETION.json');obs=load(p.parent/'PUBLIC_OBSERVATION.json');audit=load(p.parent/'VISIBLE_DISPATCH_AUDIT.json')
 assert c['exit_code']==0 and c['final_exists'] and audit['exact_bytes_equal']
 public=load(p.parent/'PUBLIC_TOOL_CALLS_AUDIT.json')
 assert any(x.get('type')=='turn.completed' for x in obs['lifecycle'])
 row={'stage':stage,'role':d['role'],'dispatch_at_utc':d['at_utc'],'completed_at_utc':c['at_utc'],'prepared_prompt':info(ROOT/'input/prompts'/f'{stage}.md'),'actual_visible_prompt':info(p.parent/'ACTUAL_VISIBLE_PROMPT.md'),'actual_prompt_equal':True,'thread_ids':obs['thread_ids'],'actual_contexts':obs['actual_model_contexts'],'requested_model':d['model'],'requested_effort':d['effort'],'backend_weights':'UNKNOWN','exit_code':c['exit_code'],'turn_completed_observed':True,'public_calls':len(public['calls']),'receipts_directory':p.parent.relative_to(ROOT).as_posix()}
 rows.append(row);events.extend([(datetime.datetime.fromisoformat(d['at_utc']),1),(datetime.datetime.fromisoformat(c['at_utc']),-1)])
count=peak=0
for t,delta in sorted(events):count+=delta;peak=max(peak,count)
assert len(rows)==8 and peak<=4 and count==0
put(ROOT/'DISPATCH_LEDGER.json',{'recorded_at_utc':now(),'stages':rows,'measured_max_overlapping_dispatch_intervals':peak,'capacity_including_main':4,'original_main_preserved':True,'no_new_model_dispatch_after_final_confluence':True,'hidden_reasoning_exported':False,'all_completed':True})

bindings=load(R/'INPUT_VERIFICATION.json')
put(ROOT/'SOURCE_MAP.json',{'recorded_at_utc':now(),'verification_receipt':'runtime/INPUT_VERIFICATION.json','verification_at_utc':bindings['at_utc'],'fixed_sources':bindings['fixed_sources'],'reading_scope':'See coordinator entry/read ledgers and each native role ledger. Binding hashes is not acceptance.','prior_results_not_newly_reaudited':['R005 C original same-source/S/mu scope','R007/R008 original scopes'],'frozen_route':'R009 reflection correction','original_problem_sha256':load(R/'ACTIVATION_BINDING.json')['problem_sha256']})
binding=load(R/'ACTIVATION_BINDING.json')
put(ROOT/'STATE_DELTA.json',{'recorded_at_utc':now(),'binding':binding,'mathematical_status':'CHECKPOINT','targets':{'X0':'UNPROVED','general_X2':'UNPROVED','N2':'UNPROVED','M':'UNPROVED','original_CB2D':'UNPROVED'},'scoped_accepted_family':{'proof':proofs[0],'grade':'AUDIT_FINDING_ONLY','range':'A001 original §§5–7 only','relation':'|X|=2m; N_<(Dj;k²)>=3m and N_<(Omega;k²)>=6m; strict area bounds 6pi m and 12pi m','scope':'Only violating configurations excluded; no claimed general branch or literature novelty'},'author_diagnostics_independently_accepted':False,'new_source_exclusion_estimate':False,'first_unproved_step':'Exclusion of simultaneous full pointwise conormal matching on all actual cells of both colors to the original unit-plane envelope Cauchy data and the two original qj.','decision':'Freeze bounded round; no R012','whole_verifier_submitted':False,'RETHLAS_VERIFIED':False,'HORIZON_LEAN_VERIFIED':False,'memory_api_success_claimed':False,'actual_control_state':'Not claimed by this pre-closure mathematical record; see final CONTROL_STATE.json and raw receipts'})
print(json.dumps({'author_proofs':len(proofs),'dispatches':len(rows),'max_overlap':peak,'sources':len(bindings['fixed_sources']),'read_final_files':len(read_rows),'control_pause_not_yet_claimed':True}))
