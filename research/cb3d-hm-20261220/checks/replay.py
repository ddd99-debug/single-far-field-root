"""Rerun the archived mathematics checks in a temporary directory.
No network access, native review or changes to archived inputs. Run without -O.
Choose 'bounds' or 'explore'. Stdout is a JSON report. Logs copied through
different platforms may differ only in EOL markers, so we compare LF content.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

if len(sys.argv)!=2 or sys.argv[1] not in ("bounds","explore") or not __debug__:
    sys.exit("Run python checks/replay.py bounds  or  python checks/replay.py explore")
src=Path(__file__).resolve().parent
mode=sys.argv[1]
env=dict(os.environ)
env.update(PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1",
           OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
summary={"mode":mode,"python":sys.version.split()[0],"checks":[]}
if mode=="bounds":
    import flint
    summary.update(flint=flint.__version__)
else:
    import numpy,scipy
    summary.update(numpy=numpy.__version__,scipy=scipy.__version__)
def digest(b):
    return hashlib.sha256(b).hexdigest()
def nl(b):
    return b.replace(b"\r\n",b"\n")
def check(group,args,files=(),stdout_file=None):
    start=time.monotonic()
    command=[sys.executable,"-X","utf8",*args]
    x=subprocess.run(command,env=env,cwd=work/group,capture_output=True)
    if x.returncode:
        sys.stderr.buffer.write(x.stderr)
        sys.exit(f"Failed {group} {args}")
    data={"group":group,"args":args,"seconds":round(time.monotonic()-start,3),"returncode":x.returncode,"outputs":[]}
    if x.stderr:data["stderr"]=x.stderr.decode("utf8","replace")[-700:]
    for name in files or [stdout_file]:
        b=nl(x.stdout if stdout_file else (work/group/name).read_bytes())
        old=nl((src/group/name).read_bytes())
        r={"file":name,"lf_sha256":digest(b),"reference_lf_sha256":digest(old),"same":b==old}
        if stdout_file:
            r["body"]=b.decode("utf8")
        elif name.endswith(".jsonl"):
            for line in b.splitlines():json.loads(line)
            r["lines"]=len(b.splitlines())
        elif name.endswith(".json"):
            json.loads(b)
        data["outputs"].append(r)
    summary["checks"].append(data)
    print(group,args[0],data["seconds"],[r["same"] for r in data["outputs"]],file=sys.stderr,flush=True)

with tempfile.TemporaryDirectory(prefix="cb-hm-replay-") as td:
    work=Path(td)
    for folder in ("hm","hm-coverage","hm-rooms","hm-mirror"):
        (work/folder).mkdir()
        for f in (src/folder).glob("*.py"):
            if f.name not in ("serve_review.py","assemble_loops.py"):
                shutil.copyfile(f,work/folder/f.name)
    if mode=="bounds":
        check("hm-coverage",["hm95_rationals.py"],stdout_file="hm95-rational-check.txt")
        check("hm-mirror",["mirror_hm95.py"],stdout_file="mirror-hm95.log")
        for title in ("rooms-rings-cert","rooms-six-cert"):
            check("hm-rooms",[title+".py"],stdout_file=title+".log")
    else:
        for title,outputs in [
          ("wave_control",["wave_result.jsonl"]),
          ("ring_run",["ring_observations.jsonl"]),
          ("ring_levels",["ring_levels.jsonl"]),
          ("run_probes",["graph-steps.jsonl","shape-budget.jsonl","shape-relaxed.jsonl","auxiliary.jsonl"])]:
            check("hm",[title+".py"],outputs)
        for title in ("scan","box","depth","nonradial","opt","recheck"):
            check("hm-coverage",["upper_"+title+".py"],["upper-"+title+".jsonl"])
        for name in ["oblique_probe.py","mixed_probe.py"]:
            shutil.copyfile(work/"hm"/name,work/"hm-mirror"/name)
        for fn,stem in (("benchmark","bessel"),("polebench","pole"),("moatbench","moat"),
                        ("recheck","refine"),("recheck_moat","moat-refine")):
            check("hm-mirror",["-c","import grazing_probe as g; g."+fn+"()"],["grazing-"+stem+".json"])
summary["identical_after_eol"]=all(r["same"] for x in summary["checks"] for r in x["outputs"])
print(json.dumps(summary,ensure_ascii=False,indent=2))
