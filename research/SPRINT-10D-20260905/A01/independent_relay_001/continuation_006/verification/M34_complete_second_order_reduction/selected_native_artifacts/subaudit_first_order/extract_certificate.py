"""Extract only the supplied Python source fence; do not split the proof."""
from pathlib import Path
import hashlib
import json

run_dir = Path(__file__).resolve().parent.parent
out_dir = Path(__file__).resolve().parent
packet = run_dir / "prompt.md"
packet_bytes = packet.read_bytes()
marker = b"# Complete accompanying file: certify_complex_dipole.py"
assert packet_bytes.count(marker) == 1
start = packet_bytes.index(marker)
fence = packet_bytes.index(b"```python", start)
source_start = packet_bytes.index(b"\n", fence) + 1
source_end = packet_bytes.index(b"```", source_start)
source = packet_bytes[source_start:source_end]
target = out_dir / "certify_complex_dipole.py"
assert not target.exists(), "Preserve existing source on replay."
target.write_bytes(source)
binding = {
    "run_id": "20260908T190409Z_869843d98142",
    "RH_MODE": "AUDIT_RH",
    "allowed_history": "current supplied prompt and required skills only",
    "packet_path": str(packet),
    "packet_sha256": hashlib.sha256(packet_bytes).hexdigest(),
    "source_marker": marker.decode(),
    "source_start_byte": source_start,
    "source_end_byte_exclusive": source_end,
    "source_start_line": packet_bytes[:source_start].count(b"\n") + 1,
    "source_end_line": packet_bytes[:source_end].count(b"\n"),
    "source_sha256": hashlib.sha256(source).hexdigest(),
    "source_bytes": len(source),
    "source_binding": "byte-exact contents of the uniquely named Python fence",
}
(out_dir / "source_binding.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8")
print(json.dumps(binding, indent=2))
