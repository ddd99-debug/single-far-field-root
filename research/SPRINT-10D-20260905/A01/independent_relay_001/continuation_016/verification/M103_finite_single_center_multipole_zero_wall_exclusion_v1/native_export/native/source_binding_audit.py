"""Read-only audit of current-run literal packet. Never executes embedded source code."""
from pathlib import Path
import ast
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
PROMPT = ROOT / "prompt.md"
raw = PROMPT.read_bytes()
text = raw.replace(b"\r\n", b"\n")
sha = lambda b: hashlib.sha256(b).hexdigest()
info = lambda b: {"bytes": len(b), "sha256": sha(b)}

headers = list(re.finditer(rb"(?m)^# Complete accompanying file: ([^\n]+)\n\n```(?:text|python)\n", text))
blocks = {}
for h in headers:
    end = text.index(b"\n```\n", h.end())
    blocks[h.group(1).decode()] = {"start": h.end(), "body_until_closing_fence": text[h.end():end]}
binding_block = blocks["SOURCE_BINDINGS.json"]
bindings = json.loads(binding_block["body_until_closing_fence"])
first_start = text.index(b". Proof:\n") + len(b". Proof:\n")
sources = {}
rows = []
failures = []
for row in bindings["files"]:
    sid = row["id"]
    if sid == "S06":
        start = first_start
        container_end = headers[0].start()
    else:
        block = blocks[Path(row["snapshot_relative"]).name]
        start = block["start"]
        container_end = start + len(block["body_until_closing_fence"])
    n = row["bytes"]
    candidate = text[start:start+n]
    remainder = text[start+n:container_end]
    start_raw = start + text[:start].count(b"\n")
    end_raw = start + n + text[:start+n].count(b"\n")
    literal = raw[start_raw:end_raw]
    good = info(candidate) == {k: row[k] for k in ("bytes", "sha256")}
    sources[sid] = candidate
    result = {
        "id": sid, "logical_path": row["logical_path"],
        "claimed": {k: row[k] for k in ("bytes", "sha256")},
        "normalized_packet_span": [start, start+n],
        "literal_packet_span": [start_raw, end_raw],
        "literal": info(literal), "lf_recovered": info(candidate),
        "matches_after_explicit_crlf_to_lf": good,
        "literal_bytes_match": literal == candidate,
        "source_ends_with_lf": candidate.endswith(b"\n"),
        "remaining_container_bytes": repr(remainder),
        "remaining_container_is_whitespace": not remainder.strip(),
    }
    rows.append(result)
    if not good or remainder.strip():
        failures.append({"location": sid, "issue": "Source digest/length or attachment framing does not match."})

author = {Path(r["logical_path"]).name:r["id"] for r in bindings["files"] if r["logical_path"].startswith("author/")}
independent = {r["logical_path"][len("independent/"):]:r["id"] for r in bindings["files"] if r["logical_path"].startswith("independent/")}
checks = []
def check(name, condition, detail=None):
    item = {"name": name, "passed": bool(condition)}
    if detail is not None:
        item["detail"] = detail
    checks.append(item)
    if not condition:
        failures.append({"location": name, "issue": str(detail or "Failed mechanical consistency check")})

parsed = {}
for sid in ("S04", "S07", "S14", "S17", "S19", "S21"):
    parsed[sid] = json.loads(sources[sid])
    check(sid + " JSON parses", True, {"top_level_fields": list(parsed[sid])})
for sid in ("S09", "S20"):
    tree = ast.parse(sources[sid].decode(), filename=sid)
    calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            calls.append(ast.unparse(node.func))
    check(sid + " Python AST parses without execution", True, {"call_targets": sorted(set(calls))})

for checksum_id, namespace in (("S02", author), ("S13", independent)):
    for line in sources[checksum_id].decode().splitlines():
        if not line.strip():
            continue
        digest, path = line.split("  ", 1)
        target = namespace[path]
        check(checksum_id + " checksum " + path, sha(sources[target]) == digest,
              {"source_id": target, "advertised": digest, "fresh_lf_recovered": sha(sources[target])})

for mid, namespace, path_key in (("S04", author, "path"), ("S14", independent, "relative_path")):
    for r in parsed[mid]["files"]:
        target = namespace[r[path_key]]
        check(mid + " manifest " + r[path_key], info(sources[target]) == {k:r[k] for k in ("bytes", "sha256")}, {"source_id": target})

for r in parsed["S07"]["files"]:
    target = author[r["path"]]
    check("S07 readback " + r["path"], info(sources[target]) == {k:r[k] for k in ("bytes", "sha256")}, {"source_id": target})
check("S07 checksummed_files", parsed["S07"]["checksummed_files"] == len(parsed["S07"]["files"]))
check("S07 checksums_sha256", parsed["S07"]["checksums_sha256"] == sha(sources["S02"]))
check("S04 original_problem_exact_binding", parsed["S04"]["original_problem_exact_binding"] == info(sources["S05"]))

