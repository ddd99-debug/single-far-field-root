from pathlib import Path
from datetime import datetime, timezone
import json, subprocess, sys, time, os
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
R=A/"runtime"; K=json.loads((A/"RUN_CONTRACT.json").read_bytes())
def save(p,v):
    tmp=p.with_suffix(p.suffix+".tmp")
    tmp.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8");os.replace(tmp,p)
assert not (R/"OWNED_CONTROLS_LAUNCH.json").exists()
sys.path.insert(0,str(R))
from hard_stop_watchdog import process_time
py="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
prompt="""Execute the new C154 mathematical research in this isolated native Rethlas workspace.
problem_id=c154; problem_file=data/c154.md; reference_dir=data/c154.refs.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

This is actual authorized research, not preparation. Read all fixed_input/TASK.md,
ASSESSMENT_AND_DECISION.md, MATHEMATICAL_PROGRAM.md, HOSTILE_REVIEW.md,
EXECUTION_CONTRACT.md, SOURCES.md, READ_SCOPE.md completely. Their exact bytes and
source map are provided. Read complete bodies of any carrying old result used;
do not re-audit or reprove all history. Inputs are fixed commit
06af0dcbfe05d9e0a6b48e58abb71d6720087401. Full original source artifacts were
restored by SHA-256 and git blob identity; old correct is not a proof premise.

Initialize memory/c154 using the native memory_init tool before reasoning.
Verify the returned directory belongs to this workspace. The byte-identical
installed MCP server is routed here by supported per-invocation configuration.
All files you use or produce must remain inside this workspace. No shared
configuration, old Goal, other projects, branch, main, canonical/control or PR91 edits.

You are the sole author alongside the coordinator, requested gpt-6-astra/ultra.
Both native multi-agent features are disabled and agents.enabled=false is checked.
Do not spawn/followup any model role, invoke a verifier, Horizon, alternate CLI/API,
or use a model-containing helper. Independent verification is coordinator-owned
after your turn ends. Built-in web and ordinary mathematical/source tools are
allowed. If a genuine permission refusal occurs, preserve it and stop that action.
No environment install/upgrade or account/permission changes.

Unique T0=2026-10-20T18:00:02.152639Z.
Hard end=2026-10-21T04:00:02.152639Z. Stop at any coordinator stop/resource boundary.
90min object/hostile checkpoint; 3h geometry-specific estimate or exact obstruction;
6h actual physical consequence checkpoint; freeze by 8h; closeout by 9.5h.
Do not consume time mechanically, but a standard identity or first local failure
is not completion. Continue materially different attacks inside this task.

Main mathematical obligation: fixed original k>0,d, quartic
K={sum(x_j^4+x_j^2)<1}, D=rho K, coefficient-one p=e^(ik d.x).
Pay a new actual source estimate excluding the direction atom delta_d from the
true two-wall collision kernel, including complete response and all eigenspace
multiplicities. A154 is UNPROVED; the weaker delta_d-specific exit is allowed.
Do not assume unknown collision points are enumerated. No high-k phase rerun.
No scalar trace inversion, finite-dimensional-kernel=>smoothness shortcut, no
uncontrolled inverse Herglotz map, no free density, no finite-mode replacement.
The genuine Cauchy extraction has fixed-k large-order Hankel factorial growth.
Show exactly where homothety or quartic structure pays that loss, or establish a
different noncircular source obstruction for this same physical object.

Do the two mandatory hostile tests before trusting any generic smoothing argument.
They are diagnostics, not this round's main output. Consider the literal
homothetic return operator, joint high/low coupling and analytic boundary algebra;
do not force one route. If the atom-free measure conjecture is too strong, move
to the original single plane wave. Identify a concrete first unsupported estimate,
then attempt at least one genuinely different repair/attack using new physical input.

Persist actual derivations, exact failures, source readings and corrections to
native memory and results/c154/. At a mature checkpoint freeze a complete
STATEMENT.md, PROOF.md, DEPENDENCIES.md, SCOPE.md, and explicit UNPROVED.md when
appropriate under candidate_001/ (or a new numbered folder for revision).
Distinguish preparation, AUTHOR_RESEARCH, physical exclusion and conditional claims.
Do not write blueprint_verified.md or correct without actual independent return.
Send concise updates naming concrete estimates. End your turn only after a mature
research checkpoint or real blocker, not after merely reading the task.
"""
(A/"ACTUAL_MAIN_PROMPT.txt").write_text(prompt,encoding="utf8")
authorization="""接续 C153，执行 C154。

仓库：
ddd99-debug/single-far-field-root

必须消费的固定正文提交：
06af0dcbfe05d9e0a6b48e58abb71d6720087401

入口：
prompts/RETHLAS_C154_MIDDLE_FREQUENCY_SOURCE_20261021/TASK.md

先完整读取该目录中的 TASK、ASSESSMENT_AND_DECISION、
MATHEMATICAL_PROGRAM、HOSTILE_REVIEW、EXECUTION_CONTRACT、
SOURCES 与 READ_SCOPE，并核对 CHECKSUMS。

建立全新的 continuation_154 activation。
RH_MODE=RETHLAS_ONLY，HISTORY_VISIBILITY=V2_FULL_HISTORY。

唯一主攻：
固定原物理频率 k，利用原四次 K 与 rho K 的完整实际双壁源，
证明能排除原单位平面波 delta_d 的大角阶增长估计。
A154 尚未证明；允许只针对原 delta_d 的较弱有效版本，
或其他真正支付实际源非零性的等价方法。

保留原 k、原 d、系数一平面波、完整复远场、完整共振空间及全部重数。
核有限维、Wronskian、球模型、条件正规化和有限截断不算主目标完成。
不重复 C153 高频相位机制，不假定未知有限碰撞集已经可枚举。

严格执行十小时唯一时钟、全部模型角色含递归后代最多三、
native 核验在途最多一；派发前核最终 native 命令的有效能力。
旧 Goal 只读，保护对象与其他项目不改。

按实际成果冻结完整证明并进行非作者独立核验；
原错误和拒绝记录保留，后续作者诊断不继承接受。
私有增量上传，全部新增路径原字节回读，
后继独立终场回执再次回读。

结束后报告唯一首个未证箭头。
不自动启动 C155。
"""
(A/"START_AUTHORIZATION.md").write_text(authorization,encoding="utf8")
source=R/"native_controller_001.py"
s=source.read_text(encoding="utf8").replace("'memory_search','memory_context')","'memory_search','memory_context','branch_update','search_arxiv_theorems')")
source.write_text(s,encoding="utf8")
compile(s,str(source),"exec")
# Query only the current activation token; unrelated process identities are not retained.
ps="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe"
query="Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|codex' -and $_.CommandLine -match 'continuation_154|C154_20261020T180002Z' } | Select-Object ProcessId,ParentProcessId,CreationDate,Name | ConvertTo-Json -Depth 3"
check=subprocess.run([ps,"-NoProfile","-Command",query],capture_output=True,text=True,encoding="utf8")
assert check.returncode==0
rows=json.loads(check.stdout) if check.stdout.strip() else []
if isinstance(rows,dict):rows=[rows]
save(R/"C154_LOCAL_PROCESS_CHECK.json",{"at":datetime.now(timezone.utc).isoformat(),"matches":rows})
assert all(x["ProcessId"]==os.getpid() for x in rows),"Existing C154 activity needs reconciliation"
launched=[]
for name,kind in (("hard_stop_watchdog.py","watchdog"),("deadline_archive_001.py","deadline_archive")):
    argv=[py,"-X","utf8","-B",str(R/name)]
    with (R/(kind+"_stdout.txt")).open("wb") as out,(R/(kind+"_stderr.txt")).open("wb") as err:
        p=subprocess.Popen(argv,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    launched.append({"kind":kind,"pid":p.pid,"creation_time_100ns":process_time(p.pid),"argv":argv})
    for _ in range(50):
        if (R/kind/"READY.json").exists():break
        assert p.poll() is None,kind+" failed before READY"
        time.sleep(.1)
    assert (R/kind/"READY.json").exists()
save(R/"OWNED_CONTROLS_LAUNCH.json",{"at":datetime.now(timezone.utc).isoformat(),"processes":launched,"no_scheduled_tasks":True})
argv=[py,"-X","utf8","-B",str(source)]
with (R/"controller_stdout.txt").open("wb") as out,(R/"controller_stderr.txt").open("wb") as err:
    p=subprocess.Popen(argv,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save(R/"AUTHOR_CONTROLLER_LAUNCH.json",{"at":datetime.now(timezone.utc).isoformat(),"pid":p.pid,"creation_time_100ns":process_time(p.pid),"argv":argv,"status":"WAITING_NATIVE_GATE_AND_START"})
print(json.dumps({"controls":launched,"author_controller":p.pid,"state":"WAITING_NATIVE_GATE_AND_START"}))
