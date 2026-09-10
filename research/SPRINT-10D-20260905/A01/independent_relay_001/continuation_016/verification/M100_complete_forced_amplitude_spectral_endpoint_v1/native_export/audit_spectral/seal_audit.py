"""Seal only this audit directory and list the exact source bytes inspected."""
from pathlib import Path
import hashlib, json
HERE=Path(__file__).resolve().parent
RUN=HERE.parent
paths=[
 "transport_v2/STATEMENT.md",
 "restored/spectral/STATEMENT.md",
 "restored/spectral/PROOF.md",
 "restored/spectral/ADVERSE_EXAMPLES.md",
 "restored/spectral/SOURCES_AND_SCOPE.md",
 "restored/spectral/sources/good_radii_STATEMENT.md",
 "restored/spectral/sources/good_radii_PROOF.md",
 "restored/spectral/sources/interface_STATEMENT.md",
 "restored/spectral/sources/interface_PROOF.md",
 "restored/dependencies/translation/STATEMENT.md",
 "restored/dependencies/translation/PROOF.md",
 "restored/dependencies/ROOT_MELLIN_ENDPOINT_PROOF.md",
 "restored/dependencies/good_radii/SOURCES_AND_SCOPE.md",
 "restored/actual_endpoint/comparison/NEGATIVE_AXIS_COUNTERTEST.md",
 "restored/actual_endpoint/comparison/COMPARISON.md",
 "restored/actual_endpoint/sources/kernel_STATEMENT.md",
 "restored/actual_endpoint/sources/kernel_PROOF.md",
 "restored/spectral/exact_checks.py",
 "restored/spectral/EXACT_CHECKS.json",
]
manifest=[]
for rel in paths:
 data=(RUN/rel).read_bytes()
 manifest.append({"path":rel,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
(HERE/"SOURCE_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
entries=[]
for item in sorted(HERE.rglob("*")):
 if item.is_file() and item.name!="CHECKSUMS.sha256":
  entries.append(hashlib.sha256(item.read_bytes()).hexdigest()+"  "+item.relative_to(HERE).as_posix())
(HERE/"CHECKSUMS.sha256").write_text("\n".join(entries)+"\n",encoding="utf-8")
for line in (HERE/"CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
 digest,rel=line.split("  ",1)
 assert hashlib.sha256((HERE/rel).read_bytes()).hexdigest()==digest
print(json.dumps({"source_files":len(manifest),"sealed_audit_files":len(entries),"checksums_rechecked":True}))

