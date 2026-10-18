"""Archive existing R006 artifacts after timeout; performs no mathematical research."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
G = R/'native/generation'
P = G/'results/cb2d/CB2D-R001-20261016'
PREFIX = 'research/CB2D_UNIQUENESS/rounds/R006/'
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def js(path): return json.loads(path.read_text(encoding='utf-8-sig'))
def write(path, text):
    assert path.resolve().is_relative_to(ROUND.resolve())
    assert not path.exists(), 'Preserve an existing archive: '+str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')
def writej(path, obj): write(path, json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

pause = js(R/'GOAL_AFTER_PAUSE.json')['goal']
assert pause['threadId'] == '01a142a2-c65a-7932-8fcb-cc05c5f7674b' and pause['status'] == 'paused'
assert js(R/'STOP_EVIDENCE.json')['owned_local_stop_checks_pass']
assert js(R/'ISOLATION_AUDIT.json')['old_rounds_all_unchanged']
assert js(R/'NATIVE_PROCESS_STOP.json')['hard_timeout']
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO).decode().strip() == 'c1a8552dfc72addae57bdc91335dfcf1fbbaa20c'

proofs = sorted(p for p in P.rglob('*.md'))
assert len(proofs) == 7, [str(p) for p in proofs]
proof_rows = [{'native_path':p.relative_to(G).as_posix(), 'publication_path':'results/'+p.relative_to(P).as_posix(),
               'bytes':p.stat().st_size, 'sha256':sha(p.read_bytes()),
               'status':'REUSE_COMPOSITION' if p.name.startswith('M_SAME') else 'AUTHOR_RESEARCH_NOT_INDEPENDENTLY_ACCEPTED'} for p in proofs]
copies = []
allowed = {'.md','.json','.jsonl','.txt','.sha256','.mmd','.py','.ps1'}
def public_own(path, rel):
    n=path.name.lower()
    if path.suffix.lower() not in allowed or any(x in {'downloads','papers','sources','logs','raw','__pycache__'} for x in rel.parts): return False
    if 'input' in rel.parts: return True
    if any(t in n for t in ('memory_query_', 'memory_search_', 'full_read_return', 'initial_read_', 'c_proof_full_read')): return False
    if n.startswith(('search_', 'web_', 'read_')) and 'ledger' not in n: return False
    return True
def copy(source, dest):
    assert source.resolve().is_relative_to(ROUND.resolve())
    assert dest.resolve().is_relative_to(ROUND.resolve())
    data=source.read_bytes()
    assert not dest.exists(), 'Archive exists: '+str(dest)
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(data)
    copies.append({'source':source.relative_to(ROUND).as_posix(), 'destination':dest.relative_to(ROUND).as_posix(), 'bytes':len(data),'sha256':sha(data)})

for source in sorted(P.rglob('*')):
    if source.is_file() and public_own(source, source.relative_to(P)):
        copy(source, ROUND/'results'/source.relative_to(P))
for source in sorted((G/'input').rglob('*')):
    if source.is_file() and 'sources' not in source.relative_to(G/'input').parts:
        copy(source, ROUND/'input/native'/source.relative_to(G/'input'))
for source in sorted((G/'runtime').rglob('*')):
    if source.is_file() and public_own(source,source.relative_to(G/'runtime')):
        copy(source, R/'evidence/native_runtime'/source.relative_to(G/'runtime'))

continuity=js(R/'MEMORY_CONTINUITY.json')
deltas=[]
for item in continuity['files']:
    source=G/'memory/cb2d/CB2D-R001-20261016'/item['file']
    data=source.read_bytes()
    if source.suffix=='.jsonl':
        assert sha(data[:item['bytes']])==item['sha256'], item['file']
        tail=data[item['bytes']:]
        dest=R/'evidence/native_memory_delta'/source.name
        dest.parent.mkdir(parents=True,exist_ok=True)
        assert not dest.exists()
        dest.write_bytes(tail)
        deltas.append({'file':source.name,'baseline_bytes':item['bytes'],'baseline_sha256':item['sha256'],'appended_bytes':len(tail),'appended_sha256':sha(tail)})
    else:
        copy(source,R/'evidence/native_memory_delta'/source.name)
writej(R/'evidence/native_memory_delta/INDEX.json',{'problem_id':continuity['same_native_problem_id'],'baseline':'Exact R005 snapshot; only R006 append-only tails published','channels':deltas})
for role in ['generation','verification']:
    copy(R/'native'/role/'AGENTS.md',R/'evidence/contracts'/(role+'_AGENTS.md'))
refs=G/'data/cb2d/CB2D-R001-20261016.refs'
for name in ['BASELINE_INDEX.json','BASELINE_PATH_INDEX.txt','R005/C_FROZEN_19_RESTORATION.json']:
    copy(refs/name,R/'evidence/source_indexes'/name)

writej(ROUND/'results/PROOF_INVENTORY.json',{'recorded_at_utc':now(),'source':'Existing native files only; no post-deadline proof added','proofs':proof_rows})
write(ROUND/'results/RESULT.md',r'''# CB2D-R006 — 截止中断的研究封存

本文件为截止后对既有文件的编辑性记录，不是主控完成的数学合流，不新增证明。

R005 的 C 保持原准确范围与 AUDIT_FINDING_ONLY 审查等级：假设原严格嵌套同数据对，对同一实际源、同一指定 S 和原角向 mu 有 mu(Mixed)>0。它不表示 mu(Corner)=0。R006 未证明 M、一般 N2、一般 X2 或完整 CB2D。

本轮留下七篇完整正文：M001 为旧入口的同对象组合；A001/A002、B001/B002、C001/C002 为作者级计算或方法边界，没有独立审查晋升。所有原始稿保持原字节，PROOF_INVENTORY.json 给出身份。

最强可报告关系来自现存作者稿：A001 在同一混合图上保留 V_h=U#-hU 的强迫 (partial_z partial_w+k^2/4)V_h=-h'U_w，并给出 (V_h)_ww=h'U_w/phi'；物理 Delta=0 点的二阶法向导数为 -2h'nu q。它说明齐次边界唯一性不能直接使用，不排除该到达。C001 给出完整辐射矩阵 B=(k^2/(8pi)) integral (theta-d) tensor (theta-d)|F|^2，物理矩阵正定；同一 S 上的混合 current 没有相应符号。C002 给出严格正相位能量及保留全部零集边界项的 Stokes 恒等式。这些均未获得新的非作者验收。

A002 的不同 Green 攻击保留原源的正光学量，同时留下 h' 体项、源弧外失配和截断出口项；在更强的条件性全环域相位匹配下，两壁的相同前向光学量恰好抵消，剩余复体积分没有符号。B002 的连续原函数只支付条件性边界路径的 conormal period；不证明这种全局路径存在，也不消除角点/无穷端。外层已指出旧 A004 的点态双源积分不使用根标签导数，不能把该旧稿不必要的 C1 假设作为新的 M 排除成果；该提醒未完成作者修订。

第一未证步骤仍是：完整原固定源排除同一 S、同一原 mu 上 C 强制的正质量混合见证。不存在可合成的 M+C 闭合。角点 C 的旧结论不变；混合端 M 未证；一般 N2 未证；X2 未证且本轮没有新的完整 X2 稿；原题未证。

截止已触发。本机 native main/验证服务于 2026-10-17T10:07:39.552060Z 被本轮监控停止。原 Goal 实际暂停时间为 2026-10-18T10:21:18Z，较约定截止晚 24 小时 13 分 39 秒；不能声称按时暂停。主控最终实质合流、非主导去留挑战、成熟分支两份独立重建及 native 最终交付均没有完成的证据。A、C 的各自第二次实质计算确已保存，但不替代这些缺项。没有整题 Rethlas/Lean 验证。

下一决定：维持同一 Goal paused，封存已有记录，不启动任何研究、作者或 R007；未完成事项只留作断点，不授权自动续跑。
''')
write(ROUND/'results/DEPENDENCIES.md',r'''# R006 frozen dependency scope

Task commit: c1a8552dfc72addae57bdc91335dfcf1fbbaa20c. Sealed baseline: 54f7103bc5fbc3c21ac86265a8fd97f708f2b705. Mathematical body baseline: f5b186aa48bf1b36d50439b5116a1755068e265f.

The old C proof remains SHA256 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb, with the old exact frozen manifest, two FIRST_REPORTs and ROOT_ADJUDICATION. Its 19 frozen inputs were restored by exact-byte mapping; acquisition/hash equality is not a new full proof review. The mapping and selected baseline index are in runtime/evidence/source_indexes. Full old source bodies remain in their original commits and the local immutable R006 refs.

M001 depends on that exact C, R003 M_MIXED_COLLAR_004, R004 LOCALIZED_ANGULAR_ACTION_003 and complete R002 N2b jumps. It is reuse composition.

A001/A002 depend on the full original source formulas, R005 A002's projective-phase and normal-ratio results and R001 fixed-phase boundary order. The source correction H#, the nonzero h' forcing, physical/off-physical branch distinction, and all cutoff terms are retained. A002's optical scalar is old; its proposed coupling remains unsigned.

B001 reconstructs R005 A003/B006 finite mixed charts with local sheet control; it does not infer global properness or finite degree. B002 reuses the entire-test source period and adds a conditional continuous primitive trace. Its claimed increment must be read with supervisor_notice_002: this is not a new global source exclusion or a proof of all old source-pairing regularity debt.

C001 uses the original outgoing normalization, actual differentiated field, full wall jets and F nonzero. C002 uses the same physical annulus and its original field; the conditional zero-free/circulation subcase is not a new assumption in N2. No external retrieval was adopted as a new theorem in these drafts.

Author read ledgers and native memory append returns are preserved with the drafts. No new independent reviewer read, new ROOT_ADJUDICATION, whole-target certificate, or missing early R001 plaintext is fabricated. This dependency file is editorial provenance, not a proof validation.
''')
write(ROUND/'results/RESUME.md',r'''# R006 accurate stop point — no automatic continuation

Same native main: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. Same problem: cb2d/CB2D-R001-20261016. Same Goal/chat: 01a142a2-c65a-7932-8fcb-cc05c5f7674b. R006 activation: 01a14812-09e6-7781-a090-62cc80ddbdd6.

R006 T0 was 2026-10-17T04:07:39Z; HARD_END was 2026-10-17T10:07:39Z. This window is over and must not be reset. The actual Goal is paused. No alternative main, Goal, problem, or R007 is created or authorized by this file.

Existing mathematical material is the seven exact native drafts listed in PROOF_INVENTORY.json. C is inherited only in its audited exact scope; M/N2/X2/original CB2D remain open. Main's live STATUS.json still says FIRST_DERIVATION_CYCLE and is a historical snapshot, not current process liveness. Native final packets, main's second synthesis and independent go/no-go challenge are missing. They are not reconstructed afterward.

The next unproved mathematical obligation remains actual-source exclusion of the original positive-mass mixed witness. The already attempted homogeneous Cauchy shortcut, localized optical Green pairing, compact-cycle topology and unqualified phase-energy positivity do not discharge it. Do not restart these calculations merely by renaming them.

The local owned process tree and port 8193 are stopped; provider cancellation lacks an independent receipt and is reported UNKNOWN. Goal pause was late and recorded separately. Only archival commit/readback follows the deadline; no post-deadline research or author dispatch is authorized.
''')
writej(ROUND/'results/STATE_DELTA.json',{'recorded_at_utc':now(),'evidence_level':'EDITORIAL_ARCHIVE_OF_EXISTING_AUTHOR_DRAFTS','C':'R005_AUDIT_FINDING_ONLY_RETAINED','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','original_CB2D':'UNPROVED','new_independent_acceptances':[],'whole_problem_verification':False,'mathematical_drafts':7,'main_second_synthesis':'MISSING','nonleading_go_no_go':'MISSING','stop_reason':'HARD_DEADLINE','Goal':'paused','Goal_paused_on_time':False,'pause_lateness_seconds':pause['updatedAt']-1792231659,'automatic_next_round':False})
write(ROUND/'results/TASK_COVERAGE.md',r'''# R006 task-to-evidence audit

| Obligation | Actual evidence/status |
|---|---|
| Exact fixed task bytes and baselines | FIXED_INPUT_BYTES, INPUT_BINDING, fixed input copies, byte comparison to c1a8552 |
| Same main/problem/Goal, one new activation and clock | ACTIVATION_BINDING, native resume return, MEMORY_CONTINUITY, RUN_CLOCK |
| main plus three actual authors/models | CHILD_MODEL_RECEIPTS and native interface returns: gpt-6-astra/ultra; backend weights not attested |
| Preserve precise C scope | M001 and exact frozen C restoration; no corner-zero-mass claim |
| Actual mathematical work | Seven complete drafts, actual native memory append returns and read ledgers |
| Different second attack after failure | A001 to A002 and C001 to C002 are saved; this does not prove completed main synthesis |
| Main personally synthesizes a new M mechanism | Main M001 is entrance composition; final substantive synthesis MISSING |
| Nonleading go/no-go challenge | MISSING; supervisor scope notices are not substituted for it |
| Complete M or general N2 | NOT ACHIEVED |
| X2 and original target | NOT ACHIEVED; no whole-original blueprint |
| Fresh nonauthor reviews of mature full branch | No mature branch candidate; no new independent reviews conducted |
| Whole-original verifier/Horizon/Lean | Not conducted; scoped Horizon doctor returned policy refusal, preserved without bypass |
| Presave visible dispatches and retain differences | DISPATCH_AUDIT; B simplified/traditional correction, C unsent newline preparation retained; protected transport not byte-attested |
| Old R001-R005 bytes and scope | 5709 files and complete pathset unchanged in ISOLATION_AUDIT; other-project actions none in stop receipts |
| Stop own local run at deadline | NATIVE_PROCESS_STOP at HARD_END+0.552s; STOP_EVIDENCE confirms no bound process or port 8193 |
| Pause original Goal at deadline | FAILED TIMING: actual pause 2026-10-18T10:21:18Z, 87219s late |
| Fixed independent commit and remote readback | Separate publication/readback receipts generated after this editorial snapshot; no claim before their success |
| No automatic R007 | Goal paused; no further research dispatch |

Assembly checks cover archive consistency only. They do not turn the unachieved research obligations into completed work.
''')
write(ROUND/'delivery/REPORT.md',r'''# CB2D-R006 封存报告

本轮未完成 M，一般 N2、X2 与完整 CB2D 均未证明。R005 的 C 仅按原准确审查范围保留：同一假设严格嵌套对、同一实际源/S/原 mu 必有正混合质量；不表示角点质量为零。

现有七篇数学正文及真实派发、源读取和 native memory 返回已逐字保存。A 的受迫二阶关系、完整 Green 相关，B 的有限混合继续及有校正项的周期原函数，C 的完整辐射矩阵与保留全部零集贡献的相位能量，均为作者级计算。没有新的独立验收。第一未证步骤仍为完整原源与正质量混合见证不相容；新增关系没有闭合该步骤。

主控最终实质合流、非主导去留挑战、native 最终交付未完成。不得把 A/C 的第二次计算或外层范围提醒补作这些缺项。没有成熟 M/N2 候选，也未进行整题验证或 Lean 验证。

R006 唯一时窗：北京时间 2026-10-17 12:07:39—18:07:39。截止监控实际于 18:07:39.552 停止本轮本机 main 和验证服务。恢复检查发现 Goal 仍 active，随后在北京时间 2026-10-18 18:21:18 才真实暂停同一 Goal：晚 24 小时 13 分 39 秒。这是不满足按时暂停要求的执行缺口，不能把进程停止写成 Goal 已按时暂停。服务端取消没有独立凭据，状态为 UNKNOWN。

停止后仅封存既有材料、固定提交与回读，不进行新推导，不补造缺失提示或报告，不启动 R007。独立分支为 root/cb2d-r006-20261017；固定任务、封存基线和数学基线分别为 c1a8552dfc72addae57bdc91335dfcf1fbbaa20c、54f7103bc5fbc3c21ac86265a8fd97f708f2b705、f5b186aa48bf1b36d50439b5116a1755068e265f。

R001—R005 的 5709 个既有文件和路径集核验未变，固定三输入原字节未变。本轮停止操作只针对登记的本轮进程树。真实身份、暂停、进程、派发和隔离检查见 runtime；提交与远端逐字回读见单独 publication/readback 凭据。
''')
writej(ROUND/'delivery/ARTIFACT_MAP.json',{'archived_at_utc':now(),'scope':'Only existing R006 deltas; no rewritten native proof or retrospective native final packet','copies':copies})
writej(R/'ARCHIVAL_SCOPE.json',{'started_at_utc':now(),'goal_status':'paused','research_authorized':False,'allowed_actions':'Freeze existing artifacts, audit byte identities, publish one independent R006 branch and read it back','new_mathematical_derivations':False,'new_author_or_reviewer_dispatches':False,'uncompleted_research_obligations':['M','N2','X2','original CB2D','main final substantive synthesis','nonleading go/no-go challenge','native final packets'],'Goal_pause_lateness_seconds':pause['updatedAt']-1792231659})
print(json.dumps({'math_drafts':len(proofs),'exact_copies':len(copies),'goal_status':pause['status'],'pause_lateness_seconds':pause['updatedAt']-1792231659}))
