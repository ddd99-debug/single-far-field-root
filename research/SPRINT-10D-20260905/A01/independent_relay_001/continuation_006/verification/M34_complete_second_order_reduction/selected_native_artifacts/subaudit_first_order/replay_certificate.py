"""Execute the byte-bound input with the existing interpreter and save raw logs."""
from pathlib import Path
import datetime
import hashlib
import importlib.metadata
import json
import subprocess
import sys

out_dir = Path(__file__).resolve().parent
script = out_dir / "certify_complex_dipole.py"
destination = out_dir / "fresh_complex_dipole_certificate.json"
assert not destination.exists(), "Never overwrite replay certificates."
command = [sys.executable, str(script), "--output", str(destination)]
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
result = subprocess.run(command, cwd=out_dir, capture_output=True)
(out_dir / "certificate.stdout.log").write_bytes(result.stdout)
(out_dir / "certificate.stderr.log").write_bytes(result.stderr)
metadata = {
    "command": command,
    "started_utc": started,
    "finished_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "exit_code": result.returncode,
    "python_version": sys.version,
    "python_flint_version": importlib.metadata.version("python-flint"),
    "source_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
    "certificate_exists": destination.exists(),
    "fresh_certificate_sha256": hashlib.sha256(destination.read_bytes()).hexdigest() if destination.exists() else None,
}
(out_dir / "replay_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
print(json.dumps(metadata, indent=2))
print(result.stdout.decode("utf-8", errors="replace"))
if result.stderr:
    print(result.stderr.decode("utf-8", errors="replace"))
raise SystemExit(result.returncode)
