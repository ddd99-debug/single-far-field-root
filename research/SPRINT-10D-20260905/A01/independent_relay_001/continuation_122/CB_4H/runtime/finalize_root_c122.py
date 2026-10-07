"""Package the stopped C122 author checkpoint using real completed lifecycle receipts.
No model, Goal, account, Git or remote mutation is performed by this script.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

A=Path(__file__).resolve().parents[1];R=A.parents[1]
G=R/'continuation_097/native/generation';P=G/'results/c018_topology/T027'
H=A/'runtime/publication';E=A/'runtime/native_execution_001'
BASE='6fb3c50b15db17f0e252ed65f77445ef2d1565a9'
now=datetime.now(timezone.utc).isoformat()
load=lambda f:json.loads(f.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
def write(name,value):
 f=A/name;assert not f.exists(),str(f);f.parent.mkdir(parents=True,exist_ok=True)
 s=json.dumps(value,ensure_ascii=False,indent=2) if not isinstance(value,str) else value
 f.write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
done=load(A/'ROOT_NATIVE_STAGE_COMPLETION.json')
assert done['actual_goal_status']=='paused' and done['old_goal_unchanged_paused']
assert done['latest_mathematical_turn_status']=='completed' and done['actual_owner_process_exit_code']==0
assert done['all_C122_owned_roles_closed'] and done['owned_reviewers']==0
assert (A/'PROMPT_LINEAGE/USER_STOP_001.md').is_file()
assert load(A/'runtime/PRESERVATION_FINAL002.json')['old_sources_changed'] is False
freeze=load(P/'frozen_user_stop001/SOURCE_BINDING.json')
assert freeze['evidence']=='AUTHOR_RESEARCH' and freeze['independent_review']=='INDEPENDENT_REVIEW_NOT_RUN_USER_STOP'
for row in freeze['current_candidate_copies']:
 b=(P/row['destination']).read_bytes()
 assert len(b)==row['bytes'] and sha(b)==row['sha256']
proof='topology_T027/frozen_user_stop001/'
pause_at=done['actual_last_goal_observation_utc']
write('RESULT.md',f"""# C122 用户请求暂停后的私有检查点

CB、SC 均为 **UNRESOLVED**。本轮没有得到原单位平面波下的精确同数据反例、全 CB 唯一性证明、受控近根或新增可达匹配状态。用户于2026-10-07T03:36:44Z要求停止研究、收尾和上传；本轮依此提前收尾，没有恢复四小时剩余研究，也没有启动 C123。

主要保存了一份完整的**作者级暴露弧排除候选**：在指定的反演抛物面两半壁及其真实公共无界流体通道上，保留全部切向导数的有限阶相容计算迫使每一可能首项消失，再与原场的有限边界消失阶矛盾。实际帽形材料的整体材料、整个边界和各自外域均连通；隐藏流体未被删除或强行识别。结论还仅限于保留该真实可达弧的有限实形变，不能推广为整个 CB/SC 的结论。

- [准确声明 T1–T3]({proof}STATEMENT.md)
- [完整主证明]({proof}PROOF.md)、[实际完整几何]({proof}GEOMETRY.md)
- [全部承重依赖及作用域]({proof}DEPENDENCIES.md)、[携带的完整 C033 原件]({proof}C033_COMPLETE.md)
- [最近前件对照]({proof}PRIOR_SCOPE.md)、[逐字节冻结绑定]({proof}SOURCE_BINDING.json)
- [实际路线尝试、失败与修复](topology_T027/ATTEMPTS_AND_FAILURES.md)

证据等级为 **AUTHOR_RESEARCH**。三份原计划冷审尚未派发，准确状态是 **INDEPENDENT_REVIEW_NOT_RUN_USER_STOP**；fresh 为 **NOT_SUBMITTED**，形式化为 **NOT_FORMALIZED**。归档、SHA 回读和 CI 不提供数学接受。

