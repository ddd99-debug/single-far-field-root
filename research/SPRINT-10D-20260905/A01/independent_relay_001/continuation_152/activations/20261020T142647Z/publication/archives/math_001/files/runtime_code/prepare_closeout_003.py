"""C152-only non-model archive adapter and terminal metadata preparation.

Preserve the unexecuted inherited closeout template, do not fabricate its
failure, and do not modify an accepted statement, proof, request or response.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os

A = Path(__file__).resolve().parents[1]
R = A / "runtime"
P = A / "publication"
now = lambda: datetime.now(timezone.utc).isoformat()


def atomic(path, value):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    os.replace(temp, path)


old = R / "UNEXECUTED_LEGACY_ADAPTERS.json"
prior = json.loads(old.read_bytes())
atomic(R / "UNEXECUTED_TEMPLATE_AUDIT_002.json", {
    "at": now(),
    "status": "UNEXECUTED_COPIED_TEMPLATES_NOT_C152_EVIDENCE",
    "prior_audit": {
        "path": old.name,
        "sha256": hashlib.sha256(old.read_bytes()).hexdigest(),
        "files": prior["files"],
    },
    "additional_file": "finish_c152_controls_002.py",
    "sha256": hashlib.sha256((R / "finish_c152_controls_002.py").read_bytes()).hexdigest(),
    "reason": "Copied C151 return/scope and a C151 failure narrative were detected before execution. No such C152 failure occurred. This template will not be executed.",
    "replacement": "finish_c152_controls_003.py",
    "frozen_math_or_verdict_changed": False,
})

contract = json.loads((A / "RUN_CONTRACT.json").read_bytes())
start = datetime.fromisoformat(contract["T0_utc"])
end = datetime.fromisoformat(contract["hard_end_utc"])
assert (end - start).total_seconds() == 36000
atomic(R / "CLOCK_LABEL_CLARIFICATION.json", {
    "at": now(),
    "activation_id": contract["run_id"],
    "T0_UTC": start.astimezone(timezone.utc).isoformat(),
    "T_stop_UTC": end.astimezone(timezone.utc).isoformat(),
    "original_T0_string": contract["T0_utc"],
    "original_T_stop_string": contract["hard_end_utc"],
    "note": "Original *_utc field values include an explicit +08:00 offset. They encode the correct instants but their labels are imprecise; no clock or deadline was reset.",
    "clock_changed": False,
})

source = P / "archive_nonmodel_001.py"
target = P / "archive_nonmodel_002.py"
assert not target.exists()
text = source.read_text(encoding="utf8")
needle = "    # Exact public activation records only; no transcript/log wildcard."
assert text.count(needle) == 1
text = text.replace(needle, """    # Additional C152 execution audit: public dispatch/model metadata only.
    if s.startswith('review_001/EXECUTION_ROLE_AUDIT/') and name in (
        'ROLE_CAP_DEVIATION.json', 'ROLE_METADATA.json',
        'ACTUAL_SUPPLEMENTAL_DISPATCH.json',
    ):
        return True

""" + needle)
needle = "    for name in ('T0_BINDING.json','BOOTSTRAP_RECONCILIATION.json'"
assert text.count(needle) == 1
text = text.replace(needle, """    for name in (
        'UNEXECUTED_LEGACY_ADAPTERS.json', 'UNEXECUTED_TEMPLATE_AUDIT_002.json',
        'CLOCK_LABEL_CLARIFICATION.json', 'QUOTA_OBSERVATION_003.json',
        'COORDINATOR_FINAL_MATH_AUDIT.json', 'TERMINAL_ROLE_RECONCILIATION.json',
    ):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for name in (
        'prepare_closeout_003.py', 'finish_c152_controls_003.py',
        'audit_native_roles_001.py',
    ):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)

""" + needle)
target.write_text(text, encoding="utf8", newline="\n")
compile(text, str(target), "exec")
atomic(P / "ARCHIVER_IDENTITY_002.json", {
    "at": now(),
    "path": str(target),
    "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    "parent_path": str(source),
    "parent_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "scope": "Exact additional C152 role audit, clock-label clarification and non-model closeout adapters; unchanged write protection and raw-byte readback.",
    "prior_archiver_or_snapshots_modified": False,
    "model_calls": 0,
})
print(json.dumps({"archive_adapter": str(target), "clock_reset": False, "model_calls": 0}))
