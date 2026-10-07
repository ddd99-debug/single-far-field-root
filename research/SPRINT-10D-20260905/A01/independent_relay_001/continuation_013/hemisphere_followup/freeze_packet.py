"""Freeze or verify only the final, mirrorable follow-up payload."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys

ROOT=Path(__file__).resolve().parent
NAMES=[
    "STATEMENT.md", "PROOF.md", "RESULT.md", "RESUME.md",
    "ATTACK_LEDGER.md", "SOURCES_AND_PROVENANCE.md", "AUTHOR_AUDIT.md",
    "check_exact_energy.py", "check_exact_energy.log.txt", "freeze_packet.py",
]
MANIFEST=ROOT/"FREEZE_MANIFEST.json"

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

if "--verify" in sys.argv:
    obj=json.loads(MANIFEST.read_text(encoding="utf-8"))
    bad=[]
    for item in obj["files"]:
        p=ROOT/item["path"]
        if not p.is_file() or p.stat().st_size!=item["bytes"] or digest(p)!=item["sha256"]:
            bad.append(item["path"])
    if {it["path"] for it in obj["files"]}!=set(NAMES):
        bad.append("payload inventory")
    print(f"Final payload files verified: {len(obj['files'])}")
    print(f"Failures: {bad}")
    print("Manifest and verification log excluded from payload self-reference.")
    print("Integrity evidence only; no native proof verification claimed.")
    raise SystemExit(bool(bad))

obj={
    "schema":"acyclic-mirrored-author-payload-v1",
    "frozen_at_utc":datetime.now(timezone.utc).isoformat(),
    "candidate":"Imaginary-translation energy bridge countertest, including multiple-Dirichlet-eigenvalue ball",
    "strict_whole_boundary_status":"UNRESOLVED",
    "verification":"Author proof and 23 exact rational/polynomial checks; no native verifier",
    "excluded":"Manifest itself, verification log, and private preliminary development log",
    "files":[{"path":name,"bytes":(ROOT/name).stat().st_size,"sha256":digest(ROOT/name)} for name in NAMES],
}
MANIFEST.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"Frozen {len(NAMES)} final payload files without self-reference.")
