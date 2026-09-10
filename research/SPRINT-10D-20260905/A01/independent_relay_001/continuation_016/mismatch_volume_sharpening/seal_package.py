"""Create-exclusive byte manifest for this candidate directory only."""
from pathlib import Path
import ast, hashlib, json, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
assert not (HERE / "MANIFEST.json").exists()
assert not (HERE / "CHECKSUMS.sha256").exists()
rows = []
for p in sorted(HERE.iterdir()):
    assert p.is_file(), p
    raw = p.read_bytes()
    text = raw.decode("utf-8")
    assert len(raw) < 524288, p
    if p.suffix == ".json":
        json.loads(text)
    elif p.suffix == ".py":
        ast.parse(text)
    rows.append({"path": p.name, "bytes": len(raw),
                 "sha256": hashlib.sha256(raw).hexdigest()})
binding = json.loads((HERE / "INPUT_BINDING.json").read_bytes())
for row in binding["sources"]:
    raw = (HERE / row["snapshot"]).read_bytes()
    assert len(raw) == row["snapshot_bytes"]
    assert hashlib.sha256(raw).hexdigest() == row["snapshot_sha256"]
for p in HERE.glob("PRIMARY_READ_*.json"):
    meta = json.loads(p.read_bytes())
    assert meta["pdf_sha256"] == "b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00"
    assert meta["pdf_bytes"] == 11395291
    assert meta["full_pdf_read_claimed"] is False
    assert meta["full_third_party_pdf_or_text_saved"] is False
manifest = {"format": "c016-mismatch-volume-candidate-manifest-v1",
            "files": rows, "self_excluded": True,
            "checksum_file_excluded_from_manifest": True,
            "candidate_requires_fresh_verification": True,
            "original_problem": "UNRESOLVED"}
raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
with (HERE / "MANIFEST.json").open("xb") as f:
    f.write(raw)
checksum_rows = rows + [{"path": "MANIFEST.json", "bytes": len(raw),
                        "sha256": hashlib.sha256(raw).hexdigest()}]
checksums = "".join(x["sha256"] + "  " + x["path"] + "\n"
                    for x in sorted(checksum_rows, key=lambda x: x["path"]))
with (HERE / "CHECKSUMS.sha256").open("xb") as f:
    f.write(checksums.encode())
for x in checksum_rows:
    data = (HERE / x["path"]).read_bytes()
    assert len(data) == x["bytes"]
    assert hashlib.sha256(data).hexdigest() == x["sha256"]
for name in ("STATEMENT.md", "PROOF.md", "SOURCES_AND_SCOPE.md",
             "MANIFEST.json", "CHECKSUMS.sha256"):
    data = (HERE / name).read_bytes()
    print(json.dumps({"path": str(HERE / name), "bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest()}))
print(json.dumps({"data_files_bound": len(rows),
                  "checksum_rows_verified": len(checksum_rows),
                  "total_files": len(checksum_rows) + 1,
                  "mathematical_solver_run": False}))
