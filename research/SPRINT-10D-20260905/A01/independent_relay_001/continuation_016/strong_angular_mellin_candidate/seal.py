from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def jb(x):return(json.dumps(x,ensure_ascii=False,indent=2)+"\n").encode()
def put(p,b):
 with p.open("xb")as f:f.write(b)
out=json.loads((D/"EXACT_OUTPUT.json").read_bytes())
assert out["source_sha256"]==H((D/"exact_checks.py").read_bytes())
assert out["counts"]=={"rational_factorization_and_positive_bound":200,"independent_polynomial_long_division_vs_boundary_jets":24}
ast.parse((D/"exact_checks.py").read_text(encoding="utf-8"))
readback={"at_utc":datetime.now(timezone.utc).isoformat(),"status":"AUTHOR_PROOF_CANDIDATE_PRIVATE_READBACK",
 "complete_statement_sha256":H((D/"STATEMENT.md").read_bytes()),
 "complete_proof_sha256":H((D/"PROOF.md").read_bytes()),
 "counterattacks_sha256":H((D/"COUNTERATTACKS.md").read_bytes()),
 "actual_finite_tool":{"chunk":"3f28be","exit_code":0},
 "exact_output_sha256":H((D/"EXACT_OUTPUT.json").read_bytes()),
 "diagnostic_code_sha256":out["source_sha256"],
 "counts":out["counts"],"all_s_and_all_fixed_T_claim_proved_analytically_not_by_test":True,
 "fresh_verifier_called":False,"native_model_called":False,"actual_Psi1_lower_claimed":False,
 "no_external_mathematical_source_or_old_verdict_premise":True}
put(D/"READBACK.json",jb(readback))
rows=[{"path":p.relative_to(D).as_posix(),"bytes":p.stat().st_size,"sha256":H(p.read_bytes())}
      for p in sorted(D.rglob("*"))if p.is_file()]
put(D/"MANIFEST.json",jb({"scope":"All earlier private author-candidate files; not self-referential.","files":rows}))
lines=[r["sha256"]+"  "+r["path"]for r in rows]+[H((D/"MANIFEST.json").read_bytes())+"  MANIFEST.json"]
put(D/"CHECKSUMS.sha256",("\n".join(sorted(lines))+"\n").encode())
for line in lines:
 h,n=line.split("  ",1);assert H((D/n).read_bytes())==h
result={"status":"PRIVATE_STRONG_ANGULAR_MELLIN_CANDIDATE_SEALED",
 "statement_sha256":readback["complete_statement_sha256"],"proof_sha256":readback["complete_proof_sha256"],
 "counterattacks_sha256":readback["counterattacks_sha256"],"readback_sha256":H((D/"READBACK.json").read_bytes()),
 "exact_output_sha256":readback["exact_output_sha256"],
 "manifest_sha256":H((D/"MANIFEST.json").read_bytes()),"checksums_sha256":H((D/"CHECKSUMS.sha256").read_bytes())}
put(D/"SEAL.json",jb(result));print(json.dumps(result,indent=2))

