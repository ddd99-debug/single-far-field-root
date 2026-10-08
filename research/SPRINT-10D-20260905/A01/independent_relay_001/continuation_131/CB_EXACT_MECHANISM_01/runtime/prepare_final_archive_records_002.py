"""ROOT final exact archive records, only after native completion and supported pause.
No model/Git/network/Goal/configuration operation. Native and old frozen bytes stay unchanged.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T036'
H=B/'runtime/publication'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
BASE='6d93e0f5a22051432b1ac384f28a59fb5c9376a3'
NOW=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda raw:hashlib.sha256(raw).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(p,v):
 assert not p.exists(),str(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def text(p,v):
 assert not p.exists(),str(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(v.rstrip()+'\n',encoding='utf-8',newline='\n')
def row(f,name):
 raw=f.read_bytes()
 return {'path':name,'bytes':len(raw),'sha256':sha(raw)}
sys.path.insert(0,str(H))
from cb_exact_mechanism_01_contract import privacy_guard
class Guard:
 @staticmethod
 def need(ok,msg):
  if not ok:raise AssertionError(msg)
def safe(f,raw):
 raw.decode('utf-8');assert b'\0' not in raw and len(raw)<=1000000,str(f)
 privacy_guard(Guard,f,raw)

actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==N and actual['latestTurn']['id']=='01a11b2c-b42d-7002-990d-e8f3fb00508e'
assert actual['latestTurn']['status']=='completed' and actual['latestTurn'].get('error') is None
close=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert close['Goal_status']=='paused' and close['same_goal_native']==N and close['old_Goal_unchanged_paused']
ready=load(P/'FINAL_READY.json')
assert ready['stage']=='CB-EXACT-MECHANISM-01' and ready['same_native']==N
assert ready['owned_roles_completed_then_closed']==5 and ready['owned_roles_pending']==0 and ready['safe_to_pause']
assert ready['CB']=='UNRESOLVED' and ready['SC']=='UNRESOLVED'
assert datetime.now(timezone.utc)<datetime(2026,10,8,13,55,32,tzinfo=timezone.utc)
original=B/'input/TASK.md'
assert len(original.read_bytes())==15057 and sha(original.read_bytes())=='f8e2b8e631d22d98fb56c31113f12e4a01dca12c3ea4cd9c6747c0a9f3407af6'
assert sha((B/'input/MANIFEST.json').read_bytes())=='af3e1adca67cec99e4ce3d7c0aaa915190d49d3aee125174fc175b5667dd1081'
frozen=P/'review_packet002/FROZEN_BINDING.json'
assert sha(frozen.read_bytes())=='b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4'
for rr in load(frozen)['files']:
 raw=(frozen.parent/rr['packet_path']).read_bytes()
 assert len(raw)==rr['bytes'] and sha(raw)==rr['sha256'],rr['packet_path']
reports=[]
bind1=load(P/'reviews/R1/INITIAL_REPORT_BINDING.json')
bind2=load(P/'reviews/R2/HASH_BINDING.json')
assert bind1['first_missing_mathematical_implication']=='NONE' and bind2['first_missing_implication']=='NONE'
assert bind1['no_peer_or_service_verdict_seen_before_freeze'] and not bind2['peer_or_service_verdict_exposure_before_freeze']
for lane,bind,entries in [('R1',bind1,bind1['output_files']),('R2',bind2,bind2['outputs'])]:
 for rr in entries:
  raw=(P/'reviews'/lane/rr['path']).read_bytes()
  assert len(raw)==rr['bytes'] and sha(raw)==rr['sha256'],str((lane,rr['path']))
 report=P/f'reviews/{lane}/INITIAL_REPORT.md'
 assert 'First missing' in report.read_text(encoding='utf-8') or 'First missing' in report.read_text(encoding='utf-8').replace('first missing','First missing')
 reports.append(row(report,report.relative_to(P).as_posix()))
for lane in ('A','B','C','R1','R2'):
 closed=load(P/f'runtime/{lane}_CLOSE_001.json')
 assert 'completed' in closed['return']['previous_status'],lane
previous=load(B/'runtime/PROTECTED_NATIVE_T035_001.json')
T035=Path(previous['native_original_root'])
assert {f.relative_to(T035).as_posix() for f in T035.rglob('*') if f.is_file()}=={rr['path'] for rr in previous['all_files_byte_bindings']}
for rr in previous['all_files_byte_bindings']:
 raw=(T035/rr['path']).read_bytes()
 assert len(raw)==rr['bytes'] and sha(raw)==rr['sha256'],rr['path']
save(B/'runtime/ROOT_PROTECTED_RECHECK_001.json',{'at':NOW(),'all_599_native_T035_files_unchanged':len(previous['all_files_byte_bindings'])==599,'files_checked':len(previous['all_files_byte_bindings']),'old_originals_written':False})

roles=load(P/'ROLE_REGISTRY.json')
assert roles['all_owned_closed'] and len(roles['roles'])==5
for rr in roles['roles']:
 assert rr['requested_model']=='gpt-6-astra' and rr['requested_effort']=='ultra' and rr['fork_context'] is False
 assert rr['status']=='completed_then_normally_closed'
save(B/'runtime/FINAL_ACTUAL_ROLE_BINDINGS_003.json',{'observed_utc':NOW(),'native_main':N,'current_turn':actual['latestTurn'],'roles':roles['roles'],'roles_not_backend_request_counts':True,'backend':'UNKNOWN','Fast':'UNKNOWN_NOT_CHANGED','global_queues':'UNKNOWN_UNTOUCHED','new_top_level_controllers':0})

docs={
'RESULT.md':"""# CB-EXACT-MECHANISM-01 — 准确结论与终端作用