新旧贡献分开：一般法向 Taylor 递推及边界有限阶工具来自旧成果。本轮的候选增量是这项具体高阶相容计算、暴露开弧的完整三维处理及有限真实壁面应用。仅针对已实际读取的前件比较；全库和世界首次性均未确立。

构造侧保留同一带纹理实体环面的有限半径/剪切响应及全尾反检验。精确载波抵消仍留下真实加权壁面和辐射配对；没有获得有用的完整残差收缩、非线性代价或合法端点。先前选定的薄比较域装置和后续可向无穷远延续的零曲线装置分别被已有机制排除，未将这些特殊失败升级为一般唯一性。

第一条仍未证的构造箭头：在一个实际可用的参数区域，同时控制当前原平面波的完整有限残差配对、半径/剪切耦合、真实外域逆、全部角模和强几何余量。当前没有这样的估计；未知不等于不可能。

**唯一当前决定：保持暂停，保存并私有归档这份未独立审查的检查点。** 若以后另行授权恢复，应先决定是否对冻结的 T1–T3 进行非作者审查；本轮不自动执行。

同一拓扑 Goal 已由支持接口在 {pause_at} 置为并回读 paused；原 Goal 对象不变且保持 paused。原生主控本轮 completed，执行客户端 exit0。六个作者上下文均已关闭，其中 B1 的真实限定是 close 前为 running、后续 owned wait 为 not_found，最后一次重激活活动不声称完成；其余五个在观测到 completed 后关闭。不可见后端请求、全局队列及历史句柄34478为 UNKNOWN，未被探测或改动。

所有实际数学派发请求为 gpt-6-astra/max；这不是服务端最终模型身份证明。原有速度层未被更改。官方额度重置由用户确认，ROOT 未操作重置或购买；T0和历史计数未清零。跨窗口精确消耗 UNKNOWN。

本页写于私有发布前；实际提交与远端逐字节回读另由后续真实凭证给出，不能从本页推断已上传。固定父提交 {BASE}；仅追加 continuation_122/CB_4H。C064、本地分叉、原 HEAD/index、旧证据、canonical 和 PR91 不合并的边界均保留。
""")
write('ACCEPTANCE_AND_SCOPE.md',"""# Evidence, contribution and terminal status
Mathematical correctness: AUTHOR_RESEARCH only. ROOT's packaging/scope checks are not independent mathematical review. No cold reviewer was dispatched before the explicit user stop. No fresh call or Lean compilation occurred.

Nearest-prior contribution: old C033 finite boundary order and C074/C075 recurrence are reused; the exact exposed-arc application is an author-level computed increment relative to the specifically compared statements. Complete-corpus/world novelty is UNKNOWN.

Actual state increment: no original-p same-data state, controlled near-root, protected matching interval or complete real-shape inverse. The finite cap pair is an actual admissible test geometry with an unreviewed inequality-of-far-fields claim, not a counterexample.

Terminal contribution: limited geometric exclusion candidate and explicit failed source-correlation estimates. Whole CB and SC remain UNRESOLVED. All proof assumptions, actual hidden domains and full tails are retained in the frozen object. No archive, model setting, hash or CI outcome promotes these labels.
""")
write('FINAL_VERDICT.md',"""# User-stop checkpoint
CB=UNRESOLVED; SC=UNRESOLVED.
Current mathematical evidence=AUTHOR_RESEARCH.
Independent review=INDEPENDENT_REVIEW_NOT_RUN_USER_STOP (0 dispatched).
Fresh=NOT_SUBMITTED. Formalization=NOT_FORMALIZED.
Stop reason=USER_STOP_SAFE_CLOSEOUT, not mathematical exhaustion or a completed original Goal.
No automatic C123; no new work allowance from the official quota reset.
""")
initial=A/'RESUME.md'
assert initial.exists() and not (A/'RESUME_INITIAL_BOOTSTRAP.md').exists()
(A/'RESUME_INITIAL_BOOTSTRAP.md').write_bytes(initial.read_bytes())
initial.write_text(f"""# Current C122 pause/resume point
This current record supersedes the preserved RESUME_INITIAL_BOOTSTRAP.md and RESUME_001_ACTIVE_WINDOW.md chronology.

