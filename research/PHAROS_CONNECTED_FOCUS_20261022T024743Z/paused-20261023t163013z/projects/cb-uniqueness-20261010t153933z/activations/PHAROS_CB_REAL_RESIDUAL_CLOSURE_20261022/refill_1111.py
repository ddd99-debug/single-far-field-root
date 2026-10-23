"""Administrative targeted native continuations after complete report reception."""
import json,os,subprocess
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022"
p=act/"parallel24_roster.json";r=json.loads(p.read_text())
now=lambda:datetime.now(timezone.utc).isoformat()
w=next(x for x in r["workers"] if x["actor"]=="closuredeep")
w.update(round=5,task="R5 actual analytic DtN and geometric trace growth on retained deep strip",task_file="activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/TASK_closuredeep_analytic_trace_growth.md",preserve=False,launched_utc=now(),launch_result="native assign/cmp/start separately confirmed after R4 max_rounds; mainreceipt3ccbe5acced718a6")
updates=[{"actor":"sub67","stem":"helper_deep4_whole","task":"deep4 whole","output":"DEEP4_WHOLE_ADVICE.md"},{"actor":"sub71","stem":"helper_finite_source_reality","task":"finite source reality","output":"FINITE_SOURCE_REALITY_ADVICE.md"},{"actor":"sub72","stem":"helper_ordinary_annihilator_classification","task":"ordinary annihilator classification","output":"ORDINARY_ANNIHILATOR_CLASSIFICATION_ADVICE.md"}]
for u in updates:
    h=next(x for x in r["helpers"] if x["actor"]==u["actor"])
    oldpidfile=act/(h["stem"]+".pid")
    if oldpidfile.exists():
        pid=int(oldpidfile.read_text())
        line=subprocess.run(["ps","-p",str(pid),"-o","stat="],capture_output=True,text=True).stdout.strip()
        if line and not line.startswith("Z"):raise SystemExit("Refuse live-home reuse "+u["actor"])
    pf=act/(u["stem"]+".pid")
    if pf.exists():raise SystemExit("Refuse duplicate new assignment launch "+u["stem"])
    env=os.environ.copy();env["PYTHONUNBUFFERED"]="1"
    with (act/(u["stem"]+".launch.log")).open("w") as log:
        child=subprocess.Popen(["pharos","sub",root.name+"/"+u["actor"],(act/(u["stem"]+".txt")).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
    pf.write_text(str(child.pid)+"\n")
    h.update(u);h.update(launched_utc=now(),preserve=False,reuse=True,previous_return_received_gm="18b10921397887dd")
    atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+"\n")
    print(u["actor"],child.pid,u["task"],flush=True)
atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+"\n")

