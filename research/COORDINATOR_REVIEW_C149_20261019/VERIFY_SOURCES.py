#!/usr/bin/env python3
"""Verify fetched UTF-8 records against fixed GitHub bindings. No network calls.

Usage: python VERIFY_SOURCES.py fetched_records.json output_report.json
Each input record has ref, path, content (exact UTF-8 string), and sha
(GitHub returned Git blob SHA-1). SOURCE_BINDINGS.json sits beside this script.
"""
import hashlib
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).parent

def h(value):
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()

def blob(value):
    raw = value.encode()
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

manifest = json.loads((ROOT / "SOURCE_BINDINGS.json").read_bytes())
raw_records = json.loads(Path(sys.argv[1]).read_bytes())
records = {}
for row in raw_records:
    key = (row["ref"], row["path"])
    if key in records:
        assert records[key]["content"] == row["content"], key
    records[key] = row
assert set(records) == {(r["ref"], r["path"]) for r in manifest["sources"]}
lookup = {}
byte_checks = []
for bound in manifest["sources"]:
    row = records[(bound["ref"], bound["path"])]
    raw = row["content"].encode()
    assert len(raw) == bound["bytes"]
    assert h(raw) == bound["sha256"]
    assert blob(row["content"]) == bound["git_blob_sha1"] == row["sha"]
    for alias in bound["aliases"]:
        lookup[alias] = row
    byte_checks.append(dict(ref=row["ref"], path=row["path"], bytes=len(raw),
                            sha256=h(raw), git_blob_sha1=blob(row["content"]),
                            exact=True))

index_record = lookup["index"]
index_entries = {}
tick = chr(96)
pattern = r"^- \[([^]]+)\]\(([^)]+)\) — (\d+) bytes; SHA-256 " + tick + r"([a-f0-9]{64})" + tick
for match in re.finditer(pattern, index_record["content"], re.MULTILINE):
    label, link, size, digest = match.groups()
    if link.startswith("https://github.com/ddd99-debug/single-far-field-root/blob/"):
        parts = urlparse(link).path.split("/")
        ref, path = parts[4], "/".join(parts[5:])
    else:
        assert not link.startswith("http"), link
        ref = index_record["ref"]
        path = posixpath.normpath(posixpath.join(posixpath.dirname(index_record["path"]), link))
    index_entries[(ref, path)] = dict(bytes=int(size), sha256=digest)
assert len(index_entries) == manifest["terminal_index_entries"]
indexed_count = 0
for check in byte_checks:
    expected = index_entries.get((check["ref"], check["path"]))
    check["terminal_index_present"] = expected is not None
    if expected:
        assert expected["bytes"] == check["bytes"]
        assert expected["sha256"] == check["sha256"]
        indexed_count += 1

def inline_deps(proof, deps):
    raw = proof.encode()
    out = []
    for dep in deps:
        p = rb"SHA256: " + dep["sha256"].encode() + rb"\r?\nConsumed scope: [^\r\n]*\r?\n\r?\n"
        offsets = [m.end() for m in re.finditer(p, raw)
                   if h(raw[m.end():m.end()+dep["bytes"]]) == dep["sha256"]]
        assert offsets, dep["path"]
        out.append(dict(path=dep["path"], bytes=dep["bytes"],
                        sha256=dep["sha256"], exact_embedded_bytes=True))
    return out

