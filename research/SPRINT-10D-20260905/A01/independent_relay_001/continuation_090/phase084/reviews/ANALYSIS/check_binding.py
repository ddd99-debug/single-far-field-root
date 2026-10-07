from pathlib import Path
import hashlib, json, difflib

root = Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c018_native_lead_001/generation")
stage = root / "staged_continuation/continuation_090"
out = stage / "reviews/ANALYSIS"
assert out.resolve().is_relative_to(root.resolve())
expected = {
    "SUBMITTED_STATEMENT_REQ1.md": "61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b",
    "SUBMITTED_PROOF_REQ1.md": "370820706f64120db57fd75afd6ae13ad6edd7b76d45b66e8b87fce8c9abe3e1",
}
records = {}
for name in list(expected) + ["INPUT_BINDING_REQ1.json", "req1.json"]:
    raw = (stage / name).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    records[name] = {"bytes": len(raw), "sha256": sha}
    if name in expected:
        records[name]["expected_matches"] = sha == expected[name]
        assert sha == expected[name], name
diffs = []
for old, new in [("DRAFT_STATEMENT_V1.md", "SUBMITTED_STATEMENT_REQ1.md"), ("DRAFT_PROOF_V1.md", "SUBMITTED_PROOF_REQ1.md")]:
    diffs.extend(difflib.unified_diff(
        (stage / old).read_text(encoding="utf-8-sig").splitlines(keepends=True),
        (stage / new).read_text(encoding="utf-8-sig").splitlines(keepends=True),
        fromfile=old, tofile=new))
(out / "V1_TO_REQ1.diff").write_text("".join(diffs), encoding="utf-8")
payload = json.loads((stage / "req1.json").read_text(encoding="utf-8-sig"))
records["request_keys"] = list(payload)
for key, filename in [("statement", "SUBMITTED_STATEMENT_REQ1.md"), ("proof", "SUBMITTED_PROOF_REQ1.md")]:
    if isinstance(payload.get(key), str):
        expected_text = (stage / filename).read_text(encoding="utf-8-sig")
        records["request_" + key + "_matches"] = payload[key].replace("\r\n", "\n") == expected_text.replace("\r\n", "\n")
        assert records["request_" + key + "_matches"], key
(out / "FINAL_BINDING_CHECK.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
print(json.dumps(records, indent=2))