CB、SC 本轮均未解决。没有产生新的原单位平面波同远场材料对、受控近根、保护范围或可支付的完整壁修正。

保留的准确数学结论如下。固定原 k>0、d 和单位入射 p。D 与保留该入射的刚体像 rho(D) 都是合法 CB 材料，其两套实际总场为 U0、U1。令 E 是它们公共流体的无界连通分支，K=R3\\E，包含全部隐藏公共流体。若一个合法 CB 目标 T 满足 closure(T) subset K，而且其完整响应 V：
- 在整个自身流体域满足无源弱 Helmholtz 方程；
- 在全部目标壁具有真正的零 Dirichlet 迹，原入射及出射散射部分不变；
- 在球外等于 U0；
- 在稠密的有限开胞族上，由该胞全域实际可用的 U0、U1 作常系数复组合，

则 T=D，或 D 与 rho(D) 不同且两份供体的完整复远场完全相等。全部内部接缝、隐藏流体和角模保留。完整声明与证明位于 [review_packet002](topology_T036/review_packet002/PROOF.md)。

新增限定箭头是：等体积供体的真实末次出界产生暴露壁片；目标包络约束迫使保留或切掉该片。保留调用完整旧 C033 的暴露共同壁刚性；切掉迫使单一可用真实场跨一个合法流体球相等，原 p 在无穷远把比例固定为 1。C033、局部解析性和正问题唯一性属于复用，不登记为新成果。

两份全新非作者原生冷审分别完整重建了主证明及完整 C033 前件，实际第一条未证承重箭头均为 NONE。它们只支持冻结 packet002 的准确物理 Dirichlet 作用域。它们没有审验新的匹配状态或原题完成。fresh 服务 NOT_SUBMITTED；Lean/Horizon NOT_FORMALIZED。原生冷审不是服务 verdict、canonical 晋升或形式化证明。任务请求 Astra/ultra；实际后端标识 UNKNOWN。

本结论不是“不能首次构造反例”。若独立实现非平凡 T/V，确实可以首次证明供体同数据。反向校准也成立：若两供体同远场，直接取 T=rho(D)、V=U1；需要显式外胞行时用球外 U0 与球内 U1 的两个真实重叠开胞。因此固定不同供体的上述目标存在与供体匹配是等价存在问题。该直接校准属作者范围分析，不继承 packet002 冷审，不降低已知实现门槛。

