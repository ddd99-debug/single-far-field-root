"""Create-exclusive byte seal; no mathematical execution or source mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent
assert OUT.name == "boundary_finite_order"
RELAY = OUT.parent.parent

def meta(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def write(name, raw):
    with (OUT / name).open("xb") as stream:
        stream.write(raw)

specs = [
    ("kenig_zhao.pdf", 662839, "8e3fd8f76444dafa32d6e26275a75738b3d711ebca57d89a67ecc373164d38f4", "PDF hash only; text used for mathematical reading"),
    ("kenig_zhao.txt", 300776, "bbb1d1afec3120f9bef225c95628777c5d16e841676592c44730e8a880cd9bfd", "Complete Section 3 proof read; exact additional reading in SOURCES_AND_SCOPE.md"),
    ("cao_diao_liu_zou_3d.pdf", 801315, "c3c3ba51828f7dd02ea17a2766c79da1ae2205aef01201b1c0c368660ba1158f", "Context hash only; not a proof dependency"),
    ("cao_diao_liu_zou_3d.txt", 118681, "5195f9168c2ea7d880e9398b15d507ddb1ad156c7d0b982f33b0e7ff8c5ac47c", "Not mathematically read or used"),
    ("DOWNLOAD_RECEIPTS.json", 800, "fb8e00dc333235e1ebfb6d83975843add452e2465e844d6a1671c2108810baaa", "Read in full; original PDF-download and failed fitz-import facts preserved")]
rows = []
for name, size, digest, scope in specs:
    source = RELAY / ".runtime/c016_sources" / name
    actual = meta(source)
    assert actual == {"bytes": size, "sha256": digest}, name
    rows.append({"source_relative_to_relay": source.relative_to(RELAY).as_posix(), **actual, "read_scope": scope})
write("SOURCE_BINDINGS.json", (json.dumps({"format": "c016-boundary-source-read-scope-v1", "sources": rows}, indent=2) + "\n").encode("utf-8"))
files = []
for path in sorted(OUT.iterdir(), key=lambda p: p.name):
    assert path.is_file(), path
    raw = path.read_bytes()
    raw.decode("utf-8", errors="strict")
    assert len(raw) <= 524288
    files.append({"path": path.name, **meta(path)})
manifest = {"format": "c016-boundary-finite-order-seal-v1", "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "files": files, "scope": "Original local PDE proof and exact source-read provenance; no third-party full text export"}
write("MANIFEST.json", (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
checks = files + [{"path": "MANIFEST.json", **meta(OUT / "MANIFEST.json")}]
write("CHECKSUMS.sha256", "".join(f"{r['sha256']}  {r['path']}\n" for r in checks).encode("ascii"))
for row in files:
    assert meta(OUT / row["path"]) == {k: row[k] for k in ("bytes", "sha256")}
print(json.dumps({"bound_files": len(files), "manifest": meta(OUT / "MANIFEST.json"),
    "statement": meta(OUT / "STATEMENT.md"), "proof": meta(OUT / "PROOF.md"),
    "checksums": meta(OUT / "CHECKSUMS.sha256")}, indent=2))