for r in parsed["S17"]["math_files"]:
    basename = r["path"].replace("\\", "/").split("/")[-1]
    target = independent[basename]
    check("S17 readback " + basename, info(sources[target]) == {k:r[k] for k in ("bytes", "sha256")}, {"source_id": target})
check("S17 complete_source_count", parsed["S17"]["complete_source_count"] == len(parsed["S21"]["sources"]))
for key, sid in (("manifest_sha256", "S14"), ("checksums_sha256", "S13"), ("readback_sha256", "S17"), ("source_receipt_sha256", "S21")):
    check("S19 " + key, parsed["S19"][key] == sha(sources[sid]), {"source_id": sid})
check("S19 manifest_file_count", parsed["S19"]["manifest_file_count"] == len(parsed["S14"]["files"]))
for r in parsed["S21"]["sources"]:
    aid = author[r["name"]]
    iid = independent["sources/" + r["name"]]
    check("S21 source receipt " + r["name"], info(sources[aid]) == {k:r[k] for k in ("bytes", "sha256")})
    check("S21 duplicate source " + r["name"], sources[aid] == sources[iid], {"source_ids": [aid, iid]})

check("SOURCE_BINDINGS exact source ID coverage", sorted(sources) == [f"S{i:02}" for i in range(1,26)])
check("SOURCE_BINDINGS attachment ordering", [h.group(1).decode().split("_",1)[0] for h in headers[:-1]] == bindings["complete_attachment_source_order"])
check("SOURCE_BINDINGS original_proof_first", bindings["original_proof_first"] == {"path":"PROOF.md", "source_id":"S06", **info(sources["S06"])})
check("SOURCE_BINDINGS snapshot naming", all(Path(r["snapshot_relative"]).name.startswith(r["id"]+"_") for r in bindings["files"]))
check("S06 and S23 original proof exact equality", sources["S06"] == sources["S23"])
statement_start = text.index(b". Statement: ") + len(b". Statement: ")
check("S11 original statement matches opening span", text[statement_start:statement_start+len(sources["S11"])] == sources["S11"])
corollary_heading = sources["S25"].split(b"\n",1)[0]
corollary_start = text.index(corollary_heading)
check("S25 root corollary matches statement-side complete corollary", text[corollary_start:corollary_start+len(sources["S25"])] == sources["S25"])

source_dir = ROOT / "source_binding_recovered_lf"
source_dir.mkdir(exist_ok=False)
for row in bindings["files"]:
    p = source_dir / Path(row["snapshot_relative"]).name
    with p.open("xb") as out:
        out.write(sources[row["id"]])
with (source_dir / "SOURCE_BINDINGS.json").open("xb") as out:
    out.write(binding_block["body_until_closing_fence"])

report = {
    "run_id": "20260910T203748Z_2c3a9f90eb0a", "RH_MODE": "AUDIT_RH",
    "role": "bounded mechanical provenance audit; no mathematical verdict",
    "visibility": "current-run prompt.md and its embedded selected sources only",
    "input_file": str(PROMPT), "input": info(raw),
    "input_crlf_count": raw.count(b"\r\n"), "input_lf_count": raw.count(b"\n"),
    "input_utf8_without_bom": not raw.startswith(b"\xef\xbb\xbf") and raw.decode("utf8").encode("utf8") == raw,
    "normalization": "Explicit CRLF to LF, recorded separately from literal packet bytes; no original source file accessed or modified.",
    "normalized_input": info(text), "source_rows": rows, "checks": checks,
    "consistency_failures": failures,
    "literal_transport_qualification": "The available prompt.md uses CRLF. Its literal embedded spans are not byte-identical to the advertised LF originals. Every source is separately checked after the explicit reversible-on-this-input CRLF-to-LF transformation; the report does not claim original-file comparisons outside this workspace.",
    "historical_assertions_not_freshly_verified": [
        "Historical creation times, tool receipt IDs, source-root paths, actual earlier reads, no-network/no-model/no-Git/no-numerical-run declarations, and previous authors' no-gap opinions are retained self-attestations.",
        "An internally consistent checksum/receipt binds the supplied text; it does not prove the described past actions occurred or establish mathematical validity.",
        "Embedded source seal.py files were AST parsed and inspected, never executed."
    ],
    "freshly_verified": ["current input bytes and line endings", "25 complete source spans under explicit LF recovery", "embedded checksum/manifest/readback/receipt/seal cross-consistency", "all duplicate sources and complete corollary identity", "both embedded Python programs parse as Python source"],
}
report["all_lf_recovered_source_bindings_match"] = all(r["matches_after_explicit_crlf_to_lf"] for r in rows)
report["all_internal_consistency_checks_pass"] = not failures
with (ROOT / "source_binding_audit.json").open("x", encoding="utf8", newline="\n") as out:
    json.dump(report, out, indent=2, ensure_ascii=False)
    out.write("\n")
print(json.dumps({"input": report["input"], "crlf": report["input_crlf_count"], "source_count":len(rows), "all_source_bindings_match_after_lf_recovery":report["all_lf_recovered_source_bindings_match"], "check_count":len(checks), "failures":failures, "output":str(ROOT / "source_binding_audit.json")}, indent=2))