Read RESULT.md, ACCEPTANCE_AND_SCOPE.md and topology_T027/frozen_user_stop001 first. Exact current proof is T1–T3, AUTHOR_RESEARCH, no independent review, no fresh, no formalization; CB/SC UNRESOLVED. No next batch or automatic continuation.

User stop observed2026-10-07T03:36:44Z. Supported SAME topology Goal pause/readback {pause_at}; old Goal unchanged paused. Same native main completed/owner exit0. Six author contexts closed, with the B1 running-to-not_found qualification; no reviewers started. Hidden backend/global queues/legacy34478 UNKNOWN.

Original T0=2026-10-07T02:29:34Z and original hard end06:29:34Z remain historical boundaries; no reset. User confirmed OFFICIAL RESET of account quota, not an agent action or a new budget. Exact cross-window use UNKNOWN.

Private archive is being prepared under continuation_122/CB_4H from {BASE}; actual remote commit/readback is recorded later in local RESUME_POST_ARCHIVE.md and ARCHIVE_REMOTE_READBACK.json. Do not infer upload from this prepublication file. No model request or work is authorized merely by reading this record.
""",encoding='utf-8',newline='\n')
write('PAUSE_HANDOFF.md',f"""# Actual safe handoff
Stop instruction and delivery: PROMPT_LINEAGE/USER_STOP_001.md and ROOT_UPDATE_008_USER_STOP.md; actual owner RPC bindings retained.
Supported Goal pause/readback: {pause_at}. Same native main completed; owner exit0. See ROOT_NATIVE_STAGE_COMPLETION.json for exact role receipts, including B1.
All mathematics is stopped. No cold review was dispatched and no next batch is authorized.
Current proof and source boundaries: RESULT.md; topology_T027/frozen_user_stop001/.
Private archive/readback is the only remaining authorized action from this point. It is not mathematical acceptance.
""")
write('ROUTE_SELF_REVIEW.md',"""# Scope at pause
The actual six-author competition and convergence are preserved in topology_T027/records and ROUTE_SELF_REVIEW.md. The stopped stage did not exhaust all research possibilities and did not solve CB/SC.

A/B: genuine same-source finite transport was derived, but no useful full residual gain or legal endpoint estimate followed. B1's initial pocket and A2's first finite endpoint are old thin-domain applications. B2's reprofile was rejected by an actual unbounded own-fluid zero curve. Their failures are scoped, not general impossibility.

C: the exposed-arc candidate has a complete authored statement, finite-jet proof, material construction, complete C033 dependency and targeted predecessor comparison. Independent correctness and broader novelty were not established before the user stop.

Only current decision: preserve the exact checkpoint and remain paused after the requested private archive. Future nonauthor review or discovery requires a new user instruction.
""")
write('ROOT_READ_SCOPE.md',"""# ROOT packaging and scope review (not an independent mathematical verdict)
FULL current object read: candidate001 STATEMENT, PROOF, GEOMETRY, DEPENDENCIES, FORWARD_SETUP, PRIOR_SCOPE; byte-identical frozen_user_stop001 copies checked by source binding. C033 source read in the complete actually used block, lines1–108 (regularity/Rellich/jet extension and the entire finite-order lemma), not a new recertification of every later C033 claim.

FULL scoped author/current records read include C2/004,010,012,018–020; lead004–006; A2/012,013 and017; B2/007,014–015; current RESULT, ATTEMPTS_AND_FAILURES, ROUTE_SELF_REVIEW, COMPUTATION_ACCOUNT and PACKAGING_STATUS. Other author files are covered only at the actual excerpts/metadata or author-reported scope, not silently counted as FULL root reading. Earlier observations/read scope remain in EXECUTION_OBSERVATIONS and the actual author source records. Listing, hash or copying is not semantic reading.

