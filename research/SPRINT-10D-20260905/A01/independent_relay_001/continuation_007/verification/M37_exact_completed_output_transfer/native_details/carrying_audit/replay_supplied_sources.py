"""Copy only the two supplied executable code blocks and replay them unchanged.

Mathematical text is read manually; this helper does not segment a proof.
"""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys

out = Path(__file__).resolve().parent
packet = out.parent / "prompt.md"
data = packet.read_bytes()
manifest = {"packet": str(packet), "packet_sha256": hashlib.sha256(data).hexdigest(),
            "interpreter": sys.executable, "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "sources": [], "replays": []}
for name in ("exact_angular_checks.py", "certify_complex_dipole.py"):
    heading = ("# Complete accompanying file: " + name).encode()
    hpos = data.index(heading)
    open_pos = data.index(b"```python", hpos)
    start = data.index(b"\n", open_pos) + 1
    end = data.index(b"```", start)
    source = data[start:end]
    destination = out / name
    if destination.exists():
        raise FileExistsError(destination)
    destination.write_bytes(source)
    manifest["sources"].append({"file": name, "sha256": hashlib.sha256(source).hexdigest(),
        "packet_byte_start": start, "packet_byte_end_exclusive": end,
        "packet_first_line": data[:start].count(b"\n")+1,
        "packet_last_line": data[:end].count(b"\n"),
        "source_copy": "exact raw bytes between supplied Python fences"})
    command = [sys.executable, "-X", "utf8", str(destination)]
    if name == "certify_complex_dipole.py":
        command += ["--output", str(out / "complex_dipole_certificate.fresh.json")]
    completed = subprocess.run(command, cwd=out, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    (out / (name + ".stdout.log")).write_bytes(completed.stdout)
    (out / (name + ".stderr.log")).write_bytes(completed.stderr)
    manifest["replays"].append({"source": name, "command": command, "returncode": completed.returncode,
        "stdout": name + ".stdout.log", "stderr": name + ".stderr.log"})
manifest["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(out / "SOURCE_BINDINGS_AND_REPLAY.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(json.dumps(manifest, indent=2))
if any(x["returncode"] for x in manifest["replays"]):
    raise SystemExit(1)
