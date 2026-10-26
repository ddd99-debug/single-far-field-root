from pathlib import Path
from datetime import datetime, timezone
import json,hashlib,shutil

A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

K=load(A/'RUN_CONTRACT.json')
P=A/'publication'
M=P/'snapshots/mathematics_001'
pub=load(M/'PUBLISHED.json');read=load(M/'REMOTE_READBACK.json')
assert read['all_new_paths_raw_equal'] and read['commit']==pub['commit']
assert all(r['raw_equal'] for r in read['files'])
assert pub['main_before']==pub['main_after'] and pub['pr91_before']==pub['pr91_after']
assert pub['local_before']==pub['local_after']
start_guard=load(A/'runtime/START_GUARD.json')
assert pub['main_after']==start_guard['main'] and pub['pr91_after']==start_guard['pr91_head']
assert not (P/'WRITER.lock').exists()
own=load(A/'runtime/OWN_PROCESS_CLOSEOUT.json')
assert own['all_registered_role_processes_absent'] and own['native_inflight']==0
goal=load(A/'runtime/PROTECTED_GOALS_READONLY.json')
for item in goal['observations'][:2]:assert item['goal_status']=='paused'
roles=[]
for name in ['author_001','author_002','review_001']:
    c=load(A/f'runtime/{name}/CLOSE.json');r=load(A/f'runtime/{name}/RETURN.json')
    assert c['native_exit']==0 and r['turn']['status']=='completed'
    roles.append({'role':name,'thread_id':c['thread_id'],'turn_id':c['turn_id'],'return_status':'completed','native_exit':0,'closed_at':c['at']})
for src,name in [(M/'PUBLISHED.json','MATHEMATICS_PUBLICATION.json'),(M/'REMOTE_READBACK.json','MATHEMATICS_REMOTE_READBACK.json'),(A/'runtime/OWN_PROCESS_CLOSEOUT.json','OWN_PROCESS_CLOSEOUT.json'),(A/'runtime/PROTECTED_GOALS_READONLY.json','PROTECTED_GOALS_CLOSEOUT.json')]:
    shutil.copyfile(src,A/'terminal'/name)
for source,name in [('UPLOAD_FAILURE_001.json','UPLOAD_FAILURE_001.json'),('TRANSPORT_EVENTS.jsonl','MATHEMATICS_TRANSPORT_EVENTS.jsonl')]:
    if (P/source).exists():shutil.copyfile(P/source,A/'terminal'/name)
end=now();t0=datetime.fromisoformat(K['T0'].replace('Z','+00:00'))
receipt={'at':end,'activation_id':K['activation_id'],'T0':K['T0'],'fixed_research_deadline':None,
    'elapsed_minutes_at_terminal_preparation':(datetime.now(timezone.utc)-t0).total_seconds()/60,
    'research_state':'CLOSED_CHECKPOINT_W3_PARTIAL','mathematical_status':'CHECKPOINT / W3_PARTIAL',
    'general_CB':'UNRESOLVED','native_registration':'BLOCKED','independent_public_review':'correct relative to frozen P1–P5 and expressly conditional diagnostics',
    'actual_half_block':False,'residual_zero_or_controlled_near_root':False,'mathematics_commit':pub['commit'],
    'mathematics_new_paths':len(read['files']),'mathematics_all_new_paths_raw_equal':True,
    'mathematics_readback_sha256':sha((M/'REMOTE_READBACK.json').read_bytes()),
    'role_states':roles,'research_roles_active':0,'native_verification_inflight':0,'process_check':own,
    'old_goals':'read-only observed paused; no mutation','new_goal_created':False,'next_stage_started':False,
    'initial_source_existence_recertified':False,'lean_formalization':False,'numerical_certificate':False,
    'preservation':{'main_unchanged':True,'PR91_unchanged':True,'local_head_branch_index_unchanged':True,'C064_not_pushed':True,'canonical_control_writes':0,'old_frozen_bytes_mutated':False,'other_project_actions':0},
    'terminal_publication_status':'This receipt precedes its own publication/readback; those results are recorded separately after actual completion.'}