Closest-prior comparison was read as the current explicit comparison and selected source scopes, not a new full-corpus novelty audit. Necessary historical source copies for failed/competing routes are included with author-read versus root-packaging distinctions.

ROOT checked actual visible dispatch/lifecycle receipts, user stop, frozen-copy bytes, the archive selection and privacy boundaries. Raw public retrieved excerpts stay LOCAL_ONLY; captured queries/URLs/hashes are preserved. Hidden reasoning, private transcripts, credentials, live memory and configuration contents are not exported.

This is an archive/scope adjudication under the user stop, not one of the three planned nonauthor cold reviews. No correctness label is promoted.
""")
binding=load(A/'GOAL_BINDING.json')
settings=binding.get('resume_return_settings',{})
write('LIVE_READBACK.json',{'schema':'c122-final-supported-state-v1','at':pause_at,
 'topology_goal':done['native_thread_id'],'topology_goal_status':'paused',
 'old_goal_unchanged_paused':True,'native_turn':done['latest_mathematical_turn_id'],
 'native_turn_status':'completed','owner_exit_code':0,'authors_closed':6,
 'reviewers_dispatched':0,'B1_qualification':done['B1_close_qualification'],
 'backend_requests_and_legacy34478':'UNKNOWN','requested_main_model':'gpt-6-astra',
 'requested_main_effort':'max','requested_author_model':'gpt-6-astra','requested_author_effort':'max',
 'role_parameter_source':'Actual spawn requests and actual owner turn/start; not inferred from outer UI',
 'existing_speed_layer':settings.get('serviceTier','UNKNOWN'),
 'speed_layer_changed':False,'backend_serving_identity':'UNKNOWN',
 'new_goal_or_lead':False,'automatic_C123':False})
ledger=A/'USAGE_LEDGER.jsonl'
raw=ledger.read_bytes()
(A/'USAGE_LEDGER.jsonl.txt').write_bytes(raw)
for line in raw.decode('utf-8-sig').splitlines():json.loads(line)
write('USAGE_SUMMARY.json',{'T0':'2026-10-07T02:29:34Z','baseline_used_percent':36,
 'old_window_last_observed_percent':51,'old_window_observed_increase_pp':15,
 'official_reset_user_confirmed':True,'agent_reset_or_purchase':False,
 'new_window_first_observed_percent':1,'new_window_latest_observed_percent':4,
 'latest_sample_utc':'2026-10-07T03:48:21Z','cumulative_observed_lower_bound_pp':19,
 'exact_cross_window_consumption':'UNKNOWN; unobserved interval and delayed shared-account attribution',
 'T0_or_budget_reset':False,'stop_reason':'USER_STOP_SAFE_CLOSEOUT',
 'actual_samples':'USAGE_LEDGER.jsonl.txt','normalModelSlug_and_exact_metering':'UNKNOWN'})
write('TASK_TO_RESULT.md',"""# Actual task-to-result mapping
Original exact attachment: USER_TASK.md; actual visible authorization: USER_AUTHORIZATION.md.
Same-native visible dispatch: NATIVE_STAGE_PROMPT.md and PROMPT_LINEAGE/actual_owner_rpc.
Six actual author requests/returns/steers: topology_T027/prompt_lineage; per-role outputs under topology_T027/authors.
Evidence-driven convergence: topology_T027/records/010_FIRST_CONVERGENCE_DECISION.md.
Exact user stop and delivery: PROMPT_LINEAGE/USER_STOP_001.md and ROOT_UPDATE_008_USER_STOP.md.
Current strongest authored result: topology_T027/frozen_user_stop001, bound by SOURCE_BINDING.json.
Failures and source-correlation boundary: topology_T027/ATTEMPTS_AND_FAILURES.md.
Planned cold reviewers: NOT DISPATCHED due user stop; no fake prompts or verdicts are reconstructed.
Actual Goal/process closeout: ROOT_NATIVE_STAGE_COMPLETION.json and execution_evidence.
Private publication/readback: existing publication entry; actual postpublication receipts are written after the commit, not falsely claimed inside it.
""")

deps=[]
def dep(src,name,purpose,scope):
 b=src.read_bytes()
 deps.append({'source':str(src),'archive':'dependencies/'+name,'bytes':len(b),'sha256':sha(b),
              'purpose':purpose,'semantic_read_scope':scope})
for name,oid in (
 ('G001_statement','7a4388fc431abe3df6d6e4f86c3e41b879507b29'),
 ('G001_UCP','0abab33c92ee650c948c06ac5d3257399a8c4f4b'),
 ('G001_Rellich_corrected','68dee11d5d6496bbcab54edf779cab3457ae2882'),
 ('G002_physical_pocket','119e8db77a33b36e2a0c502eb77cd9e3459f26a7'),
 ('G002_H01','3fc92a4c3f8f0ed010bcca3024c1cee7239a5927'),
 ('G003_G004','7fa06dddd51048b7a3bfd49cc5256e8dca3f260f'),
 ('C084_Module0a','f9479b20a724d4152e07fd193f09eb26478cd8f8')):
 dep(G/'inputs/c107/corpus_text'/(oid+'.txt'),'old_comparison/'+name+'.md',
     'Exact dependency used by author routes/failed tests; no verdict promotion',
     'AUTHOR_FULL per C1 exact source exposure; ROOT packaging selection, not fresh proof audit')
for name in ('MASTER_DERIVATION.md','CONSTRUCTION_OR_COUNTERMODEL.md'):
 dep(G/'inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT'/name,'MATH004/'+name,
     'Exact hidden/mixed-Cauchy source-provenance limitation used by C1',
     'AUTHOR_FULL per source exposure; root reads current scope, not imported ROUND027')
for name in ('ACTUAL_GEOMETRY_AND_SOURCE.md','FULL_RESPONSE_AND_REACHABILITY.md'):
 dep(G/'inputs/c122/INCREMENT001/C107'/name,'C107/'+name,
     'Targeted old connected-device implementation predecessor provided in actual increment001',
     'AUTHOR_FULL targeted source read per actual route records; ROOT metadata/selection review, not recertified')
write('runtime/publication/DEPENDENCY_COPY_PLAN.json',{'schema':'c122-minimal-dependency-plan-v1',
 'baseline':BASE,'files':deps,'main_dependency_in_packet':'Complete C033 and selected prior texts are already in frozen_user_stop001',
 'no_whole_corpus_reaudit':True})
write('ROOT_ADJUDICATION.json',{'schema':'c122-root-adjudication-v1','reviewed_by':'root_adjudicator',
 'observed_utc':now,'baseline':BASE,'source_privacy_reviewed':True,
 'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,
 'scope_and_prior_contribution_corrections_read':True,
 'review_scope':'Archive selection, exact current statement/proof scope, actual lifecycle and failures; ROOT_READ_SCOPE defines limits',
 'mathematical_acceptance':'NONE','current_candidate_grade':'AUTHOR_RESEARCH',
 'canonical_write':False,'archive_authorized':'Current user request to stop/close/upload plus original private additive authorization',
 'independent_review':'NOT_RUN_USER_STOP','no_auto_C123':True})
write('runtime/publication/PR_ADDITION_TEMPLATE.md','<!-- A01-C122-T -->\nC122: #89; CB/SC UNRESOLVED.')
write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md',f"""<!-- A01-C122-T -->
C122-CB-4H private author checkpoint, stopped at the user's explicit request before independent review. CB and SC remain UNRESOLVED. No exact original-plane matched pair, controlled near-root, protected matching increment or whole-CB uniqueness was obtained.

