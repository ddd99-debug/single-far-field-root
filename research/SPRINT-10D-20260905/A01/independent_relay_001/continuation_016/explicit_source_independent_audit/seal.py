from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,ast,difflib

D=Path(__file__).resolve().parent
B=D.parent.parent
N=B/".runtime"/"generation"/"results"/"relay001"/"continuation_016_explicit_source"
R=B/".runtime"/"generation"/"data"/"relay001"/"continuation_016_explicit_source.refs"
def sha(raw): return hashlib.sha256(raw).hexdigest()
def record(p): 
    b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":sha(b)}
def newjson(name,value):
    p=D/name
    assert not p.exists(), "Refusing overwrite: "+str(p)
    p.write_bytes(json.dumps(value,ensure_ascii=False,indent=2).encode()+b"\n")

checks={}
for line in (N/"CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    if line.strip():
        h,p=line.split("  ",1)
        checks[p]=h
source_bindings=json.loads((N/"SOURCE_BINDINGS.json").read_bytes())
staged={r["matching_path"]:r for r in source_bindings["sources"]}
items=[
 ("SOURCE_DEFINITION.md",N/"SOURCE_DEFINITION.md","full mathematical read c76032"),
 ("PROOF_KERNELS.md",N/"PROOF_KERNELS.md","full mathematical read 82dbdb"),
 ("PROOF_BOREL.md",N/"PROOF_BOREL.md","full mathematical read 2b4436"),
 ("PROOF_TELESCOPES.md",N/"PROOF_TELESCOPES.md","full mathematical read 1c0b99"),
 ("ADVERSE_CHECKS.md",N/"ADVERSE_CHECKS.md","full mathematical read cc2f30"),
 ("SOURCE_BINDINGS.json",N/"SOURCE_BINDINGS.json","full provenance/index read 2c3a74"),
 ("new_PROOF_NEW.md",R/"new"/"PROOF_NEW.md","full prefix/suffix read 420127 plus 0b48ff; truncation recovered"),
 ("new_SOURCE_AUDIT.md",R/"new"/"SOURCE_AUDIT.md","full context read c7204e; not all its historical ancestors imported"),
 ("native_CHECKSUMS.sha256",N/"CHECKSUMS.sha256","complete byte/manifest read; relevant entries displayed cada84"),
]
S=D/"sources"
S.mkdir(exist_ok=False)
rows=[]
for name,p,scope in items:
    raw=p.read_bytes()
    target=S/name
    target.write_bytes(raw)
    assert target.read_bytes()==p.read_bytes()
    row={"name":name,**record(p),"snapshot":str(target),"read_scope":scope}
    if p.parent==N and p.name!="CHECKSUMS.sha256":
        key="results/relay001/continuation_016_explicit_source/"+p.name
        assert sha(raw)==checks[key]
        row["native_checksum_match"]=True
    if p.parent==R/"new":
        key="data/relay001/continuation_016_explicit_source.refs/new/"+p.name
        assert sha(raw)==staged[key]["sha256"]
        row["native_staged_binding_match"]=True
    rows.append(row)
newjson("SOURCE_RECEIPT.json",{
 "status":"ACTUAL_SOURCE_SNAPSHOT_BYTE_BINDINGS_PASS",
 "at_utc":datetime.now(timezone.utc).isoformat(),
 "root_reported_terminal":{"chunk":"47871a","exit_code":0,"finished_at":"2026-09-10T19:56:13.0499113Z","label":"ROOT_REPORTED, not raw native terminal"},
 "sources":rows,
 "source_mutations_by_this_audit":False,
 "verifier_or_old_author_acceptance_as_premise":False,
 "not_recertified":["old M02 inverse and original actual-solution existence chain","original physical alternatives"],
})
v1=(D/"ELABORATIONS_v1_before_domain_precision.md").read_text(encoding="utf-8").splitlines(keepends=True)
v2=(D/"ELABORATIONS.md").read_text(encoding="utf-8").splitlines(keepends=True)
diff="".join(difflib.unified_diff(v1,v2,fromfile="ELABORATIONS_v1_before_domain_precision.md",tofile="ELABORATIONS.md"))
assert "right-hand exterior region" in diff
(D/"ELABORATIONS_domain_precision.diff").write_bytes(diff.encode())
out=json.loads((D/"EXACT_OUTPUT.json").read_bytes())
assert out["status"]=="EXACT_FINITE_CROSSCHECK_PASS" and out["total_cases"]==2120
assert out["source_sha256"]==sha((D/"exact_checks.py").read_bytes())
assert sha((D/"EXACT_OUTPUT.json").read_bytes())=="1ed69a545461f20409e9f10144c4718c8042dec74fc8c52ac041dc203698288e"
ast.parse((D/"exact_checks.py").read_text(encoding="utf-8"))
ast.parse(Path(__file__).read_text(encoding="utf-8"))
newjson("EXECUTION_RECEIPT.json",{
 "provenance":"Visible structured tool-result receipt, not raw native session",
 "chunk_id":"e06a5a","exit_code":0,"reported_wall_time_seconds":0.2644797,
 "command":r"C:\Users\dell\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"+" -Xutf8 -B "+str(D/"exact_checks.py"),
 "math_run_count":1,"cases":out["total_cases"],"code":record(D/"exact_checks.py"),
 "actual_output_file":record(D/"EXACT_OUTPUT.json"),"scope":out["scope"],
})
math=["PRELIMINARY.md","AUDIT.md","ELABORATIONS.md"]
for name in math:
    raw=(D/name).read_bytes()
    assert raw.decode("utf-8").encode("utf-8")==raw
for p in D.rglob("*.json"): json.loads(p.read_bytes())
newjson("READBACK.json",{
 "status":"PRIVATE_AUTHOR_AUDIT_PACKET_READBACK_PASS",
 "at_utc":datetime.now(timezone.utc).isoformat(),
 "scope":"Byte/complete-JSON/code-AST check, not fresh mathematical verification",
 "source_count":len(rows),
 "source_native_manifest_or_staged_binding_checked":True,
 "math_files":[record(D/name) for name in math],
 "old_draft_retained":record(D/"ELABORATIONS_v1_before_domain_precision.md"),
 "diff":record(D/"ELABORATIONS_domain_precision.diff"),
 "code_ast_parse":True,
 "diagnostic_cases":2120,
 "literal_native_wording_issue":"ADVERSE_CHECKS item 12 bounded-pole sentence; original bytes preserved",
 "fatal_B17_counterexample_found":False,
 "fresh_verifier_PASS_claim":False,
})
exclude={"MANIFEST.json","CHECKSUMS.sha256","SEAL.json"}
files=sorted(p for p in D.rglob("*") if p.is_file() and p.relative_to(D).as_posix() not in exclude)
manifest={"scope":"Private independent AUTHOR mathematical audit of explicit-source candidate","files":[]}
for p in files:
    manifest["files"].append({"relative_path":p.relative_to(D).as_posix(),**record(p)})
newjson("MANIFEST.json",manifest)
text="".join(f'{r["sha256"]}  {r["relative_path"]}\n' for r in manifest["files"])
text+=sha((D/"MANIFEST.json").read_bytes())+"  MANIFEST.json\n"
(D/"CHECKSUMS.sha256").write_bytes(text.encode())
for row in manifest["files"]:
    p=D/row["relative_path"]
    assert record(p)["sha256"]==row["sha256"]
for row in rows:
    assert record(Path(row["path"]))["sha256"]==row["sha256"]
newjson("SEAL.json",{
 "status":"PRIVATE_AUTHOR_AUDIT_SEALED",
 "manifest_sha256":sha((D/"MANIFEST.json").read_bytes()),
 "checksums_sha256":sha((D/"CHECKSUMS.sha256").read_bytes()),
 "readback_sha256":sha((D/"READBACK.json").read_bytes()),
 "source_receipt_sha256":sha((D/"SOURCE_RECEIPT.json").read_bytes()),
 "manifest_files":len(manifest["files"]),
 "native_sources_unchanged_at_final_readback":True,
 "fresh_verification_claim":False,
})
print((D/"SEAL.json").read_text(encoding="utf-8"))
for name in ["AUDIT.md","ELABORATIONS.md","SOURCE_RECEIPT.json","EXACT_OUTPUT.json"]:
    print(json.dumps(record(D/name)))

