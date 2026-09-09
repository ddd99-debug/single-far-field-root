"""Freeze the independent FC1--FC4 review. Hash/read only outside this directory."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
def stamp():
    return datetime.now(timezone.utc).isoformat()
def info(p):
    data=p.read_bytes()
    return {"path":str(p),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
def save(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

native = RELAY/".runtime/generation/results/relay001/continuation_009_third_pass/FLAT_CORRECTION_ATTACK.md"
snapshot = HERE/"FLAT_CORRECTION_ATTACK_OBSERVED.md"
assert native.read_bytes()==snapshot.read_bytes(), "Native source changed: preserve a new snapshot and review before freezing."
save("FINAL_SOURCE_CHECK.json",{
    "observed_utc":stamp(),
    "source_last_write_utc":datetime.fromtimestamp(native.stat().st_mtime,timezone.utc).isoformat(),
    "source":info(native),
    "snapshot":info(snapshot),
    "byte_equal":True,
    "interpretation":"File observation only; no process control or verifier status inferred."
})
sources=[
    (native,"Complete observed native mathematical draft; independent audit target."),
    (RELAY/"continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md",
     "Complete proof reread; radial finite-Hankel, all-degree phase and interpolation comparison. No prior verdict premise."),
    (RELAY/"continuation_008/entire_continuation_attack/LINEAR_SCALE_DIAGNOSTIC.md",
     "Complete exact fixed-trace interpolation diagnostic reread for comparison."),
    (RELAY/".runtime/generation/results/relay001/continuation_009_third_pass/flat_correction/reproduce.py",
     "Complete source read, not executed. Finite checks and HTML extraction are not mathematical premises.")
]
save("SOURCE_MANIFEST.json",{
    "created_utc":stamp(),
    "sources":[dict(info(p),role=role,read_scope="complete") for p,role in sources],
    "candidate_closure":{
        "statement":"STATEMENT.md","proof":"PROOF.md",
        "retained_proof_files_required":[],
        "reason":"All carrying Bessel, harmonic, projection, tail and parameter arguments reconstructed in full in PROOF.md.",
        "standard_background":[
            "Finite-dimensional real analytic implicit-function theorem",
            "Spherical harmonic calculus, with the particular identities derived or explained in the proof",
            "Unique continuation for Helmholtz solutions in a connected real domain"
        ],
        "prior_native_verdicts_used_as_premises":False
    },
    "execution_scope":"No verifier, Git, Goal, B, install, process control or numerical replay performed.",
    "primary_fulltexts_copied":False,
    "public_source_claim":"The native draft names primary references. This reviewer imports no additional primary-paper theorem; complete elementary carrying arguments are provided in PROOF.md."
})
files=[p for p in HERE.iterdir() if p.is_file() and p.name not in {"FREEZE_MANIFEST.json","CHECKSUMS.sha256"}]
files.sort(key=lambda p:p.name)
save("FREEZE_MANIFEST.json",{
    "frozen_utc":stamp(),
    "status":"Independent mathematical candidate prepared; not submitted by this reviewer.",
    "scope":"FC1--FC4 only; fixed-plane original and particular Borel residual undecided.",
    "files":[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files],
    "submit_exactly":{"statement":info(HERE/"STATEMENT.md"),"proof":info(HERE/"PROOF.md")},
    "self_hash_rule":"This manifest omits itself; CHECKSUMS includes it and omits only CHECKSUMS itself."
})
checks=[p for p in HERE.iterdir() if p.is_file() and p.name!="CHECKSUMS.sha256"]
checks.sort(key=lambda p:p.name)
(HERE/"CHECKSUMS.sha256").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in checks),encoding="utf-8")
print(json.dumps({name:info(HERE/name) for name in ["STATEMENT.md","PROOF.md","AUDIT.md","SOURCE_MANIFEST.json","FREEZE_MANIFEST.json"]},indent=2))