The frozen T1–T3 author candidate excludes a specified accessible inverse-parabolic open arc, an explicit finite whole-material CB/SC cap realization, and finite real corrections preserving one such accessible arc. It retains the complete 3D tangential operator, actual own walls/exteriors and hidden-fluid boundaries. This is a limited geometric exclusion candidate, not general uniqueness. C033's finite boundary order and C075's all-resonance recurrence are prior tools; the scoped computed application is compared only with the explicitly read predecessors. Broader novelty is UNKNOWN.

The same corrugated-torus construction competitor retained finite real radius/shear transport, whole metric/mass/phase/cutoff terms and actual radiation forms. Apparent carrier/skew cancellations leave weighted actual wall/radiation moments with no useful finite matching estimate. Old thin-domain and actual unbounded-zero-curve exclusions remove the tested devices, not the whole family or CB. All failures, amendments and complete author derivations are preserved.

Evidence is AUTHOR_RESEARCH; independent review INDEPENDENT_REVIEW_NOT_RUN_USER_STOP (0 reviewers dispatched), fresh NOT_SUBMITTED, NOT_FORMALIZED. Publication/CI is not mathematical acceptance. All six author contexts were requested gpt-6-astra/max. Five closed after completed; B1 closed from running after a queued steer and later returned not_found. Its unknown last reactivation activity is preserved, not rewritten as completed.