binding_checks = []
for n in ["001", "002"]:
    prefix = "math/review_" + n + "/"
    text = lambda suffix: lookup[prefix + suffix]["content"]
    decoded = lambda suffix: json.loads(text(suffix))
    request = decoded("REQUEST.json")
    statement = text("STATEMENT.md")
    proof = text("PROOF.md") if n == "001" else lookup["proof2"]["content"]
    actual = text("ACTUAL_RESPONSE.json") if n == "001" else lookup["actual2"]["content"]
    native = text("NATIVE_VERIFICATION.json")
    start = decoded("NATIVE_CALL_STARTED.json")
    returned = decoded("NATIVE_RETURN_BINDING.json")
    accepted = decoded("COORDINATOR_ACCEPTANCE.json")
    dispatch = decoded("COORDINATOR_DISPATCH_BINDING.json")
    assert request["statement"] == statement
    assert request["proof"] == proof
    assert json.loads(actual) == json.loads(native)
    assert json.loads(actual)["verdict"] == "correct"
    assert len({h(text("REQUEST.json")), start["request_sha256"],
                returned["request_sha256"], accepted["request_sha256"],
                dispatch["request_sha256"]}) == 1
    assert len({h(statement), accepted["statement_sha256"], dispatch["statement_sha256"]}) == 1
    assert len({h(proof), accepted["proof_sha256"], dispatch["proof_sha256"]}) == 1
    assert len({h(native), returned["native_verification_sha256"], accepted["native_response_sha256"]}) == 1
    assert h(actual) == accepted["actual_response_sha256"]
    assert len({start["native_run_id"], returned["native_run_id"], accepted["native_run_id"]}) == 1
    if n == "002":
        assert [{k: v for k, v in d.items() if k != "proof_inline"} for d in request["dependencies"]] == json.loads(lookup["deps2"]["content"])
        for dep in request["dependencies"]:
            assert len(dep["proof_inline"].encode()) == dep["bytes"]
            assert h(dep["proof_inline"]) == dep["sha256"]
    binding_checks.append(dict(review=n, native_run_id=returned["native_run_id"],
        statement_exact=True, proof_exact=True, request_hashes_consistent=True,
        response_hashes_consistent=True, actual_native_semantic_equal=True,
        actual_native_bytes_equal=actual == native,
        statement_sha256=h(statement), proof_sha256=h(proof),
        request_sha256=h(text("REQUEST.json")), actual_response_sha256=h(actual),
        native_response_sha256=h(native),
        inline_dependencies=inline_deps(proof, request["dependencies"])))

before = json.loads(lookup["controller/OLD_GOAL_BEFORE_METADATA.json"]["content"])
after = json.loads(lookup["runtime/OLD_GOAL_FINAL_READONLY.json"]["content"])
old_goal_fields = ["thread_id", "status", "createdAt", "updatedAt", "tokensUsed", "objective_sha256"]
assert all(before[k] == after[k] for k in old_goal_fields)
state = json.loads(lookup["math/FINAL_PROCESS_STATE.json"]["content"])
stderr = lookup["hard_stop/WATCHDOG_CLOSE_STDERR.txt"]["content"]
assert h(stderr) == state["watchdog"]["observed_stderr_sha256"]
assert stderr.replace("\r\n", "\n") == state["watchdog"]["exact_stderr"]
readback = json.loads(lookup["readback"]["content"])
assert readback["remote_all_bytes_equal"] is True
assert len(readback["files"]) == 76
assert all(r["exact"] is True for r in readback["files"])
by_key = {(r["ref"], r["path"]): r for r in byte_checks}
overlap = []
for r in readback["files"]:
    item = by_key.get((r["remote_commit"], r["remote_path"]))
    if item:
        assert item["bytes"] == r["bytes"]
        assert item["sha256"] == r["sha256"]
        assert item["git_blob_sha1"] == r["git_blob_sha1"]
        overlap.append(r["remote_path"])
report = dict(selected_C149_sources=len(byte_checks),
    terminal_index_entries=len(index_entries), selected_indexed_sources=indexed_count,
    all_selected_bytes_hashes_and_blobs_match=True,
    byte_checks=byte_checks, native_binding_checks=binding_checks,
    old_goal_historical_fields_unchanged=True, old_goal_before_at=before["at"],
    old_goal_after_at=after["at"], watchdog_exact_raw_log_matched=True,
    historical_readback_entries=76, independently_refetched_readback_overlap=len(overlap),
    independently_refetched_readback_paths=overlap,
    current_user_local_runtime_observed=False,
    new_native_verification_or_local_workflow_started=False,
    mathematical_acceptance_added=False)
Path(sys.argv[2]).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k not in
    ["byte_checks", "native_binding_checks", "independently_refetched_readback_paths"]},
    ensure_ascii=False, indent=2))
