"""Replay the twelve recorded optimizations exactly as saved, in isolation.
The optional --pilot checks only the older screening parameters in fit section 2.

This checks data provenance only. It does not show optimality, enclose
a zero or certify any analytical implication. Floating point results may
differ on other machines. The interval checks use the frozen input arrays.
"""
from pathlib import Path
import sys
import os
import tempfile
import shutil
import json
import hashlib
import subprocess

for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[n]="1"
import scipy
import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
root=Path(__file__).resolve().parent
author=root/"author"
plan=author/"fit-inputs.txt"
def sha(data):
    return hashlib.sha256(data).hexdigest()

scripts=("trial.py","mfs.py")
expected=["fit"+x for x in "ABCDE"]+["ms"+x for x in "ABCDEFG"]
args=[s.split() for s in plan.read_text("utf8").splitlines() if s.strip()]
assert args[-1]==["python","certify-ms.py"]
assert [a[8] for a in args[:-1]]==expected
results=dict(python=sys.version.split()[0],scipy=scipy.__version__,numpy=np.__version__,
             plan=sha(plan.read_bytes()),scripts={n:sha((author/n).read_bytes()) for n in scripts},
             runs=[])
def clean(b):
    return b.decode("utf-8-sig").replace("\r\n","\n").strip().encode("utf8")

if "--pilot" in sys.argv:
    # Reconstruct these constants in a temporary copy without overwriting trial.py.
    # The log for this older preliminary test did not accompany the array.
    source=(author/"trial.py").read_text("utf8")
    assert source.count(".76*")==2 and source.count("125*w[:,0]")==1
    updated=source.replace(".76*",".70*").replace("125*w[:,0]","10*w[:,0]")
    with tempfile.TemporaryDirectory(prefix="ht-pilot-") as pdir:
        work=Path(pdir)
        (work/"pilot.py").write_bytes(updated.encode("utf8"))
        cmd=["pilot.py","7",".37","14","4",".00001","24","fit1"]
        raw=subprocess.check_output([sys.executable,"-X","utf8",*cmd],cwd=work)
        pilot=dict(inputs=cmd,run_script_sha256=sha(updated.encode("utf8")),
                   frozen_sha256=sha((author/"fit1.npz").read_bytes()),
                   replayed_log=clean(raw).decode("utf8"),arrays={})
        with np.load(work/"fit1.npz",allow_pickle=False) as a, np.load(author/"fit1.npz",allow_pickle=False) as b:
            assert set(a.files)==set(b.files)=={"params","p","c"}
            for k in sorted(a.files):
                assert a[k].shape==b[k].shape and a[k].dtype==b[k].dtype
                pilot["arrays"][k]=dict(frozen=sha(b[k].tobytes()),replayed=sha(a[k].tobytes()),
                                    same_bytes=(a[k].tobytes()==b[k].tobytes()))
    print(json.dumps(pilot,indent=2))
    sys.exit(0)

with tempfile.TemporaryDirectory(prefix="ht-replay-") as d:
    folder=Path(d)
    for n in scripts:
        shutil.copyfile(author/n,folder/n)
    for i,cmd in enumerate(args[:-1]):
        prefix=expected[i]
        assert cmd[:2]==["python",scripts[int(i>=5)]]
        # All arguments are numbers except the literal output prefix
        # and the one previously generated input to msD.
        assert len(cmd)==(9 if i<5 else 11+int(prefix=="msD"))
        assert cmd[8]==prefix
        if prefix=="msD":
            assert cmd[-1]=="msB.npz" and (folder/"msB.npz").is_file()
        assert np.isfinite([float(s) for s in cmd[2:8]+cmd[9:11]]).all()
        out=subprocess.run([sys.executable,"-X","utf8",*cmd[1:]],cwd=folder,stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE,check=True)
        log=clean((author/(prefix+".txt")).read_bytes())
        actual=clean(out.stdout)
        fields={}
        f=prefix+".npz"
        with np.load(folder/f,allow_pickle=False) as new, np.load(author/f,allow_pickle=False) as old:
            assert set(old.files)==set(new.files)=={"params","p","c"}
            for k in ("params","p","c"):
                x,y=old[k],new[k]
                assert x.shape==y.shape and x.dtype==y.dtype
                assert np.isfinite(x).all() and np.isfinite(y).all()
                fields[k]=dict(shape=list(x.shape),dtype=x.dtype.str,
                       frozen=sha(x.tobytes()),replayed=sha(y.tobytes()),
                       same_bytes=(x.tobytes()==y.tobytes()),max_abs_diff=float(np.max(np.abs(x-y))))
        same=all(q["same_bytes"] for q in fields.values())
        res=dict(prefix=prefix,inputs=cmd[2:],archive_sha256=sha((author/f).read_bytes()),
                 all_arrays_same_bytes=same,arrays=fields,
                 frozen_log=sha(log),replayed_log=sha(actual),same_log=actual==log,
                 warning_lines=len(out.stderr.splitlines()))
        if actual!=log:
            res["changed_log"]=actual.decode("utf8")
        results["runs"].append(res)
        print(prefix,"arrays",same,"log",actual==log,"warnings",res["warning_lines"],
              file=sys.stderr,flush=True)
print(json.dumps(results,indent=2))