The same topology Goal was actually set/read back paused at {pause_at}; old Goal object unchanged paused. Same native main completed and owner exit0. Hidden backend/queues/legacy34478 UNKNOWN. The user confirmed an official quota reset; ROOT did not perform it, and T0/counters were not reset. No automatic C123. The sole present decision is to preserve the paused checkpoint; future cold review or research needs a new user instruction.

Commit {{{{HEAD}}}}, sole parent {BASE}. [Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/RESULT.md), [full exact proof packet](https://github.com/ddd99-debug/single-far-field-root/tree/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/frozen_user_stop001), [actual failure history](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_122/CB_4H/topology_T027/ATTEMPTS_AND_FAILURES.md).
Only additive C122 bytes; C064 absent, original local HEAD/index/fork preserved, old evidence/canonical untouched, repository private and PR91 unmerged. Actual immutable remote byte readback is recorded after upload and is not preclaimed here.
""")
exclude={'GOAL_BINDING.json','USAGE_LEDGER.jsonl'}
roots=sorted(f.name for f in A.iterdir() if f.is_file() and f.name not in exclude)
receipts=['T0_INPUT_RECEIPT.json','ENTRY_ADAPTATION.json','INPUT_SETUP_RECEIPT.json',
 'PRESERVATION_INTERIM001.json','PRESERVATION_FINAL002.json','CURATION_FIELD_ERROR_001.md',
 'native_execution_001/SUPPORTED_LIFECYCLE_BINDING.json']
sources=['runtime/finalize_root_c122.py','runtime/capture_completed_native_receipts.py',
 'runtime/check_preservation.py','runtime/launch_native.py','runtime/extract_public_query_receipts.py',
 'runtime/extract_additional_public_receipts.py','runtime/publication/publish_stage.py',
 'runtime/publication/c122_contract.py','runtime/publication/curate_stage.py',
 'runtime/publication/review_exact_whitespace.py','runtime/publication/PUBLICATION_ADAPTATION.json',
 'legacy/C122_ORIGINAL_STATUS.md']
write('runtime/publication/ROOT_FINAL_MANIFEST.json',{'schema':'c122-root-source-manifest-v1','baseline':BASE,
 'root_documents':roots,'runtime_receipts':receipts,'publication_sources':sources,
 'created_utc':now,'raw_goal_resume_history':'LOCAL_ONLY; only actual scoped state and request metadata exported',
 'raw_usage_ledger':'Byte-identical UTF-8 .txt alias exported; original retained',
 'all_new_sources_under':'continuation_122/CB_4H/'})
print(json.dumps({'root_closeout':'saved','goal':'actually paused','native':'completed/exit0',
 'authors_closed':6,'reviewers':0,'mathematical_grade':'AUTHOR_RESEARCH',
 'old_dependencies':len(deps),'private_archive_published':False}))