实际杯形、倾斜开口及三副本尝试保留全部场迹和法向源，受旧相切/角度工具及真实单存续场模式限制，属于 OLD_APPLICATION。源配对竞争保留同一实际密度的全部互作用，停在未支付的近场混合项；全局辐射正性不能删除它。作者后续应用、反向校准及边界正则澄清分别存档，不承接冷审标签。

仍未证的物理箭头是独立构造合法不同目标及其完整原 p 零壁/无源外部响应，或给出真正更强的源特定排除。包络外目标、多份真实存续场与变量系数不在本命题范围内；“未排除”不等于实现依据。一般 CB、SC 与非嵌套原题没有化归完成。

唯一建议：停止把包络内常系数双副本重组当作默认独立发现引擎，保留本必要桥及真实失败，安全暂停；不自动增加外形、角度、半径或启动下一批。未来研究无需先有逆或近根，但需要新的实际源相关输入。

原数学主控回合已实际 completed，五角色均在完成后正常关闭；ROOT 随后通过支持接口将同一拓扑 Goal 设为 paused 并回读，目标正文、创建时间和旧 paused Goal 不变。统一 T0=2026-10-08T10:55:32Z，HARD_END=13:55:32Z，不继承任何旧冲刺额度目标。未知全球队列/旧句柄仍 UNKNOWN_UNTOUCHED。

本记录在私有追加归档前冻结。归档以6d93e0f5a22051432b1ac384f28a59fb5c9376a3为唯一父提交；实际 commit 和远端逐字节回读另由后续回执及聊天报告。C064、作者分叉、旧证据、canonical 和 PR91 不动。上传/CI 不等于数学验收。
""",
'READ_SCOPE.md':"""# ROOT actual semantic reading scope

ROOT read the complete immutable TASK bytes and matching MANIFEST, the actual current Goal/objective binding, current statement/proof and complete C033 dependency, M001–M009 actual analysis, the explicit cup and multiple-copy/source countertests, both initial reports in full and their full read/exposure/hash bindings, actual role dispatch and completion/normal-close receipts, and final lead scope/coverage/RESULT/RESUME. ROOT read both complete C084 R3 S/P for targeted comparison. C066's statement was read; its optional full proof was not semantically read by ROOT. Neither cold reviewer read optional C066. No independent coverage of that noncarrying comparison is claimed.

R1's pre-binding inline formatting pass is separately recorded; no mathematical or packet byte changed. ROOT read its initial full semantic report, formatting log, final binding and complete current report; the bound current hash controls adoption. R2's first concurrent read-log omission was repaired by a sequential full proof reread and is disclosed. No missing transport event was fabricated.

ROOT's reverse-existence and boundary-regularity notes are author scope clarifications with explicit exposure, not cold-reviewed added theorems. The genuine complete physical Dirichlet trace scope already required by packet002 and both reports is retained. No singular almost-everywhere boundary-value version is adopted.

All selected current artifacts and exact bindings are machine-read and checked with the unchanged privacy guard; these checks are not semantic proof by themselves. Old T035's entire protected file set is checked unchanged, without rerunning its mathematics or two cold reviews. No worldwide or whole-corpus firstness is established. No private full turn stream, hidden reasoning, account/token data or configuration export is included.
""",
'TASK_TO_RESULT.md':"""# Final exact task-to-result map

