"""Verifier-owned launcher; the candidate files are executed unchanged."""
from pathlib import Path
import datetime, hashlib, json, os, platform, subprocess, sys, time
import numpy

root = Path(__file__).resolve().parent
meta = {
    "run_id": "20260910T104903Z_e0e64698a77c",
    "RH_MODE": "AUDIT_RH",
    "allowed_history": "User-supplied proof packet and fresh verifier work only",
    "source_origin": "Manually transcribed from complete code blocks in current user message; no author files opened",
    "requested_model": "gpt-6-astra",
    "requested_reasoning_effort": "ultra",
    "effective_backend": "unverified",
    "python_executable": sys.executable,
    "python_version": sys.version,
    "numpy_version": numpy.__version__,
    "platform": platform.platform(),
    "cwd": str(root),
    "OPENBLAS_NUM_THREADS_before_child": os.environ.get("OPENBLAS_NUM_THREADS"),
    "no_install_or_upgrade": True,
    "source_sha256": {p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in ("certify.py", "dyadic_interval.py", "check_exported_assertions.py")},
    "runs": [],
}
(root/"execution_provenance.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
for script, log in (("certify.py", "certificate_output.txt"), ("check_exported_assertions.py", "check_exported_assertions_output.txt")):
    start = time.time()
    record = {"command": [sys.executable, "-u", script], "start_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "stdout_stderr": log}
    with (root/log).open("wb") as stream:
        completed = subprocess.run(record["command"], cwd=root, stdout=stream, stderr=subprocess.STDOUT)
    record.update(exit_code=completed.returncode, elapsed_seconds=time.time()-start, end_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    meta["runs"].append(record)
    (root/"execution_provenance.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(record), flush=True)
    if completed.returncode:
        sys.exit(completed.returncode)