save(A/'terminal/FINAL_RECEIPT.json',receipt)
prefix='research/RETHLAS_CB_W3_ENDPOINT_BLOCKS_20261024/activations/20261024T081422Z/publication/archives/mathematics_001'
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+prefix
report='''# W3 terminal receipt

本轮实际研究已结束，状态为 CHECKPOINT / W3_PARTIAL。两项作者任务及一项全新非作者审查正常返回，本轮登记的自有进程已实际查无在途；未发起 W4。旧 Goal 经支持接口只读回查仍 paused。

真正新增是同一 W2 端点上的完整残差齐次重控、带完整成本的有限窗口、一条保持合法 C∞ 极限的实际下降轨道，以及原完整源到 Y2 和当前状态价格的具体转移。对特定更小运动预算，证明全路径及极限残差至少为 3e0/4。该限制是指定调度的实际下界，不是所有控制的不可能性。

尚未证明一个有限减半块进入实际剩余几何预算。首先待付的具体证书行是 e0 P6_cert<=eta6/3 和 (M2,0/2)e0(P1_cert)^2<=1/1024；其后还须支付完整频率与路径窗口、下一块状态及累计推进。没有证明 e∞=0、受控近根、精确匹配或一般 CB 唯一性/反例。

独立公开模型审查的 correct 严格相对于所列 W1/W2 初始存在性和承重接口，限于 P1–P5 及明列条件诊断；未独立重新认证历史源见证。原生登记仍 BLOCKED，未重试已拒绝工具，没有 Lean 或数值认证。

唯一后续建议：若另获授权，只研究同一实际 D0 的有用推进能否支付真实剩余几何费用，先处理上列频率无关的价格行。不要单独继续小步轨道，不重选原 n,h，不自动换 B。本回执不启动任何新研究。

数学归档的每个新增路径已经逐原字节回读一致。此独立终场回执的上传和回读将在生成后实际执行，不在生成时伪报完成。

'''
for label,path in [('数学结论','files/coordinator/RESULT.md'),('准确冻结陈述','files/math/frozen_001/SUBMITTED_STATEMENT.md'),('完整证明一','files/math/frozen_001/author_001/PROOF.md'),('完整证明二','files/math/frozen_001/author_002/PROOF.md'),('实际审查原文','files/review/PUBLIC_FINAL_RESPONSE.txt'),('准确接受范围','files/review/ACCEPTANCE_SCOPE.json'),('全部对象索引','INDEX.md')]:
    report+='- ['+label+']('+base+'/'+path+')\n'
(A/'terminal/REPORT.md').write_text(report,encoding='utf8')
K['status']='RESEARCH_CLOSED_CHECKPOINT_MATH_READBACK_DONE_TERMINAL_PENDING'
K['own_roles_active']=0;K['native_review_inflight']=0;K['terminal_prepared_at']=end
K['mathematical_commit']=pub['commit'];save(A/'RUN_CONTRACT.json',K)
selection=load(P/'MATHEMATICAL_SELECTION_FROZEN.json')
selection['mathematical_status']='CHECKPOINT / W3_PARTIAL; research roles closed; scoped public correct; native registration BLOCKED; mathematics raw readback passed'
existing={x['logical'] for x in selection['files']}
for p in sorted((A/'terminal').rglob('*')):
    if p.is_file():
        rel=p.relative_to(A).as_posix();assert rel not in existing
        selection['files'].append({'source':rel,'logical':rel});existing.add(rel)
for rel in ['publication/prepare_terminal_receipt.py','publication/transport_safe_publication.py']:
    selection['files'].append({'source':rel,'logical':rel})
save(P/'PUBLISH_SELECTION.json',selection)
print(json.dumps({'mathematics_commit':pub['commit'],'math_readback_paths':len(read['files']),'terminal_objects':len(list((A/'terminal').glob('*'))),'status':K['status']}))
