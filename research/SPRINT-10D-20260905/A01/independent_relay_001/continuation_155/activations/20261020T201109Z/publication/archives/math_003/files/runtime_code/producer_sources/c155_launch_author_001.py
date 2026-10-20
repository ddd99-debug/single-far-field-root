from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,sys,time,os,hashlib
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
R=A/'runtime';K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
assert not (R/'OWNED_CONTROLS_LAUNCH.json').exists()
sys.path.insert(0,str(R))
from hard_stop_watchdog import process_time
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
prompt=r'''Execute actual new C155 mathematical research in this native Rethlas generation workspace.
problem_id=c155; problem_file=data/c155.md; reference_dir=data/c155.refs.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Read completely all fixed_input/TASK.md, ASSESSMENT_AND_DECISION.md,
MATHEMATICAL_PROGRAM.md, HOSTILE_REVIEW.md, EXECUTION_CONTRACT.md, READ_SCOPE.md,
SOURCES.md. Fixed input commit 945a205ec4ab64550aad039c73606ec3c5b47e93.
Read complete c154_proof.md, statement, dependencies, acceptance and actual native
return, and ALL THREE AUTHOR_RESEARCH notes c154_multipole.md,
c154_post_contact.md, c154_diagnostics.md. FIXED_SOURCE_MAP.json binds original
commits/paths, raw bytes, SHA-256 and git blobs. Read any carrying source in full;
do not infer proof from a correct tag or restore hash. C153 need not carry if unused.
Respect retained_agents.md and retained_charter.md, subject to this current task.

Initialize memory/c155 using native memory_init before mathematical work; verify
returned path is THIS workspace. The installed MCP bytes are unchanged, routed by
supported invocation-local configuration. Work only inside this workspace.
Do not modify shared code/config, old Goal, branches, canonical/control, PR91,
other projects or any old frozen source. Do not restore previous clocks.

You are the sole research author alongside the coordinator, requested
gpt-6-astra/ultra/priority. Device B has no currently callable endpoint; this is
the authorized existing local Device A native entry. The independent verifier
will use a distinct fresh context/workspace, only AFTER your author turn ends.
Do not spawn agents, start any other model CLI/API, invoke verify_proof_service,
Horizon, or model-containing helpers. Both multi_agent features and agents.enabled
are disabled by effective invocation configuration. No recursive dispatch.
Use ordinary local mathematical tools and necessary primary-source searches only.
Do not install, upgrade, change permissions/account, purchase, reset or bypass a
genuine refusal. No new floating-point scattering, parameter scans or optimization.

Unique T0=2026-10-20T20:11:09.066850+00:00.
Absolute hard end=2026-10-21T06:11:09.066850+00:00.
All preparation, waiting, repair and publication count. Stop on coordinator/resource
boundary. At 90 minutes freeze full actual identities/physical bridge and identify
strict rho<1 input; by 3h concrete dual coefficients/operator and testable full-order
estimate; by 6h decide actual new exclusion vs accurate obstruction; prioritize
freezing by 8h and closeout by 9.5h. Do not mechanically fill time. A first local
failure/standard identity does not conclude research; attempt a materially different
attack with actual new input before a checkpoint.

Main object is the SAME actual density gamma on Gamma=boundary(rho K),
K={sum_j(x_j^4+x_j^2)<1}, original k>0,d, coefficient-one p=exp(ik d.x).
Collision implies S_Gamma gamma=p inside D AND on the entire outer Sigma.
All frequencies, true low block, all multiplicities and both angular phases remain.
W and DC are UNPROVED. Obtain a genuine same-density correlated all-order estimate
or a rigorously certified dual representation with complete infinite tail giving
effective radius r0<sqrt(2)c_*. Then pay continuation, full two-term Green sphere
representation and same-branch quartic zero propagation to actual plane-wave
contradiction. A conditional bridge alone is not a new physical exclusion.
Preserve curved remaining parameter region R, not a larger rectangular search set.

Try the actual quartic finite-band (q,l,m) recurrence, correlated two-phase generating
functions or a legitimate full dual shell problem. Both plus/minus phases and all
Gaunt couplings must remain. 1/A is not finite-band. The inner Hankel equations
alone do not estimate positive moments; outer zero trace must create the new link.
You may exploit cancellation between the two known contributions in A_l, not require
them separately small. A weaker independently derived actual-gamma pairing bound
is allowed. Keep low resonant modes exactly; no moving-spectrum inverse trick.

Hostile calibrations: rho=1 is a true diagonal collision, so identify the precise
strict-contraction input; ordinary L2 moment functional has radius rho Rmax and
does NOT pay W. The generic atomic-incidence countermodel in the old diagnostics
must not be silently excluded. Do not infer weighted estimates from bounded inverse,
finite dimensional kernel, finite fit, standard Schur formula, or local analyticity.
If one route returns only the same signed residual, change the actual mathematical
input rather than rename it. Do not construct a free density or auxiliary incidence.

Persist actual readings, derivations, failed formulas and corrections through native
memory plus results/c155/. Main coordinator performs independent synthesis in
parallel. At a mature candidate create a numbered immutable packet with STATEMENT,
complete PROOF, full DEPENDENCIES, exact SCOPE and FIRST_UNPROVED. Include all carrying
body references and concrete estimates, distinguishing old reuse, new author proof,
conditional methods, new physical exclusion. Never assert correct or formal Lean.
If main goal remains unproved, retain CHECKPOINT, actual new information and one
precise unsupported inequality plus a mathematically grounded alternative assessment.
Start actual derivation now; do not finish at input reading or task rephrasing.
'''
(A/'ACTUAL_MAIN_PROMPT.txt').write_text(prompt,encoding='utf8')
authorization='''继续执行 C155。

仓库：ddd99-debug/single-far-field-root
正文固定提交：
945a205ec4ab64550aad039c73606ec3c5b47e93

主入口：
prompts/RETHLAS_C155_CORRELATED_MOMENTS_20261021/TASK.md

按固定提交核对 CHECKSUMS.sha256，完整读取同目录
MATHEMATICAL_PROGRAM.md、HOSTILE_REVIEW.md、
EXECUTION_CONTRACT.md、READ_SCOPE.md，以及 SOURCES.md 指定原件。

唯一主攻：
联合同一个实际密度的内壁 Hankel 权矩与外壁零迹，
构造带严格无穷尾界的双壁对偶转移证书，
或证明同一实际响应的足够弱相关配对界，
达到 r0 < sqrt(2) c_*，并完整闭合原物理非碰撞后果。

W/DC 都是未证目标；形式身份、有限阶拟合、
普通 L² 逆或条件性继续桥不算新增物理排除。
保留全部角模、两相、真实低块、无穷尾及完整 Green 两项。

只建立新的 continuation_155 activation。
RH_MODE=RETHLAS_ONLY，V2_FULL_HISTORY；
Device B 作者优先，Device A 保留固定稿非作者核验。
从本地首次实际消费记录唯一 T0，十小时硬停止；
全部模型角色含递归后代同时最多三，native 核验在途最多一。

旧 Goal 只读，不恢复；保护对象和其他项目不改。
按合同完成私有增量上传、两阶段原字节回读与本轮拥有进程收束。
不自动启动 C156。
'''
(A/'START_AUTHORIZATION.md').write_text(authorization,encoding='utf8')
save(R/'PROMPT_BINDING.json',{'at':datetime.now(timezone.utc).isoformat(),'files':[{'path':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in (A/'ACTUAL_MAIN_PROMPT.txt',A/'START_AUTHORIZATION.md')],'actual_dispatch':False})
ps='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe'
query="Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|codex' -and $_.CommandLine -match 'continuation_155|C155_20261020T201109Z' } | Select-Object ProcessId,ParentProcessId,CreationDate,Name | ConvertTo-Json -Depth 3"
check=subprocess.run([ps,'-NoProfile','-Command',query],capture_output=True,text=True,encoding='utf8');assert check.returncode==0
rows=json.loads(check.stdout) if check.stdout.strip() else []
if isinstance(rows,dict):rows=[rows]
save(R/'C155_LOCAL_PROCESS_CHECK.json',{'at':datetime.now(timezone.utc).isoformat(),'matches':rows})
assert all(x['ProcessId']==os.getpid() for x in rows),'Existing C155 activity needs reconciliation'
source=R/'native_controller_001.py';s=source.read_text(encoding='utf8')
s=s.replace("K.update(status='ACTIVE',no_model_dispatched=False,author_thread=tid,actual_author_dispatched=True)","K.update(status='NATIVE_THREAD_CREATED',no_model_dispatched=True,author_thread=tid,actual_author_dispatched=False)")
s=s.replace("start('ACTUAL_MAIN_PROMPT.txt');print", "start('ACTUAL_MAIN_PROMPT.txt');K.update(status='ACTIVE',no_model_dispatched=False,actual_author_dispatched=True);atomic(R/'RUN_CONTRACT.json',K);print")
compile(s,str(source),'exec');source.write_text(s,encoding='utf8')
launched=[]
for name,kind in (('hard_stop_watchdog.py','watchdog'),('deadline_archive_001.py','deadline_archive')):
 argv=[py,'-X','utf8','-B',str(R/name)]
 with (R/(kind+'_stdout.txt')).open('wb') as out,(R/(kind+'_stderr.txt')).open('wb') as err:
  p=subprocess.Popen(argv,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 launched.append({'kind':kind,'pid':p.pid,'creation_time_100ns':process_time(p.pid),'argv':argv})
 for _ in range(50):
  if (R/kind/'READY.json').exists():break
  assert p.poll() is None,kind+' failed before READY';time.sleep(.1)
 assert (R/kind/'READY.json').exists()
save(R/'OWNED_CONTROLS_LAUNCH.json',{'at':datetime.now(timezone.utc).isoformat(),'processes':launched,'no_scheduled_tasks':True})
argv=[py,'-X','utf8','-B',str(source)]
with (R/'controller_stdout.txt').open('wb') as out,(R/'controller_stderr.txt').open('wb') as err:
 p=subprocess.Popen(argv,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save(R/'AUTHOR_CONTROLLER_LAUNCH.json',{'at':datetime.now(timezone.utc).isoformat(),'pid':p.pid,'creation_time_100ns':process_time(p.pid),'argv':argv,'status':'WAITING_NATIVE_GATE_AND_START'})
print(json.dumps({'controls':launched,'author_controller':p.pid,'state':'WAITING_NATIVE_GATE_AND_START'}))
