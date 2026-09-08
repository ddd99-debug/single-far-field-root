"""Compare supplied executable/certificate artifacts, without parsing proof logic."""
from pathlib import Path
import hashlib
import json
import sys

root = Path(__file__).resolve().parent
packet = (root / "prompt.md").read_text(encoding="utf-8")

def supplied_artifact(name, language):
    marker = "# Complete accompanying file: " + name
    after = packet.split(marker, 1)[1]
    return after.split("```" + language + "\n", 1)[1].split("\n```", 1)[0]

code = supplied_artifact("certify_complex_dipole.py", "python")
replayed_code = (root / "first_order_audit/certify_complex_dipole.py").read_text(encoding="utf-8")
fresh = json.loads((root / "first_order_audit/fresh_certificate.json").read_text(encoding="utf-8"))
original = json.loads(supplied_artifact("complex_dipole_certificate.json", "text"))
prior_replay = json.loads(supplied_artifact("CERTIFICATE_REPLAY.certificate.json", "text"))
result = {
    "python_executable": sys.executable,
    "assertions_active": not sys.flags.optimize,
    "supplied_code_matches_replayed_code_normalized_newlines": code.strip() == replayed_code.strip(),
    "fresh_certificate_equals_supplied_certificate_as_json": fresh == original,
    "fresh_certificate_equals_supplied_replay_as_json": fresh == prior_replay,
    "input_prompt_sha256": hashlib.sha256((root / "prompt.md").read_bytes()).hexdigest(),
    "note": "Content comparison supplements the fresh replay and mathematical audit; historical certificate statuses are not premises."
}
assert all(result[k] for k in result if k.startswith("supplied_code_") or k.startswith("fresh_certificate_"))
(root / "archive_checks.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

# Store the exact supplied theorem statement in initialized run metadata.
statement = packet.split(". Statement: ", 1)[1].split(". Proof:", 1)[0].strip()
meta_path = root.parent.parent / "memory" / root.name / "meta.json"
meta = json.loads(meta_path.read_text(encoding="utf-8"))
meta["statement"] = statement
meta["statement_source"] = "results/" + root.name + "/prompt.md"
meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
