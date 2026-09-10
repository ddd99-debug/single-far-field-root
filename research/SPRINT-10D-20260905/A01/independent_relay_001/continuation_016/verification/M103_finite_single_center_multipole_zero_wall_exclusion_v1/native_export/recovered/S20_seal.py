from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast

D=Path(__file__).resolve().parent
S=D.parent/"c016_finite_multipole_attack_001"
def sha(b): return hashlib.sha256(b).hexdigest()
def rec(p):
    b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":sha(b)}
def newjson(name,x):
    p=D/name
    assert not p.exists(),"Refusing overwrite: "+str(p)
    p.write_bytes(json.dumps(x,ensure_ascii=False,indent=2).encode()+b"\n")

snap=D/"sources"
snap.mkdir(exist_ok=False)
rows=[]
reads={"STATEMENT.md":"e7da7e","PROOF.md":"f7e070","ADVERSE_CHECKS.md":"ef95d1"}
for name,receipt in reads.items():
    p=S/name; raw=p.read_bytes()
    assert raw.decode("utf-8").encode("utf-8")==raw
    dest=snap/name;dest.write_bytes(raw)
    assert dest.read_bytes()==p.read_bytes()
    rows.append({"name":name,**rec(p),"snapshot":str(dest),"complete_read_receipt":receipt})
newjson("SOURCE_RECEIPT.json",{
    "status":"THREE_REQUESTED_SOURCES_BYTE_BOUND",
    "at_utc":datetime.now(timezone.utc).isoformat(),
    "source_root":str(S),"sources":rows,
    "read_scope":"Exactly the three requested complete files; no previous verdict or other research file read as premise.",
    "additional_math_sources_read":[],
    "external_page_or_API_calls":False,
    "source_edits":False,
    "mathematical_basics":"Polynomial UFD/Gauss lemma, smooth/analytic implicit and inverse function theorems, one-variable holomorphic identity theorem; finite Hankel expression reconstructed from elementary bases and recurrence."
})
ast.parse(Path(__file__).read_text(encoding="utf-8"))
math=["PRELIMINARY.md","PROOF_CHECKS.md","ADVERSE_REPORT.md","SCOPE.md"]
for name in math:
    b=(D/name).read_bytes()
    t=b.decode("utf-8")
    assert t.strip() and "\x00" not in t
    assert t.encode("utf-8")==b
newjson("READBACK.json",{
    "status":"PRIVATE_AUTHOR_CROSSCHECK_READBACK_PASS",
    "at_utc":datetime.now(timezone.utc).isoformat(),
    "math_files":[rec(D/n) for n in math],
    "complete_source_count":3,
    "source_snapshots_byte_equal":True,
    "numerical_experiments":0,
    "native_model_verifier_calls":0,
    "mathematical_counterexample_or_gap_found":False,
    "scope_qualification":"Far-out-only expansions require continuation to the boundary; the stated all-x formula needs no such extra step.",
    "author_verdict_used_as_premise":False,
    "fresh_verifier_PASS_claim":False,
    "original_global_uniqueness_claim":False,
    "mechanical_sealing_code_ast_parsed":True,
    "failures_or_revisions_in_this_lane":[],
})
for p in D.rglob("*.json"): json.loads(p.read_bytes())
exclude={"MANIFEST.json","CHECKSUMS.sha256","SEAL.json"}
files=sorted(p for p in D.rglob("*") if p.is_file() and p.relative_to(D).as_posix() not in exclude)
m={"scope":"Independent private AUTHOR mathematical audit of finite single-center multipole theorem",
   "files":[{"relative_path":p.relative_to(D).as_posix(),**rec(p)} for p in files]}
newjson("MANIFEST.json",m)
text="".join(f'{r["sha256"]}  {r["relative_path"]}\n' for r in m["files"])
text+=sha((D/"MANIFEST.json").read_bytes())+"  MANIFEST.json\n"
(D/"CHECKSUMS.sha256").write_bytes(text.encode())
for row in m["files"]: assert rec(D/row["relative_path"])["sha256"]==row["sha256"]
for row in rows:
    assert rec(Path(row["path"]))["sha256"]==row["sha256"]
    assert Path(row["path"]).read_bytes()==Path(row["snapshot"]).read_bytes()
newjson("SEAL.json",{
    "status":"PRIVATE_AUTHOR_CROSSCHECK_SEALED",
    "manifest_sha256":sha((D/"MANIFEST.json").read_bytes()),
    "checksums_sha256":sha((D/"CHECKSUMS.sha256").read_bytes()),
    "readback_sha256":sha((D/"READBACK.json").read_bytes()),
    "source_receipt_sha256":sha((D/"SOURCE_RECEIPT.json").read_bytes()),
    "manifest_file_count":len(m["files"]),
    "fresh_verification":False,
})
print((D/"SEAL.json").read_text(encoding="utf-8"))
for name in ["PROOF_CHECKS.md","ADVERSE_REPORT.md","SOURCE_RECEIPT.json"]:
    print(json.dumps(rec(D/name)))