| Requirement | Actual result |
|---|---|
| Fixed GitHub task bytes | input/TASK.md:15057bytes, SHA256 f8e2b8e631d22d98fb56c31113f12e4a01dca12c3ea4cd9c6747c0a9f3407af6; commit5a35cb17179e1d7ffb222dc5a29a57411de5b96f; matching manifest |
| Same Goal/main and finite window | Same N=01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, one observed main turn; T0/HARD_END in runtime/WINDOW_001 |
| Actual original-p field/transplant exploration | J036/v1 actual donor fields and true-fluid cells; exact cup/fold/multiple-survivor/source attempts, all complete wall/source failures retained |
| New scoped necessary bridge | Frozen packet002 last-exit/retention/cut proof; target original or distinct donor full-output matching |
| Independent static/topology attack | Three distinct author contexts; true availability, full source and entire connected boundary checked |
| Mature-only cold audit | Two new nonauthor contexts, entire main chain and C033 reconstructed; actual bindings/normal closures |
| Contribution qualification | No-first wording corrected separately; reverse existence calibration; no new matching state/range or lower realization threshold |
| Actual source competitor | M005/B008: near-field mixed term unpaid, not deleted or given a fabricated sign |
| Frozen failures and corrections | Original drafts, incomplete undispatched packet001, path errors, read-log/formatting errors and exact revisions preserved |
| Models | Actual role requests gpt-6-astra/ultra/forkfalse; backend UNKNOWN, no config/Fast/model test |
| Supported closure | Main completed, five roles completed-before-close, actual Goal pause/readback; old Goal unchanged |
| Terminal targets | CB/SC UNRESOLVED, fresh NOT_SUBMITTED, formalization NOT_FORMALIZED |
| Private archive | Exact single-stage additive allowlist and sibling object; original branch/index/PR91/canonical/C064 protected, immutable HTTPS readback afterward |
""",
'PAUSE_HANDOFF.md':"""# Actual pause handoff

Same topology Goal/native main01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. This was one authorized finite native turn, not Goal resume/create/rewrite. The actual turn completed at Unix1791461381; ROOT observed completion before invoking the supported pause interface. Pause/readback succeeded at2026-10-08T12:10:06.604819Z. Goal objective and createdAt were preserved; old Goal remained unchanged paused.

Carry only the exact packet002 mechanism implication with its two actual independent cold reports and complete C033 source. Preserve ordinary complete physical zero Dirichlet trace. M005/B008, cup applications, M007/M009 and ROOT notes remain author/old-application scope and do not inherit those reports.

No matching state, near-root, protected range or CB/SC resolution exists here. The first physical arrow remains independent complete lawful target realization or a stronger actual source-specific obstruction. Stop automatic two-copy/cup/source-work expansion and do not start a next batch.

All current owned roles completed and were normally closed; the main completed. Global queues and legacy34478 remain UNKNOWN_UNTOUCHED. No process was forcibly killed, no denied service retried, no Goal database edited, no service/config/account changed. ROOT alone performs this exact private additive archive and readback.
""",
'RESUME.md':"""# Saved recovery point

Finite stage: continuation_131/CB_EXACT_MECHANISM_01, native T036.
Task commit5a35cb17179e1d7ffb222dc5a29a57411de5b96f, mathematical baseline6d93e0f5a22051432b1ac384f28a59fb5c9376a3. Exact TASK/MANIFEST and source receipts are in input. Unified T0=2026-10-08T10:55:32Z, HARD_END=2026-10-08T13:55:32Z.

Strongest object: topology_T036/review_packet002 exact necessary donor-output implication, complete symbolic proof/C033 and two independently frozen nonauthor reports. It is conditional on actual lawful full target realization and restricted to two constant-copy fields inside their filled envelope. No quantitative response or stability estimate or new actual state follows.

Read RESULT, ROOT_COLD_REVIEW_SYNTHESIS, native final adjudication and exact source/coverage before later use. Preserve all earlier drafts/errors and correction records. ROOT's reverse existence and trace clarification remain labelled author notes; no inherited review beyond packet002. T035 positive certificate remains intact as calibration; no rigid-direction enumeration or re-audit scheduled.

The native main completed; actual supported same-Goal pause/readback is recorded. CB/SC UNRESOLVED; fresh NOT_SUBMITTED; formalization NOT_FORMALIZED. No automatic next task or wakeup. Original fork, C064, old status/canonical and PR91 are preserved. Post-commit remote/readback receipts are produced separately and cannot be self-contained in their own immutable commit.
""",
'ROUTE_SELF_REVIEW.md':"""# Mechanism self-review

