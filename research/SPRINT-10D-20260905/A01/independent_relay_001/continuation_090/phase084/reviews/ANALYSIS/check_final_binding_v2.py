from pathlib import Path
import hashlib, json, difflib

root = Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c018_native_lead_001/generation")
stage = root / "staged_continuation/continuation_090"
out = stage / "reviews/ANALYSIS"
assert out.resolve().is_relative_to(root.resolve())
expected = {
    "SUBMITTED_STATEMENT_REQ1.md": "61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b",
    "SUBMITTED_PROOF_REQ1.md": "558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db",
    "req1.json": "fa23d4c8391c5f0e27354c393d9ca242912d43adb08f7d577ed7735bba889924",
}
records = {}
for name in list(expected) + ["INPUT_BINDING_REQ1.json"]:
    raw = (stage / name).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    records[name] = {"bytes": len(raw), "sha256": sha}
    if name in expected:
        records[name]["expected_matches"] = sha == expected[name]
        assert sha == expected[name], name
old = (stage / "prepared_versions/v1/SUBMITTED_PROOF_REQ1.md").read_text(encoding="utf-8-sig")
new = (stage / "SUBMITTED_PROOF_REQ1.md").read_text(encoding="utf-8-sig")
records["only_change"] = "∇_Γv=Wτ -> ∇_Γv=(D_Γν)τ"
records["exact_single_substitution_matches"] = old.replace("∇_Γv=Wτ", "∇_Γv=(D_Γν)τ", 1) == new
assert records["exact_single_substitution_matches"]
delta = "".join(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True),
    fromfile="prepared_versions/v1/SUBMITTED_PROOF_REQ1.md", tofile="SUBMITTED_PROOF_REQ1.md"))
(out / "FINAL_SYMBOL_DELTA.diff").write_text(delta, encoding="utf-8")
payload = json.loads((stage / "req1.json").read_text(encoding="utf-8-sig"))
for key, filename in [("statement", "SUBMITTED_STATEMENT_REQ1.md"), ("proof", "SUBMITTED_PROOF_REQ1.md")]:
    expected_text = (stage / filename).read_text(encoding="utf-8-sig")
    records["request_" + key + "_matches"] = payload[key].replace("\r\n", "\n") == expected_text.replace("\r\n", "\n")
    assert records["request_" + key + "_matches"], key
(out / "FINAL_REBOUND_BINDING.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
print(json.dumps(records, indent=2))
print(delta)

