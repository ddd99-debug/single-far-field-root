from pathlib import Path
import json
import hashlib
base=Path(__file__).resolve().parent
restored=base.parent/"restored"
old_code=restored/"generation/results/relay001/continuation_016_mellin_borel/certify_blocks.py"
new_code=base/"execute/generation/results/relay001/continuation_016_mellin_borel/certify_blocks.py"
old_report=restored/"generation/logs/relay001/continuation_016_mellin_borel/block_02_certificate.json"
new_report=base/"execute/generation/logs/relay001/continuation_016_mellin_borel/block_02_certificate.json"
assert old_code.read_bytes()==new_code.read_bytes()
old=json.loads(old_report.read_bytes()); new=json.loads(new_report.read_bytes())
differing=[k for k in sorted(set(old)|set(new)) if old.get(k)!=new.get(k)]
assert not [k for k in differing if k!="python"], differing
q=int(new["arithmetic_scale"])
assert len([n for b in new["blocks"] for n in b["degrees"]])==128
assert all(int(v)<13*q for b in new["blocks"] for v in b["inverse_row_bound_numerators"])
result={
"source_bytes_identical":True,
"source_sha256":hashlib.sha256(new_code.read_bytes()).hexdigest(),
"mathematical_fields_identical":True,
"differing_fields":differing,
"stored_report_raw_sha256":hashlib.sha256(old_report.read_bytes()).hexdigest(),
"fresh_report_raw_sha256":hashlib.sha256(new_report.read_bytes()).hexdigest(),
"all_128_inverse_rows_strictly_below_13":True,
"finite_head_degrees":new["finite_head_degrees"],
"nonzero_divisors":new["all_d_0_through_131_certified_nonzero"],
"maximum_inverse_bound_numerator":new["computed_inverse_bound_numerator"],
"scope":"Exact finite certificate reproduction and byte/value binding. Infinite tail and forcing restoration audited analytically in RESULT.md."
}
(base/"REPRODUCTION.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))

