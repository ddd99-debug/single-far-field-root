"""Offline C157 evidence binding audit of saved GitHub responses and local copies.

No network, native verifier, Goal API, numerical node evaluation, or external
mutation is performed.  Only C157_EVIDENCE_BINDINGS.json is written.  All bytes
are checked without newline normalization.  Diagnostic source files containing
historical failed permission attempts are inspected, never executed.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
MAIN_COMMIT = "a07565aa4cdc7130d47ec2d2d79c72af19b9705b"
RUN = "20261021T061334Z_982b7f567516"
GOAL = "01a15c73-b2bc-7573-8dbe-d658bcae0b6c"
ACTIVATION = "C157_20261021T031027Z"
captures = ["initial_sources.json", "core_sources.json", "evidence_sources.json",
            "numeric_sources.json", "ops_sources.json"]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def gitsha(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
index = {e["logical_path"]: e for e in manifest["files"]}
assert len(index) == len(manifest["files"])
initial_aliases = {
    "final": ("coordinator/FINAL_RESULT_030.md", "final_result.md"),
    "native": ("coordinator/accepted_math_001/native_actual/results/verification.json", "native.json"),
    "manifest": (None, "manifest.json"),
    "receipt": ("coordinator/goal_completion_001/TERMINAL_RECEIPT_001_REMOTE_READBACK.json", "receipt.json"),
}
objects, failures, input_bindings = [], [], []
available = {}
attempt_count = 0
empty_large_request = None


def inspect_content(q, content, captured_sha, capture, method):
    logical, local = initial_aliases.get(q["key"], (q["key"], "fetched/" + q["key"]))
    raw = content.encode("utf-8")
    if logical is None:
        assert q["key"] == "manifest" and raw == manifest_raw
        expected = None
    else:
        expected = index[logical]
        if "expected" in q:
            assert q["expected"] == expected
        assert q["path"] == expected["remote_path"]
        assert q["ref"] == expected.get("remote_commit", MAIN_COMMIT)
        assert len(raw) == expected["bytes"]
        assert sha(raw) == expected["sha256"]
        assert gitsha(raw) == expected["git_blob_sha1"]
    if captured_sha is not None:
        assert gitsha(raw) == captured_sha
    local_path = ROOT / local
    assert local_path.exists(), str(local_path)
    assert local_path.read_bytes() == raw, "Local byte mismatch: " + local
    same_remote_aliases = [e["logical_path"] for e in manifest["files"]
                           if e["remote_path"] == q["path"]
                           and e.get("remote_commit", MAIN_COMMIT) == q["ref"]]
    rec = {
        "request_key": q["key"], "logical_path": logical,
        "manifest_aliases_at_same_remote_object": same_remote_aliases,
        "remote_commit": q["ref"], "remote_path": q["path"],
        "capture": capture, "method": method, "bytes": len(raw),
        "sha256": sha(raw), "git_blob_sha1": gitsha(raw),
        "matched_manifest": expected is not None,
        "local_path": local, "local_bytes_equal": True,
        "CRLF_count": raw.count(b"\r\n"),
        "LF_count_including_CRLF": raw.count(b"\n"),
    }
    objects.append(rec)
    if logical is not None:
        available[logical] = raw


for capture in captures:
    raw = (ROOT / capture).read_bytes()
    input_bindings.append({"file": capture, "bytes": len(raw), "sha256": sha(raw)})
    for entry in json.loads(raw):
        attempt_count += 1
        assert entry["status"] == "fulfilled", entry
        q = entry["value"]["request"]
        result = entry["value"]["result"]
        assert not result.get("isError", False)
        structured = result["structuredContent"]
        assert structured.get("encoding") == "utf-8"
        content = structured["content"]
        assert isinstance(content, str)
        if not content and q.get("expected", {}).get("bytes", 0) > 0:
            assert q["key"] == "math/FREQUENCY_FIELD_EXACT_INPUT_005.json"
            empty_large_request = q
            failures.append({
                "capture": capture, "request_key": q["key"],
                "method": "fetch_file", "transport_isError": result.get("isError"),
                "actual_content_bytes": 0, "expected_content_bytes": q["expected"]["bytes"],
                "returned_blob_sha1_metadata": structured["sha"],
                "status": "CONTENT_RETRIEVAL_FAILED_EMPTY_DESPITE_SUCCESS_ENVELOPE",
                "recovered_by": "large_input_blob.json / fetch_blob",
            })
            continue
        inspect_content(q, content, structured.get("sha"), capture, "fetch_file")

assert empty_large_request is not None
blob_raw = (ROOT / "large_input_blob.json").read_bytes()
input_bindings.append({"file": "large_input_blob.json", "bytes": len(blob_raw), "sha256": sha(blob_raw)})
blob = json.loads(blob_raw)
assert not blob.get("isError", False)
inspect_content(empty_large_request, blob["structuredContent"]["content"],
                empty_large_request["expected"]["git_blob_sha1"],
                "large_input_blob.json", "fetch_blob_recovery")


def get(logical):
    assert logical in available, "Required raw object not read: " + logical
    return available[logical]


def obj(logical):
    return json.loads(get(logical))


P = "coordinator/review_packet_001/"
A = "coordinator/accepted_math_001/"
N = A + "native_actual/"
G = "coordinator/goal_completion_001/"
checks = []


def check(name, ok, **details):
    assert ok, name
    checks.append({"name": name, "passed": True, **details})


author_proof = get("math/PROOF.md")
submitted_proof = get(P + "SUBMITTED_PROOF.md")
author_statement = get("math/STATEMENT.md")
submitted_statement = get(P + "SUBMITTED_STATEMENT.md")
request_raw = get(P + "REQUEST.json")
request = json.loads(request_raw)
submission = obj(P + "SUBMISSION_BINDING.json")
return_binding = obj(P + "NATIVE_RETURN_BINDING.json")
acceptance = obj(A + "ACCEPTANCE.json")
verdict_raw = get(N + "results/verification.json")
verdict = json.loads(verdict_raw)
actual_return = obj(N + "runner/ACTUAL_RETURN.json")
prompt = get(P + "ACTUAL_SUBMITTED_NATIVE_PROMPT.md")

check("author proof is an exact raw-byte prefix of submitted proof",
      submitted_proof.startswith(author_proof),
      author_bytes=len(author_proof), submitted_bytes=len(submitted_proof),
      appended_bytes=len(submitted_proof) - len(author_proof),
      author_sha256=sha(author_proof), submitted_sha256=sha(submitted_proof))
check("submitted statement is byte-identical to author statement",
      submitted_statement == author_statement,
      bytes=len(author_statement), sha256=sha(author_statement))
check("decoded REQUEST fields equal submitted UTF-8 bytes exactly",
      set(request) == {"statement", "proof"}
      and request["statement"].encode("utf-8") == submitted_statement
      and request["proof"].encode("utf-8") == submitted_proof)
check("request and decoded input hashes match submission and native return bindings",
      sha(request_raw) == submission["request_sha256"] == return_binding["request_sha256"]
      and sha(submitted_statement) == submission["statement_utf8_sha256"]
      and sha(submitted_proof) == submission["proof_utf8_sha256"],
      request_sha256=sha(request_raw))
check("native run id and verdict response are bound across return and acceptance",
      return_binding["run_id"] == actual_return["run_id"] == acceptance["native_run_id"] == RUN
      and return_binding["native_actual_response"] == actual_return["response"] == verdict
      and verdict["verdict"] == acceptance["native_verdict"] == "correct"
      and sha(verdict_raw) == return_binding["verification_sha256"] == acceptance["verdict_sha256"],
      run_id=RUN, verdict_sha256=sha(verdict_raw))
check("acceptance binds exact author and submitted mathematical bytes",
      acceptance["author_proof_sha256"] == sha(author_proof)
      and acceptance["submitted_proof_sha256"] == sha(submitted_proof)
      and acceptance["author_statement_sha256"] == sha(author_statement)
      and acceptance["statement_sha256"] == sha(submitted_statement))
expected_prompt = (f"Run_id: {RUN}. Statement: ".encode("utf-8")
                   + submitted_statement + b". Proof:\n" + submitted_proof
                   + b"\n\nUse AGENTS.md to verify the above proof for the statement.")
check("actual stdin prompt reconstructs exactly from run id and decoded request",
      prompt == expected_prompt
      and sha(prompt) == return_binding["stdin_sha256"],
      bytes=len(prompt), sha256=sha(prompt),
      normalization="none; mixed original CRLF and LF bytes retained")

saved_hash = return_binding["saved_prompt_sha256"]
saved_matches = [r for r in objects if r["sha256"] == saved_hash]
check("saved prompt is honestly limited to metadata in available evidence",
      not saved_matches and return_binding["saved_prompt_raw_equals_stdin"] is False
      and saved_hash != sha(prompt),
      saved_prompt_sha256_metadata=saved_hash,
      saved_prompt_bytes_acquired=False,
      normalized_LF_CRLF_equality_checked=False,
      explanation="NATIVE_RETURN_BINDING records a possible Windows text-writer transformation; the saved_prompt object itself was not acquired, so normalized equality is not asserted.")

argv = obj(P + "ACTUAL_NATIVE_ARGV.json")
capability = obj(P + "ACTUAL_FINAL_NATIVE_CAPABILITY.json")
check("actual command and capability metadata agree",
      argv["final_argv"] == capability["final_native_argv"]
      and "--dangerously-bypass-approvals-and-sandbox" not in argv["final_argv"]
      and capability["permission_override_added"] is False
      and capability["features"] == {"multi_agent": False, "multi_agent_v2": False}
      and capability["agents_enabled"] is False,
      scope="Recorded argv/capability bytes checked; no current runtime or backend attestation performed.")

packet = obj(P + "FILE_MANIFEST.json")
check("frozen review packet manifest has 131 distinct relative paths",
      packet["activation_id"] == ACTIVATION
      and len(packet["files"]) == len({v["relative_path"] for v in packet["files"]}) == 131)
packet_matched = []
for entry in packet["files"]:
    logical = "math/" + entry["relative_path"]
    if logical in available:
        raw = available[logical]
        assert len(raw) == entry["bytes"] and sha(raw) == entry["sha256"], logical
        packet_matched.append(logical)

native_map = obj(A + "NATIVE_EVIDENCE_MAP.json")
check("native evidence map uses the same actual run id", native_map["run_id"] == RUN)
native_map_matched = []
for entry in native_map["files"]:
    logical = N + entry["archived_relative_path"]
    if logical in available:
        raw = available[logical]
        assert len(raw) == entry["bytes"] and sha(raw) == entry["sha256"], logical
        native_map_matched.append(logical)

completion = obj(G + "GOAL_COMPLETION_READBACK.json")
goal = completion["actual_return"]["result"]["goal"]
final = obj(G + "ACTUAL_FINAL_STATE.json")
protected = obj(G + "PROTECTED_GOALS_READONLY.json")
check("archived actual Goal get returned complete for same activation goal",
      goal["threadId"] == final["goal_id"] == acceptance["goal_id"] == GOAL
      and goal["status"] == final["native_goal_status"] == "complete"
      and final["activation_id"] == ACTIVATION
      and final["native_inflight"] == 0
      and final["C158_started"] is False,
      readback_at=completion["at"], goal_id=GOAL,
      scope="Historical archived get response; no live Goal query performed in this audit.")
check("two protected Goals have matching archived paused observations",
      protected["mutations"] == 0
      and protected["goals"] == final["protected_goals_readonly"]
      and len(protected["goals"]) == 2
      and all(k == v["threadId"] and v["status"] == "paused"
              for k, v in protected["goals"].items()),
      readback_at=protected["at"], goals=protected["goals"],
      scope="Archived read-only status; this audit does not query or change current Goals.")

historical_receipt = obj(G + "TERMINAL_RECEIPT_001_REMOTE_READBACK.json")
check("historical terminal receipt enumerates 19 exact byte readbacks",
      historical_receipt["remote_all_bytes_equal"] is True
      and len(historical_receipt["files"]) == 19
      and all(e["exact"] is True for e in historical_receipt["files"]),
      historical_readback_at=historical_receipt["at"],
      historical_head=historical_receipt["head"],
      scope="The receipt itself was acquired and hashed now; its 19 referenced payload objects were not all fetched by this audit.")

failed_checks = [json.loads(line) for line in get(N + "mathematical_memory/failed_checks.jsonl").splitlines()]
review_code = get(N + "review_code/review_c157.py")
check("historical connector refusal and local persistence path are disclosed",
      b"MCP memory_init denied by never-approval policy; invoked local source implementation within workspace" in review_code
      and failed_checks[0]["record"]["status"] == "not_active_dependencies",
      review_code_executed=False,
      inference_of_authorization=False,
      scope="Historical record only. No inference that the alternate local call had permission; this audit neither reproduces nor endorses that route.")

remote_keys = {(r["remote_commit"], r["remote_path"]) for r in objects}
matched = [r for r in objects if r["matched_manifest"]]
manifest_remote_keys = {(r["remote_commit"], r["remote_path"]) for r in matched}
all_aliases = {name for r in matched for name in r["manifest_aliases_at_same_remote_object"]}
all_bytes = sum(r["bytes"] for r in objects)
repairs_path = ROOT / "evidence_materialization_repairs.json"
repairs = load(repairs_path) if repairs_path.exists() else []
record = {
    "schema": "c157-offline-evidence-bindings-v1",
    "status": "PASS_FOR_ACQUIRED_SCOPE_WITH_EXPLICIT_UNREAD_OBJECTS",
    "scope": "Offline evidence identity/binding audit only. No new native verification, live Goal query, GitHub mutation, or numerical node replay.",
    "manifest": {"commit": MAIN_COMMIT, "bytes": len(manifest_raw),
                 "sha256": sha(manifest_raw), "git_blob_sha1": gitsha(manifest_raw),
                 "logical_entry_count": len(manifest["files"]),
                 "self_hash_excluded": manifest["self_hash_excluded"]},
    "summary": {
        "fetch_file_attempts_in_saved_captures": attempt_count,
        "successful_nonempty_fetch_file_objects": len(objects) - 1,
        "fetch_file_empty_content_failures": len(failures),
        "successful_fetch_blob_recoveries": 1,
        "unique_remote_objects_content_acquired": len(remote_keys),
        "unique_remote_objects_matching_manifest": len(manifest_remote_keys),
        "manifest_self_object_separately_git_blob_verified": 1,
        "manifest_logical_aliases_represented_without_double_counting_objects": len(all_aliases),
        "distinct_content_sha256_values": len({r["sha256"] for r in objects}),
        "total_acquired_object_bytes": all_bytes,
        "frozen_packet_objects_independently_matched_here": len(packet_matched),
        "frozen_packet_manifest_total": len(packet["files"]),
        "native_evidence_map_objects_independently_matched_here": len(native_map_matched),
        "native_evidence_map_total": len(native_map["files"]),
        "binding_checks_passed": len(checks),
    },
    "objects": objects, "capture_input_bindings": input_bindings,
    "fetch_failures_and_recovery": failures,
    "local_materialization_repairs": repairs,
    "binding_checks": checks,
    "frozen_packet_objects_matched": packet_matched,
    "native_evidence_map_objects_matched": native_map_matched,
    "unread_or_unperformed": [
        "saved_prompt original object: hash metadata only; no LF/CRLF normalized equality checked",
        "Full private native CLI transcript and unacquired NATIVE_RUNTIME_IDENTITY body",
        "All 628 logical archive entries: only the acquired selection checked here",
        "All 131 frozen packet entries: only the acquired subset checked here; historical reviewer reported all 131",
        "All 19 objects named in historical terminal receipt: receipt body checked, payloads not all independently fetched",
        "Live Goal/old Goal status or mutations",
        "New native review or full numerical node replay",
    ],
}
out = ROOT / "C157_EVIDENCE_BINDINGS.json"
out.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"status": record["status"], "summary": record["summary"], "output": str(out)}, indent=2))
