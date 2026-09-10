"""Whole-input assembly partition audit, with no execution of embedded code."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent
raw = (root / "prompt.md").read_bytes()
lf = raw.replace(b"\r\n", b"\n")
audit = json.loads((root / "source_binding_audit.json").read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
intervals = [(r["literal_packet_span"][0], r["literal_packet_span"][1], r["id"]) for r in audit["source_rows"]]
h = re.search(rb"(?m)^# Complete accompanying file: SOURCE_BINDINGS\.json\r\n\r\n```text\r\n", raw)
assert h is not None
end = raw.index(b"\r\n```\r\n", h.end())
intervals.append((h.end(), end, "SOURCE_BINDINGS.json"))
statement_start = raw.index(b". Statement: ") + len(b". Statement: ")
statement = (root / "source_binding_recovered_lf" / "S11_STATEMENT.md").read_bytes().replace(b"\n", b"\r\n")
assert raw[statement_start:statement_start+len(statement)] == statement
intervals.append((statement_start, statement_start+len(statement), "opening_statement_duplicate_S11"))
corollary = (root / "source_binding_recovered_lf" / "S25_PROOF.md").read_bytes().replace(b"\n", b"\r\n")
cstart = raw.index(corollary)
intervals.append((cstart, cstart+len(corollary), "statement_side_complete_corollary_duplicate_S25"))
intervals.sort()
parts = []
cursor = 0
for a, b, label in intervals:
    assert cursor <= a <= b <= len(raw)
    if cursor < a:
        parts.append({"kind":"framing_or_scope_text", "span":[cursor,a], "bytes":a-cursor, "sha256":sha(raw[cursor:a])})
    parts.append({"kind":"complete_supplied_source", "label":label, "span":[a,b], "bytes":b-a, "sha256":sha(raw[a:b])})
    cursor = b
if cursor < len(raw):
    parts.append({"kind":"framing_or_scope_text", "span":[cursor,len(raw)], "bytes":len(raw)-cursor, "sha256":sha(raw[cursor:])})
reconstructed = b"".join(raw[p["span"][0]:p["span"][1]] for p in parts)
assert reconstructed == raw
scope_title = b"# M103 complete finite-single-center multipole verification scope\n"
positions = [m.start() for m in re.finditer(re.escape(scope_title), lf)]
assert len(positions) == 2
first_scope_end = lf.index(b". Proof:\n")
first_scope = lf[positions[0]:first_scope_end].rstrip(b"\n")
second_scope = lf[positions[1]:].rstrip(b"\n")
assert first_scope == second_scope
report = {
    "run_id":"20260910T203748Z_2c3a9f90eb0a",
    "scope":"mechanical whole-prompt source/framing span coverage",
    "input_bytes":len(raw), "input_sha256":sha(raw),
    "partition":parts, "partition_is_disjoint_and_covers_every_input_byte":True,
    "concatenated_partition_byte_equal_to_input":True,
    "scope_boundary_occurrences":2,
    "initial_and_final_complete_scope_bodies_equal_after_lf_recovery":True,
    "scope_body_bytes_excluding_terminal_newlines":len(first_scope),
    "scope_body_sha256_excluding_terminal_newlines":sha(first_scope),
    "SOURCE_BINDINGS_literal_body_bytes":end-h.end(),
    "SOURCE_BINDINGS_literal_body_sha256":sha(raw[h.end():end]),
    "limitation":"No independent external assembly digest was supplied. These fresh hashes bind the available current-run input; framing equality alone does not authenticate historical original files."
}
with (root / "assembly_span_audit.json").open("x", encoding="utf8", newline="\n") as f:
    json.dump(report,f,indent=2)
    f.write("\n")
print(json.dumps({"span_count":len(parts),"complete_byte_coverage":True,"scope_bodies_equal":True,"source_bindings_bytes":end-h.end()},indent=2))
