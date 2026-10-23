"""Administrative native helper refill after receipt ec6f6ccbed96f590."""
import json,os,subprocess
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022";p=act/"parallel24_roster.json";r=json.loads(p.read_text())
for u in [{"actor":"sub66","stem":"helper_homogeneous_phase_scaling","task":"homogeneous phase scaling","output":"HOMOGENEOUS_PHASE_SCALING_ADVICE.md"},{"actor":"sub77","stem":"helper_weak_source_renewal","task":"weak source renewal","output":"WEAK_SOURCE_RENEWAL_ADVICE.md"}]:
    h=next(h for h in r["helpers"] if h["actor"]==u["actor"])
    old=act/(h["stem"]+".pid")
    if old.exists():
        state=subprocess.run(["ps","-p",old.read_text().strip(),"-o","stat="],capture_output=True,text=True).stdout.strip()
        if state and not state.startswith("Z"):raise SystemExit("Refuse live reuse "+u["actor"])
    pf=act/(u["stem"]+".pid")
    if pf.exists():raise SystemExit("Refuse duplicate launch "+u["actor"])
    env=os.environ.copy();env["PYTHONUNBUFFERED"]="1"
    with (act/(u["stem"]+".launch.log")).open("w") as log:
        child=subprocess.Popen(["pharos","sub",root.name+"/"+u["actor"],(act/(u["stem"]+".txt")).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
    pf.write_text(str(child.pid)+"\n");h.update(u);h.update(launched_utc=datetime.now(timezone.utc).isoformat(),preserve=False,reuse=True,previous_return_received_gm="ec6f6ccbed96f590")
    atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+"\n")
    print(u["actor"],child.pid,u["task"],flush=True)