The stage began with an actual single-plane response, not a graph spectrum or chosen complex density. Its two-copy envelope analysis reaches a precisely proved output consequence from a completely realized target. This covers a method condition without assuming matching between the donors, but the reverse calibration shows it has not made construction less demanding.

The cup's old tangent-sheet failure and the multiple-copy availability check are real source-correlated countertests. They do not prove every multi-copy or outside-envelope scheme impossible. Source-work testing retains the actual complementary wall and indispensable real-kernel mixed pairing. No useful bound on that same-response term has been obtained; an abstract bad-sign example would not pay it.

Correctness and terminal value are separate: the necessary bridge has two independent whole-chain reconstructions, while there is zero matching-state/range increment. Targeted prior difference is documented, not world/corpus novelty. No nonlinear correction cost, cumulative geometry budget or original-plane endpoint has been closed.

Unique decision: retain the bridge and stop treating the envelope-contained two-copy mechanism as the default independent discovery engine. Close this finite stage without cap/radius/group variants or automatic next batch. Any future authorized exploration may start without an inverse/near-root, but an unexcluded branch or equivalent formula is not itself realization input.
""",
'ROOT_COLD_REVIEW_SYNTHESIS.md':"""# Bound evidence and exact adoption

R1 bound INITIAL_REPORT SHA256036220d2e280febbd8b29f17afa721f1f9f66e8cad43bbb3b430bbcedeba0abc.
R2 bound INITIAL_REPORT SHA256c9a0d4aa17cdbf03b0d1cc523e4fae05477115a974bd4e477b626ab12fe82cc5.
Both identify packet002 binding SHA256b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4.

Each independently reconstructs all carrying geometry/analytic/source/physical steps and the entire supplied C033 finite-order, tangent-contact and clopen chain. Both actual first missing implications are NONE. The decisive argument is the equal-volume last-exit patch, envelope retention/cut, old exposed-boundary theorem for D0/T, and a legal single-survivor ball that propagates to E; original p fixes the proportionality. ROOT supports exactly that mathematical implication in the complete ordinary Dirichlet trace class.

This adoption is not majority voting, fresh-service acceptance, Lean proof, canonical promotion or Goal completion. Both reports exclude stronger singular-boundary interpretations and explicitly supply no target/state/range. C084 was read fully only for targeted comparison; optional C066 was not semantically read by either, and that comparison row receives no independent endorsement.

Cup/source-work downstream applications and author reverse/trace notes have no inherited report. Old no-first wording and partial packet001 are preserved and superseded by exact logical/path qualifications. No frozen proof or report was repaired. The current original-p physical realization arrow remains open.
""",
'ROOT_ERRORS_001.md':"""# Actual tool and scope errors, separated from mathematics

Initial task fetch/save and hash checks succeeded; only console printing failed under the default Windows encoding. The exact UTF-8 bytes were reread; no task body was normalized or refetched to hide the error. Incorrect guessed AGENTS/current mathematical/adapter filenames returned FileNotFound; rg located the actual paths. Initial prompt-suffix checks confused newline normalization and a real extra CRLF wrapper; the task's15057 embedded bytes and separate0d0a wrapper were then bound accurately.

Original draft001/B005 explanatory no-FIRST/pre-existing language overstated the theorem's consequence. It was preserved and corrected separately, never promoted to a construction-impossibility theorem. The unused incomplete review_packet001 resulted from a wrong source-parent index; full packet002 was independently built without overwriting the failure.

R1 records a pre-binding orchestration SyntaxError and a later formatting-only pass. R2 records concurrent read-log loss and an actual sequential full proof reread. Both disclosures and raw semantic evidence are preserved; no false event or mathematical rejection is manufactured.

The prepared current curation adapter inherited a T035 FINAL_READY key named logical_stage. Actual T036 uses stage. Before any curation execution, a separately versioned002 adapter was derived changing only that exact schema lookup;001 bytes remain. This is an administrative binding correction, not guard relaxation, proof repair, denied-operation retry or native state change.

