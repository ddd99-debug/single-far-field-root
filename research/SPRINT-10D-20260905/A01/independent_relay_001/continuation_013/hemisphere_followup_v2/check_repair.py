"""Repair provenance, exact nonunit counterchecks, raw rerun, and textual diff.

Writes only to this new v2 directory. Reads but never writes v1 or its audit.
No model calls, native verification, installation, or Git operations.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from datetime import datetime, timezone
import difflib
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parents[1]
OLD=BASE/".runtime"/"c013_hemisphere_followup"
OLD_PUBLIC=BASE/"continuation_013"/"hemisphere_followup"
AUDIT=BASE/".runtime"/"verification"/"results"/"20260909T075013Z_e3123c8a6ebb"

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

old_manifest=json.loads((OLD/"FREEZE_MANIFEST.json").read_text(encoding="utf-8"))
old_checks=[]
for item in old_manifest["files"]:
    p=OLD/item["path"]
    ok=p.is_file() and p.stat().st_size==item["bytes"] and digest(p)==item["sha256"]
    old_checks.append({"path":item["path"],"unchanged":ok,"sha256":digest(p)})
assert all(it["unchanged"] for it in old_checks)
assert digest(OLD/"FREEZE_MANIFEST.json")=="fba8f6eb74aed3c55bfd9d7ce6a04339b6c48178db86e9120982213e0b37584e"
assert (OLD_PUBLIC/"FREEZE_MANIFEST.json").read_bytes()==(OLD/"FREEZE_MANIFEST.json").read_bytes()
assert all(digest(OLD_PUBLIC/it["path"])==it["sha256"] for it in old_manifest["files"])
print("All 10 frozen v1 payload files and the v1 manifest remain unchanged in both old directories.")

reports=[]
for name in ["verification.json","RESULT.md","statement_checks.json","FOUNDATIONS.md"]:
    source=AUDIT/name
    copy=ROOT/"prior_native_report"/name
    reports.append({"path":"prior_native_report/"+name,"source_path":source.as_posix(),"source_sha256":digest(source),"copy_sha256":digest(copy),"byte_equal":source.read_bytes()==copy.read_bytes()})
assert all(it["byte_equal"] for it in reports)
report=json.loads((ROOT/"prior_native_report"/"verification.json").read_text(encoding="utf-8-sig"))
assert report["verdict"]=="wrong"
seq=json.loads((ROOT/"prior_native_report"/"statement_checks.json").read_text(encoding="utf-8-sig"))
assert sum(len(s["steps"]) for s in seq)==82
print("All four actual wrong-report artifacts are byte-identical copies; 82 steps retained.")

proof=(ROOT/"PROOF.md").read_text(encoding="utf-8")
assert [line.split('.')[0] for line in proof.splitlines() if line.startswith('## ')]==[f"## {j}" for j in range(1,9)]
assert "The nontrivial case has a<=1" not in proof
assert "Its outward normal is v;" not in proof
assert "a<=|v|" in proof and "v dot n=|v|>0" in proof
print("Complete eight-section proof retained; both erroneous formulas are absent.")

changes=[]
diff=[]
for name in ["STATEMENT.md","PROOF.md"]:
    before=(OLD/name).read_bytes()
    after=(ROOT/name).read_bytes()
    changes.append({"path":name,"old_sha256":digest(OLD/name),"new_sha256":digest(ROOT/name),"old_crlf":before.count(b'\r\n'),"new_crlf":after.count(b'\r\n'),"old_lf":before.count(b'\n'),"new_lf":after.count(b'\n')})
    diff.extend(difflib.unified_diff(before.decode('utf-8').splitlines(keepends=True),after.decode('utf-8').splitlines(keepends=True),fromfile="v1/"+name,tofile="v2/"+name))
(ROOT/"REPAIR.diff").write_text(''.join(diff),encoding="utf-8",newline="")
assert digest(ROOT/"check_exact_energy.py")==digest(OLD/"check_exact_energy.py")
assert (ROOT/"check_exact_energy.log.txt").read_bytes()==(OLD/"check_exact_energy.log.txt").read_bytes()
print("The original 23-check source and old final log are byte-identical to v1.")

v=(F(-3),F(4),F(0)); n=(F(-3,5),F(4,5),F(0))
checks={
    "old a<=1 counterexample is retained": F(3,2)>1 and F(3,2)<=2,
    "v=2e1 has corrected unit normal e1": F(2)*1==2,
    "nonaxis v has squared norm 25": sum(x*x for x in v)==25,
    "nonaxis corrected normal is unit": sum(x*x for x in n)==1,
    "nonaxis v dot n equals |v|=5": sum(x*y for x,y in zip(v,n))==5,
    "unnormalized support threshold can exceed one": F(9,2)>1 and F(9,2)<=5,
    "second-order directional scaling is L^2": F(5)**2==25,
}
for label,ok in checks.items():
    print(f"{label}: {ok}")
assert all(checks.values())

run=subprocess.run([sys.executable,str(ROOT/"check_exact_energy.py")],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
(ROOT/"check_exact_energy.v2_rerun.log.txt").write_bytes(run.stdout)
(ROOT/"check_exact_energy.v2_stderr.log.txt").write_bytes(run.stderr)
old_log=(ROOT/"check_exact_energy.log.txt").read_bytes()
rerun={"executable":sys.executable,"returncode":run.returncode,"stdout_bytes":len(run.stdout),"stderr_bytes":len(run.stderr),"old_log_bytes":len(old_log),"exact_stdout_equals_preserved_v1_log":run.stdout==old_log,"stdout_sha256":sha256(run.stdout).hexdigest(),"stderr_sha256":sha256(run.stderr).hexdigest()}
print(f"Unchanged 23-check script rerun exit: {run.returncode}")
print(f"Raw stdout byte-identical to preserved v1 log: {run.stdout==old_log}")
assert run.returncode==0
assert b"All 23 exact arithmetic/polynomial checks succeeded." in run.stdout

obj={"created_utc":datetime.now(timezone.utc).isoformat(),"v1_native_verdict":"wrong","v2_native_verdict":"not_run_by_author","v1_files":old_checks,"v1_manifest_sha256":digest(OLD/"FREEZE_MANIFEST.json"),"prior_native_reports":reports,"mathematical_file_changes":changes,"normalization_checks":checks,"rerun":rerun}
(ROOT/"repair_artifacts.json").write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Repair records written. No native verification or terminal original-problem claim.")
