"""Continue the failed archival finalizer without overwriting frozen mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
O=A/"native/generation/results/c154"
R=A/"runtime"
P=O/"review_001"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")

accept=json.loads((P/"ACCEPTANCE.json").read_bytes())
assert accept["verdict"]=="correct"
failure={
    "at":now(),
    "source":"c154_finalize_math_001.py",
    "actual_exit_code":1,
    "actual_error":"AssertionError at line 181: assert not target.exists()",
    "cause":"Existing byte-identical producer source snapshots were not admitted by the finalizer.",
    "mathematical_files_already_written":[
        {"path":p.name,"bytes":p.stat().st_size,"sha256":sha(p.read_bytes())}
        for p in [O/"FINAL_RESULT.md",O/"FINAL_SCOPE.json",
                  O/"ROOT_DEPENDENCY_GRAPH.mmd",O/"RESUME.md",
                  O/"PROMPT_RESULT_MAP.json"]],
    "repair":"Continue from producer-source binding, requiring byte equality for every pre-existing source; do not rewrite the mathematics.",
    "new_model_calls":0,
}
save(R/"MATH_FINALIZER_FAILURE_001.json",failure)
source=Path("G:/c154_finalize_math_001.py").read_text(encoding="utf8")
tail=source[source.index('sources=R/"producer_sources"'):]
old='''    assert not target.exists()
    shutil.copyfile(p,target)'''
new='''    if target.exists():
        assert target.read_bytes()==p.read_bytes(),str(target)
    else:
        shutil.copyfile(p,target)'''
assert old in tail
tail=tail.replace(old,new,1)
exec(compile(tail,"c154_finalize_math_002_continuation","exec"),globals())
