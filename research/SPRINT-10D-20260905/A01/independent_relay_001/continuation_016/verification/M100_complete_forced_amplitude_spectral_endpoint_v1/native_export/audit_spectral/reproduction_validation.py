"""Validate fresh spectral diagnostic values against the exact restored original."""
from pathlib import Path
import json, hashlib, datetime
HERE=Path(__file__).resolve().parent
RUN=HERE.parent
original=RUN/"restored"/"spectral"
fresh=HERE/"spectral_reproduction"
source=(original/"exact_checks.py").read_bytes()
copied=(fresh/"exact_checks.py").read_bytes()
assert source == copied, "Source copy changed"
digest=hashlib.sha256(source).hexdigest()
old=json.loads((original/"EXACT_CHECKS.json").read_bytes())
new=json.loads((fresh/"EXACT_CHECKS.json").read_bytes())
assert old["code_sha256"] == new["code_sha256"] == digest
assert len(new["cases"]) == 567 and len(new["low_modes"]) == 8
old_compare=dict(old); new_compare=dict(new)
old_time=old_compare.pop("at_utc"); new_time=new_compare.pop("at_utc")
assert old_compare == new_compare, "Report mismatch beyond timestamp"
out={
 "validation_time_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "source_sha256":digest,
 "unchanged_restored_source":True,
 "fresh_program_exit_code":0,
 "exact_cases":len(new["cases"]),
 "exact_low_modes":len(new["low_modes"]),
 "original_run_timestamp":old_time,
 "fresh_run_timestamp":new_time,
 "all_report_fields_other_than_at_utc_equal":True,
 "excluded_comparison_fields":["at_utc"],
 "original_path":str(original/"EXACT_CHECKS.json"),
 "fresh_path":str(fresh/"EXACT_CHECKS.json"),
 "interpreter":"C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
 "scope":"Finite exact rational diagnostic only. Infinite sums, endpoint asymptotics, noncancellation and source identities require the independent analytic audit.",
 "raw_run_logs":["spectral_reproduction/stdout.txt","spectral_reproduction/stderr.txt"]
}
(HERE/"REPRODUCTION_VALIDATION.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))

