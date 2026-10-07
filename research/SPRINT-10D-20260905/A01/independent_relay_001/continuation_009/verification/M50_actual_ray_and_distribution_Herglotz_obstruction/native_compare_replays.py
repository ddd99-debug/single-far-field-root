"""Compare the fresh replays with their supplied numerical claims; no growth inference."""
from pathlib import Path
import json, hashlib
RUN=Path(__file__).resolve().parent
BASE=RUN.parents[3]
def read(p): return json.loads(p.read_text(encoding="utf-8-sig"))
bindings=read(RUN/"source_bindings_checked.json")
assert len(bindings)==42 and all(x["match"] for x in bindings)
first=read(RUN/"replays/first_order/complex_dipole_certificate.json")
original_first=read(BASE/"continuation_006/shape_incidence_continuation/complex_dipole_certificate.json")
assert first==original_first
assert first["status"]=="PASS"
assert [b["dimension"] for b in first["blocks"]]==[64,64]
actual=read(RUN/"replays/actual_N/actual_N_interval_evaluation_v3.json")
original=read(BASE/"continuation_007/actual_defect_attack/actual_N_interval_evaluation_v3.json")
assert actual["rows"]==original["rows"]
assert all(r["n_excludes_zero"] for r in actual["rows"])
summaries=[]
for entry in read(RUN/"replay_manifest.json"):
    if not entry.get("exists"): continue
    assert entry["exit_code"]==0 and entry["source_sha256"]==entry["copy_sha256"]
    directory=RUN/"replays"/entry["label"]
    summaries.append({"label":entry["label"],"exit_code":0,"empty_stderr":(directory/"stderr.log").stat().st_size==0})
actual_entry=read(RUN/"replay_actual_N_manifest.json")
assert actual_entry["exit_code"]==0
summaries.append({"label":"actual_N","exit_code":0,"empty_stderr":(RUN/"replays/actual_N/stderr.log").stat().st_size==0})
out={"source_binding_entries":len(bindings),"all_bindings_match":True,
     "successful_script_replays":len(summaries),"replays":summaries,
     "first_order_full_json_matches_supplied":True,
     "inverse_blocks":[64,64],"finite_inverse_norm_bound":1000,
     "analytic_tail_bound":"<10^-200, with the written all-index proof",
     "full_inverse_bound":"<2000 by the Neumann argument",
     "actual_N_row_count":len(actual["rows"]),"actual_N_rows_match_supplied":True,
     "scope":"Finite arithmetic and interval records only. The asymptotics and physical obstruction are verified from the written proofs."}
(RUN/"replay_comparison.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))

