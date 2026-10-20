"""Byte-bound review assembly, not a mathematical computation or submission."""
from pathlib import Path
import hashlib, json

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/c152/review_001"
PARTS = [
    "results/c152/FIXED_PHYSICAL_FOUNDATION.md",
    "results/c152/PHYSICAL_TRACE_MATCH.md",
    "results/c152/RESONANCE_LEDGER.md",
    "results/c152/ATOMIC_AND_TWO_COPY.md",
    "results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md",
    "results/c152/JOINT_COLLISION_FINITENESS.md",
]
PROVENANCE = [
    "data/c152.refs/C143_PROOF_002.md",
    "data/c152.refs/C143_DEPENDENCIES_002.md",
    "data/c152.refs/C143_PROOF_007.md",
    "data/c152.refs/SRC_080",
]
def digest(b):
    return hashlib.sha256(b).hexdigest()
def putjson(path, obj):
    path.write_bytes((json.dumps(obj, ensure_ascii=False, indent=2)+"\n").encode())

if (OUT/"REVIEW_READY").exists():
    raise SystemExit("Already frozen; refusing to overwrite review_001")
OUT.mkdir(parents=True, exist_ok=True)
bodies = OUT/"dependency_bodies"
bodies.mkdir(exist_ok=True)
bindings = []
proof = [
    "# Complete consumed proof for C152 review_001\n\n"
    "Independently review claims1--5 in the statement for mathematical "
    "correctness, novelty scope, actual physical contribution and exclusions. "
    "All carrying bodies follow IN THIS PROOF FIELD. File names and hashes "
    "are identifiers, not substitutes for those bodies. No old verdict is "
    "a premise. The high-frequency conditional proposal is not submitted.\n"
]
for kind, paths in [("carrying_derivation",PARTS),("provenance_only",PROVENANCE)]:
    for i,p in enumerate(paths):
        b=(ROOT/p).read_bytes()
        name=f"{kind}_{i+1:02d}_{Path(p).name}"
        (bodies/name).write_bytes(b)
        s=b.decode("utf-8-sig")
        proof.append(f"\n\n# BEGIN COMPLETE BODY: {p}\nRole: {kind}\n\n{s}"
                     f"\n\n# END COMPLETE BODY: {p}\n")
        bindings.append({"source":p,"frozen_copy":str((bodies/name).relative_to(ROOT)).replace("\\","/"),
                         "role":kind,"bytes":len(b),"sha256":digest(b),
                         "body_supplied_in_consumed_field":"proof",
                         "author_read_scope":"FULL_TEXT"})
proof.append(
    "\n\n# Final restricted theorem\n\n## statement\n"
    "Claims1--5 are exactly the complete STATEMENT.md supplied in the "
    "consumed statement field. No global or terminal claim is substituted.\n\n"
    "## proof\nThe carrying bodies above prove the claimed chain: real "
    "physical foundation and gluing; complete ordered spectrum; genuine "
    "doubled physical orbit and exact sector comparison; independent "
    "small-radius physical separation; complete analytic branches and "
    "nonidentical full physical residual, followed by compactness. The "
    "C143 bodies and old multiplicity proof are supplied for provenance "
    "comparison only. Isolated surviving physical collisions remain open.\n"
)
proof_text="".join(proof)
(OUT/"PROOF.md").write_bytes(proof_text.encode())
statement=(OUT/"STATEMENT.md").read_bytes().decode("utf-8")
request={"statement":statement,"proof":proof_text}
putjson(OUT/"REQUEST.json",request)
putjson(OUT/"DEPENDENCIES.json",{
    "activation":"C152_20261020T142647Z",
    "review_scope":["mathematical correctness","dependency sufficiency","novelty","physical contribution","exclusions"],
    "inherited_acceptance":False,"external_paper_theorems_imported":[],
    "standard_foundations":"Exact hypotheses and carrying constructions are stated in FIXED_PHYSICAL_FOUNDATION and JOINT_COLLISION_FINITENESS; elementary spectral form theory is stated in RESONANCE_LEDGER.",
    "all_bodies_in_consumed_fields":True,"dependencies":bindings,
    "excluded":"HIGH_FREQUENCY_TEST.md and all unread C150/C151 complex continuation are not premises."})
putjson(OUT/"DEPENDENCY_BINDINGS.json",{
    "activation":"C152_20261020T142647Z","encoding":"UTF-8",
    "source_copies_preserve_original_bytes":True,
    "proof_concatenation":"Source bodies decoded as UTF-8, optional BOM stripped; embedded line endings preserved. JSON escapes decode to exactly STATEMENT.md and PROOF.md.",
    "bindings":bindings,
    "consumed_fields":[
        {"field":"statement","file":"STATEMENT.md","sha256":digest((OUT/"STATEMENT.md").read_bytes())},
        {"field":"proof","file":"PROOF.md","sha256":digest((OUT/"PROOF.md").read_bytes())}
    ]})
readback=json.loads((OUT/"REQUEST.json").read_bytes())
assert readback["statement"].encode()==(OUT/"STATEMENT.md").read_bytes()
assert readback["proof"].encode()==(OUT/"PROOF.md").read_bytes()
for row in bindings:
    assert digest((ROOT/row["frozen_copy"]).read_bytes())==row["sha256"]
files=sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in {"CHECKSUMS.sha256","REVIEW_READY"})
manifest="".join(f"{digest(p.read_bytes())}  {p.relative_to(OUT).as_posix()}\n" for p in files)
(OUT/"CHECKSUMS.sha256").write_bytes(manifest.encode())
ready={
    "status":"REVIEW_READY_NOT_SUBMITTED",
    "activation":"C152_20261020T142647Z",
    "requested_model":"gpt-6-astra","requested_reasoning":"ultra","requested_service_tier":"priority",
    "actual_backend_attestation":"UNKNOWN",
    "scheduling_owner":"coordinator","author_must_not_submit":True,
    "max_timeout_seconds":3600,
    "request_sha256":digest((OUT/"REQUEST.json").read_bytes()),
    "manifest_sha256":digest((OUT/"CHECKSUMS.sha256").read_bytes()),
    "wire_requirement":"Pass REQUEST statement/proof unchanged; all dependency bodies are inside proof. Preserve actual wire bytes and return separately.",
}
putjson(OUT/"REVIEW_READY",ready)
print(json.dumps({"status":ready["status"],"request_bytes":(OUT/"REQUEST.json").stat().st_size,
                  "request_sha256":ready["request_sha256"],"dependency_bodies":len(bindings)}))
