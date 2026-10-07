from pathlib import Path
from datetime import datetime, timezone
import ast, hashlib, json

D=Path(__file__).resolve().parent
B=D.parent.parent
SRC=B/".runtime"/"c016_strong_angular_mellin_001"
expected={
    "STATEMENT.md":"ce69ee16609af9e3a525686d09180c28f191f8ffb224e741594606c800b704d1",
    "PROOF.md":"8733d08b3bbc73f7bf738e08235980fba81a717c160feb19960fe4acc6b9ee75",
    "COUNTERATTACKS.md":"3f60891b415c7f712fc973a2bb910e9d82530e3f90b4a37f715bf5ad30d5f106",
}
def digest(raw): return hashlib.sha256(raw).hexdigest()
def file_record(p):
    raw=p.read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=digest(raw))
def write_json(name,value):
    p=D/name
    assert not p.exists(), f"Refusing to overwrite {p}"
    p.write_bytes(json.dumps(value,ensure_ascii=False,indent=2).encode()+b"\n")
records=[]
for name,sha in expected.items():
    p=SRC/name
    rec=file_record(p)
    assert rec["sha256"]==sha,(name,rec,sha)
    assert p.read_bytes().decode("utf-8").encode("utf-8")==p.read_bytes()
    rec["purpose"]="Full read; shared definition/context only, not an undisclosed proof premise."
    records.append(rec)
write_json("SOURCE_BINDINGS.json",{
    "kind":"Actual unchanged frozen source bytes",
    "sources":records,
    "math_dependency":"The new complete algebra proof is self-contained.",
    "native_or_verdict_premises":[],
})
out=json.loads((D/"EXACT_OUTPUT.json").read_bytes())
assert out["status"]=="EXACT_FINITE_DIAGNOSTICS_PASS"
assert out["cases"]==127 and out["exact_coefficients_checked"]==3428
assert out["source_sha256"]==digest((D/"exact_checks.py").read_bytes())
assert digest((D/"EXACT_OUTPUT.json").read_bytes())=="0485bf971dde74d16cc5742f4bc9a925a95abab2409d064a877d6ca36ba82185"
ast.parse((D/"exact_checks.py").read_text(encoding="utf-8"))
ast.parse(Path(__file__).read_text(encoding="utf-8"))
write_json("EXECUTION_RECEIPT.json",{
    "provenance_label":"Visible structured tool-result receipt, not a raw native session",
    "tool_chunk_id":"77ddd4",
    "tool_exit_code":0,
    "tool_reported_wall_time_seconds":0.2180052,
    "command":str(Path(r"C:\Users\dell\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"))+" -Xutf8 -B "+str(D/"exact_checks.py"),
    "mathematical_execution_count":1,
    "status":out["status"],
    "cases":out["cases"],
    "exact_coefficients_checked":out["exact_coefficients_checked"],
    "actual_output_file":file_record(D/"EXACT_OUTPUT.json"),
    "actual_code_file":file_record(D/"exact_checks.py"),
    "not_asserted":["native verifier execution","infinite analytic certificate from finite tests"],
})
math=["PRELIMINARY.md","STATEMENT.md","PROOF.md","COUNTERATTACKS.md"]
for name in math:
    raw=(D/name).read_bytes()
    txt=raw.decode("utf-8")
    assert raw==txt.encode("utf-8")
    assert txt.strip() and "\x00" not in txt
for p in D.glob("*.json"):
    json.loads(p.read_bytes())
write_json("READBACK.json",{
    "status":"PRIVATE_AUTHOR_PACKET_READBACK_PASS",
    "at_utc":datetime.now(timezone.utc).isoformat(),
    "full_model_read_receipts":{"PROOF.md":"7fad5b","STATEMENT.md":"c2f07e","COUNTERATTACKS.md":"c2f07e"},
    "math_files":[file_record(D/name) for name in math],
    "source_files_unchanged":True,
    "exact_code_ast_parsed":True,
    "sealing_code_ast_parsed":True,
    "all_existing_json_complete_parse":True,
    "diagnostic_case_count":out["cases"],
    "diagnostic_exact_coefficient_count":out["exact_coefficients_checked"],
    "fresh_verification_claim":False,
    "actual_source_endpoint_claim":False,
})
exclude={"MANIFEST.json","CHECKSUMS.sha256","SEAL.json"}
files=sorted(p for p in D.iterdir() if p.is_file() and p.name not in exclude)
manifest={"scope":"Private self-contained strong Mellin finite algebra AUTHOR candidate",
          "files":[dict(name=p.name,**file_record(p)) for p in files],
          "excluded_from_self_hashing":sorted(exclude)}
write_json("MANIFEST.json",manifest)
checks="".join(f'{r["sha256"]}  {r["name"]}\n' for r in manifest["files"])
checks+=f'{digest((D/"MANIFEST.json").read_bytes())}  MANIFEST.json\n'
(D/"CHECKSUMS.sha256").write_bytes(checks.encode())
for row in manifest["files"]:
    assert file_record(D/row["name"])["sha256"]==row["sha256"]
for name,sha in expected.items():
    assert digest((SRC/name).read_bytes())==sha
seal={
    "status":"AUTHOR_CANDIDATE_SEALED",
    "manifest_sha256":digest((D/"MANIFEST.json").read_bytes()),
    "checksums_sha256":digest((D/"CHECKSUMS.sha256").read_bytes()),
    "readback_sha256":digest((D/"READBACK.json").read_bytes()),
    "frozen_source_sha256":expected,
    "no_native_or_fresh_verifier_claim":True,
    "file_count_manifest":len(manifest["files"]),
}
write_json("SEAL.json",seal)
print(json.dumps(seal,indent=2))
for name in ("STATEMENT.md","PROOF.md","COUNTERATTACKS.md","SOURCE_BINDINGS.json",
             "EXACT_OUTPUT.json","EXECUTION_RECEIPT.json"):
    print(json.dumps(file_record(D/name)))

