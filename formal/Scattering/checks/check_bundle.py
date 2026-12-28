"""Validate the scattering source tree and recorded checks with Python's standard library."""
from pathlib import Path
import hashlib
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
project = root
if sys.flags.optimize:
    raise RuntimeError("Run with Python assertions enabled")
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

manifest = root / "SHA256SUMS"
seen = set()
for record in manifest.read_text(encoding="utf-8").splitlines():
    digest, rel = record.split("  ", 1)
    path = (root / rel).resolve()
    assert path.is_relative_to(root) and path not in seen, rel
    assert path.is_file() and sha(path) == digest, rel
    seen.add(path)
bindings = json.loads((root / "checks/rebuilt.json").read_bytes())
for rel, digest in bindings.items():
    assert project / rel in seen and sha(project / rel) == digest, rel
modules = {"SFF." + p.stem: p for p in (project / "SFF").glob("*.lean")}
modules["SFF"] = project / "SFF.lean"
visited = set()
def visit(name):
    if name in visited:
        return
    visited.add(name)
    source = modules[name].read_text(encoding="utf-8")
    for m in re.findall(r"^import (SFF[.]\w+)", source, re.M):
        visit(m)
visit("SFF")
assert visited == set(modules)
log = (root / "checks/kernel.log").read_text(encoding="utf-8")
assert visited == {x.split()[1] for x in log.splitlines() if x.startswith("replaying ")}
for name in ["lake", "stage"]:
    assert "Build completed successfully" in (root / f"checks/{name}.log").read_text(encoding="utf-8")
orig = json.loads((root / "checks/binding.json").read_bytes())
for rel, digest in orig["definitions"].items():
    assert sha(project / rel) == digest, rel
assert "OPEN. No declaration" in (root / "checks/release-check.log").read_text(encoding="utf-8")
assert "PASS: scanned 4995 declarations in 288 SFF modules" in (root/"checks/axioms.log").read_text(encoding="utf-8")
assert "PASS" in (root/"checks/Fresh.log").read_text(encoding="utf-8")
trace = (root/"checks/illumination.log").read_text(encoding="utf-8")
assert "PASS isolated illumination build and kernel replay." in trace
assert "OPEN. No declaration" in trace and trace.count("error:")==1
assert "Checked 5047 project declarations. The annular continuation positive control passed." in trace
extra=["SourceOrders","DirectionalPDE","JetEquation","JetChart","AxialFields","ArrayCorrections","WallCorrection","ResonantRepair","WallFamily"]
ot=(root/"checks/combined.log").read_text(encoding="utf-8")
assert "PASS independent source and wall kernel replay." in ot
assert "OPEN. No declaration" in ot and ot.count("error:")==1 and "warning:" not in ot
assert "Checked 5140 project declarations. The annular continuation positive control passed." in ot
for name in extra+["InspectCombined"]:
    path=root/"checks"/(name+".lean")
    assert hashlib.sha256(path.read_bytes()).hexdigest()+" "+path.name in ot
    if name in extra: assert "replaying "+name in ot
beams = list((root/"illumination").glob("*.lean"))
assert len(beams)==6
for file in beams:
    assert file in seen and sha(file)+" "+file.name in trace
    if file.stem!="Inspect": assert "replaying "+file.stem in trace
print(f"Integrity OK. {len(seen)} entries, {len(visited)-1} SFF modules, 5 illumination modules and 9 source and wall modules.")
print("Theorem 1.1 remains OPEN. Integrity checks cover files and build records.")