ROOT final-record preparation001 returned an actual KeyError protected_native before its first write: the existing protected inventory names native_original_root and all_files_byte_bindings. Source001 and the real failure were preserved; separately derived002 corrects only these inventory lookups and records the administrative failure. No proof, guard, old inventory or native state was changed.

Known historical permission-denied services were not retried. No current fresh-service request or verdict exists. All mathematical failure scopes, author status and actual accepted cold scope stay separate from these tool errors.
"""
}
for name,body in docs.items():text(B/name,body)
save(B/'SESSION_BINDING.json',{'stage':'CB-EXACT-MECHANISM-01','same_topology_goal':N,'same_native_main':N,'current_turn':actual['latestTurn'],'native_final_ready':row(P/'FINAL_READY.json','topology_T036/FINAL_READY.json'),'same_goal_pause':close,'new_Goals':0,'new_main_contexts':0,'global_requests':'UNKNOWN_UNTOUCHED','automatic_next_batch':False})
save(B/'ROOT_ADJUDICATION.json',{'at':NOW(),'reviewed_by':'root_adjudicator','canonical_write':False,'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,'all_current_stage_owned_roles_closed':True,'mathematical_evidence':'TWO_INDEPENDENT_NATIVE_FULL_CHAIN_SYMBOLIC_REVIEWS','scoped_verdict':'CHECKPOINT_SCOPED_IMPLICATION_SUPPORTED','independent_review_reports':reports,'fresh':'NOT_SUBMITTED_NO_SERVICE_VERDICT','formalization':'NOT_FORMALIZED','CB':'UNRESOLVED','SC':'UNRESOLVED','new_matching_state_or_protected_range':False,'worldwide_or_whole_corpus_novelty':'UNKNOWN','native_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'raw_private_transcript_or_account_export':False})
text(B/'ROOT_TIMING_AND_CLOSURE.md',f"""# Actual timing and closure

Unified T0=2026-10-08T10:55:32Z; HARD_END=2026-10-08T13:55:32Z.
Actual same native turn completedAt={actual['latestTurn']['completedAt']}, durationMs={actual['latestTurn']['durationMs']}; the supported observation identifies the exact turn.
Supported same-Goal pause/readback={close['at']}; original objective/createdAt preserved, old Goal unchanged paused.
All five current owned child roles completed before normal close. No current owned mathematical request remains.
Records prepared at{NOW()}; publication and immutable remote readback occur afterward and are never claimed retrospectively here.
Ordinary shared weekly usage observations:85percent at initial native entry,87percent midstage,89percent after mathematics; account/private credit fields are omitted. No purchase/reset/quota-burn or speed-tier change.
Global/legacy requests UNKNOWN_UNTOUCHED. No automatic wake or next stage.
""")

selected=[];local=[];projections=[]
allowed={'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
pure_events={'authors/A/EVENTS.jsonl','authors/C/EVENTS.jsonl','reviews/R2/READ_EVENTS.jsonl'}
for f in sorted(P.rglob('*')):
 if not f.is_file():continue
 rel=f.relative_to(P).as_posix();rr=row(f,rel);raw=f.read_bytes()
 if f.suffix.lower()=='.jsonl':
  rr['reason']='Unchanged privacy/extension guard excludes raw JSONL; original retained locally and hash-bound. Explicitly reviewed pure mathematical event metadata has a labelled parsed-array projection.'
  local.append(rr)
  if rel in pure_events:
   entries=[json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
   out={'source_native_path':rel,'source_bytes':len(raw),'source_sha256':sha(raw),'projection':'PARSED_ARRAY_OF_CURRENT_MATHEMATICAL_EVENT_OR_READING_METADATA','raw_original_local_only':True,'hidden_or_full_private_transcript':False,'entries':entries}
   dest=B/'math_execution_projections'/(rel.replace('/','__')+'.json')
   save(dest,out);safe(dest,dest.read_bytes());projections.append(dest.relative_to(B).as_posix())
 elif f.suffix.lower() not in allowed or '__pycache__' in f.parts:
  rr['reason']='Runtime artifact outside unchanged text allowlist, locally retained, no carrying proof omission.'
  local.append(rr)
 else:
  safe(f,raw);selected.append(rr)
save(B/'runtime/ROOT_NATIVE_SOURCE_AUDIT_001.json',{'at':NOW(),'selected_native_files':len(selected),'local_only_native_files':local,'all_frozen_packet_and_both_report_bindings_valid':True,'all_selected_sources_checked_with_unchanged_privacy_guard':True,'source_hashes_not_semantic_mathematics':True})

text(H/'ISSUE_COMMENT_TEMPLATE.md',"""<!-- A01-CB-EXACT-MECHANISM-01 -->
CB-EXACT-MECHANISM-01 privately archived at {{HEAD}}; sole parent6d93e0f5a22051432b1ac384f28a59fb5c9376a3. Fixed task5a35cb17179e1d7ffb222dc5a29a57411de5b96f was read and byte/manifest verified. Same topology Goal and original native lead; no automatic next batch.

