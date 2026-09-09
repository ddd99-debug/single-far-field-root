"""Replay the finite certificate to fresh paths and retain exact execution evidence."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
import flint

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--prefix", default="CERTIFICATE_REPLAY")
args = parser.parse_args()
if Path(args.prefix).name != args.prefix:
    raise ValueError("Prefix must be a simple filename component")
paths = {key: base/(args.prefix+suffix) for key,suffix in
         (("result",".json"),("certificate",".certificate.json"),
          ("stdout",".stdout.txt"),("stderr",".stderr.txt"))}
if any(p.exists() for p in paths.values()):
    raise FileExistsError("Replay destinations already exist; choose a fresh --prefix")
source = base/"certify_complex_dipole.py"
original = base/"complex_dipole_certificate.json"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
old_sha = sha(original)
started = datetime.now(timezone.utc).isoformat()
tick = time.monotonic()
command = [sys.executable,str(source),"--output",str(paths["certificate"])]
process = subprocess.run(command,capture_output=True,timeout=120)
paths["stdout"].write_bytes(process.stdout)
paths["stderr"].write_bytes(process.stderr)
result = {
    "started_at_utc": started,
    "completed_at_utc": datetime.now(timezone.utc).isoformat(),
    "elapsed_seconds": time.monotonic()-tick,
    "command": command,
    "python_version": sys.version,
    "python_flint_version": flint.__version__,
    "pythonpath_is_set": bool(os.environ.get("PYTHONPATH")),
    "source_sha256": sha(source),
    "original_certificate_sha256": old_sha,
    "original_certificate_unchanged": sha(original)==old_sha,
    "process_exit_code": process.returncode,
    "stdout_sha256": sha(paths["stdout"]),
    "stderr_sha256": sha(paths["stderr"]),
    "fresh_certificate_sha256": sha(paths["certificate"]) if paths["certificate"].exists() else None,
    "exact_certificate_bytes_equal": (
        paths["certificate"].exists() and
        paths["certificate"].read_bytes()==original.read_bytes()),
}
result["status"] = "PASS" if (
    process.returncode==0 and result["original_certificate_unchanged"]
    and result["exact_certificate_bytes_equal"]
    and json.loads(paths["certificate"].read_text())["status"]=="PASS") else "FAIL"
paths["result"].write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
if result["status"] != "PASS":
    raise SystemExit(1)
