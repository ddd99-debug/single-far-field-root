"""Administrative receipt and native same-home continuation only."""
import json, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2]; act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022"
now=datetime.now(timezone.utc).isoformat()
native=json.loads((act/"factPrice.native.json").read_text())
src=root/"workers/stage11r2a/round32_full_source_price_gate"
binding={"fact_id":native["fact_id"],"run":"20261023T103332Z_851d2656841c","timestamp_utc":now,"main_read_scope":"entire native statement, terminal verdict, correction ledger, complete natural report and prior entire independent whole advice; fresh proof retrieved and byte-bound, not main newly read in entirety","matches":{}}
for key,filename in [("statement","S.md"),("proof","P.md")]:
    txt=(src/filename).read_text()
    assert txt==native[key]+"\n"
    binding["matches"][key]={"native_plus_one_terminal_LF_equals_submitted":True,"submitted_sha256":hashlib.sha256(txt.encode()).hexdigest()}
expected=["affc6ad13adab66d","be009316fe50f7a8","9c6765dbbdd8695f","edce6d1507222d53"]
assert native["predecessors"]==expected
binding["ordered_predecessors"]=expected
atomic_write(act/"PRICE_MAIN_NATIVE_BINDING.json",json.dumps(binding,indent=2)+"\n")
release={"timestamp_utc":now,"sole_author":"stage11r2a","round":33,"scope":"ENTIRE final R31 cumulative geometry and physical PDE/FF4 limit consumer, one submission only after complete preflight","prior_gate":{"round":32,"state":"terminal accepted","fact_id":"34fbf721b9d4334b","run":"20261023T103332Z_851d2656841c"},"other_gate_releases":False,"whole_source_author_id":"8fadd07da15c0ce2","whole_advice_main_receipt":"93cf1b27f76f2ba4"}
atomic_write(act/"BUDGET_GATE_RELEASE.json",json.dumps(release,indent=2)+"\n")
p=act/"parallel24_roster.json";r=json.loads(p.read_text())
w=next(x for x in r["workers"] if x["actor"]=="stage11r2a")
w.update(round=33,task="R33 sole entire cumulative geometry/PDE-limit consumer gate",task_file="activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/TASK_stage11r2a_budget_whole_gate.md",preserve=False)
w.pop("launched_utc",None)
updates=[{"actor":"sub65","stem":"helper_deep_data_strip","output":"DEEP_DATA_STRIP_ADVICE.md"},{"actor":"sub66","stem":"helper_n48_whole","output":"N48_WHOLE_ADVICE.md"},{"actor":"sub67","stem":"helper_budget_anchor","output":"BUDGET_ANCHOR_ADVICE.md"},{"actor":"sub68","stem":"helper_phase_zero_microlocal","output":"PHASE_ZERO_MICROLOCAL_ADVICE.md"},{"actor":"sub69","stem":"helper_source_price_spectral","output":"SOURCE_PRICE_SPECTRAL_ADVICE.md"},{"actor":"sub70","stem":"helper_parallel24_portfolio","output":"PARALLEL24_PORTFOLIO_ADVICE.md"}]
for update in updates:
    h=next(x for x in r["helpers"] if x["actor"]==update["actor"])
    h.update(update)
    h.update(task=update["stem"].replace("helper_","").replace("_"," "),preserve=False,reuse=True,previous_return_received_gm="a6ad4c082006e4b8")
    h.pop("launched_utc",None)
atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(binding,indent=2))