Scoped exact result: for two lawful CB donors related by a fixed-incident-preserving isometry, a lawful full source-free constant-cell target inside their filled envelope and with the original full exterior output is either the original material, or forces distinct donor COMPLETE farfields to agree. All walls, hidden fluid, source closure and angular modes remain. Complete C033 is carried; genuine sound-soft Dirichlet trace is retained.

Two fresh NONAUTHOR native whole-chain cold reviews independently find first missing implication NONE. They are not fresh-service acceptance, Lean proof or canonical promotion. Original wording/path/read-log failures and exact repairs remain; author downstream attempts have no inherited review. Broader novelty UNKNOWN.

No new matched pair, near-root, protected range or paid correction estimate. Reverse calibration makes this target existence equivalent to fixed donor matching, without forbidding first construction. Actual complementary near-field source pairing remains unbounded/unpaid. CB/SC UNRESOLVED. The same main actually completed, all five roles normally closed, and supported same-Goal paused readback succeeded.

Preserve C064, fork, old evidence, original author ref, canonical and PR91. Archive/CI is not mathematics acceptance.

Readable result: https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/RESULT.md
Full proof: https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/PROOF.md
""")
roots=list(docs)+['SESSION_BINDING.json','ROOT_ADJUDICATION.json','ROOT_TIMING_AND_CLOSURE.md','CURRENT_GOAL_OBJECTIVE.md']
extra=[]
for directory in ('input','prompt_lineage','math','runtime'):
 for f in sorted((B/directory).rglob('*')):
  if not f.is_file():continue
  rel=f.relative_to(B).as_posix()
  if any(part.startswith('operation_') for part in f.relative_to(B).parts):continue
  if f.name in {'SNAPSHOT.json','LOCAL_STATUS.z'}:continue
  if rel.startswith('runtime/publication/') and f.name not in {'cb_exact_mechanism_01_contract.py','curate_private_stage_001.py','curate_private_stage_002.py','publish_private_ref.py','review_exact_whitespace.py','read_snapshot.py','SNAPSHOT_RECEIPT.json'}:continue
  safe(f,f.read_bytes());extra.append(rel)
extra+=projections
problem=R/'continuation_097/native/generation/data/c018_topology/T036.md'
rr=row(problem,'input_binding/NATIVE_PROBLEM.md')
copy={'source':str(problem),'archive':rr['path'],'bytes':rr['bytes'],'sha256':rr['sha256']}
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':BASE,'stage':'continuation_131/CB_EXACT_MECHANISM_01','native_results':str(P),'native_id':N,'native_final_stage':'CB-EXACT-MECHANISM-01','final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'selected_native_files':selected,'local_only_native_files':local,'extra_exact_copies':[copy],'root_documents':roots,'extra_stage_files':sorted(set(extra))})
print(json.dumps({'status':'ROOT_FINAL_RECORDS_READY','native_selected':len(selected),'native_local_only':len(local),'extra_stage_files':len(set(extra)),'actual_goal_paused_at':close['at'],'CB':'UNRESOLVED','SC':'UNRESOLVED'}))

