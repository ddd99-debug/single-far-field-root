"""Administrative native helper launch from explicit main-authored continuation specs."""
import json,os,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022";p=act/"parallel24_roster.json";r=json.loads(p.read_text())
spec=json.loads(Path(sys.argv[1]).read_text())
for u in spec:
    h=next(x for x in r["helpers"] if x["actor"]==u["actor"])
    old=act/(h["stem"]+".pid")
    if old.exists():
        state=subprocess.run(["ps","-p",old.read_text().strip(),"-o","stat="],capture_output=True,text=True).stdout.strip()
        if state and not state.startswith("Z"):raise SystemExit("Refuse live-home reuse "+u["actor"])
    pf=act/(u["stem"]+".pid")
    if pf.exists():raise SystemExit("Refuse duplicate launch "+u["stem"])
    env=os.environ.copy();env["PYTHONUNBUFFERED"]="1"
    with (act/(u["stem"]+".launch.log")).open("w") as log:
        child=subprocess.Popen(["pharos","sub",root.name+"/"+u["actor"],(act/(u["stem"]+".txt")).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
    pf.write_text(str(child.pid)+"\n")
    h.update(u);h.update(launched_utc=datetime.now(timezone.utc).isoformat(),preserve=False,reuse=True)
    atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+"\n")
    print(u["actor"],child.pid,u["task"],flush=True)

