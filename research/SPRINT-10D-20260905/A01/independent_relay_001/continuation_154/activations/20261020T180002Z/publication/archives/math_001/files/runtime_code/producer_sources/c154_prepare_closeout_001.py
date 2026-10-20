"""Prepare C154-only read-only terminal observation and archive coverage."""
from pathlib import Path
import hashlib
import json

A = Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
R = A / "runtime"
old = A.parents[2] / "continuation_153/activations/20261020T161647Z/runtime/read_final_native_state_001.py"
assert old.is_file()
target = R / "read_final_native_state_001.py"
assert not target.exists()
text = old.read_text(encoding="utf8")
text = text.replace("c153_readonly_final", "c154_readonly_final")
text = text.replace('cwd=K["native_workspace"])',
                    'cwd=K["native_workspace"], creationflags=subprocess.CREATE_NO_WINDOW)')
assert "c153_readonly_final" not in text
target.write_text(text, encoding="utf8", newline="\n")

archive = A / "publication/archive_nonmodel_002.py"
assert not (A / "publication/LAST_PUBLICATION.json").exists()
text = archive.read_text(encoding="utf8")
before = hashlib.sha256(archive.read_bytes()).hexdigest()
text = text.replace("'PROMPT_RESULT_MAP.json','FINAL_SCOPE.json'):",
    "'PROMPT_RESULT_MAP.json','FINAL_SCOPE.json',\n"
    "                'COMMAND_APPROVAL_SCOPE_CORRECTION.json',\n"
    "                'FINAL_RECEIPT_BINDING.json'):")
needle = "    # Preserve the preceding exact readback only in a later snapshot/commit."
assert needle in text
extra = """    # Exact C154 terminal metadata and run-local shutdown code.
    for name in ('RUN_CONTRACT_BEFORE_MATH_FREEZE.json',
                 'CLOSEOUT_SOURCE_BINDING.json','CLOSEOUT_LOCAL_FAILURE.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for name in ('read_final_native_state_001.py',):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for name in ('FINAL_ARCHIVE_DONE.json',):
        p=PUB/name
        if p.exists():add('publication_receipts/'+name,p)

"""
text = text.replace(needle, extra + needle)
archive.write_text(text, encoding="utf8", newline="\n")
binding = {
    "scope": "C154-owned closeout; no model or Goal mutation",
    "readonly_script_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    "archive_before_sha256": before,
    "archive_after_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
    "archive_snapshot_has_started": False,
}
(R / "CLOSEOUT_SOURCE_BINDING.json").write_text(
    json.dumps(binding, indent=2) + "\n", encoding="utf8")
print(json.dumps(binding))
