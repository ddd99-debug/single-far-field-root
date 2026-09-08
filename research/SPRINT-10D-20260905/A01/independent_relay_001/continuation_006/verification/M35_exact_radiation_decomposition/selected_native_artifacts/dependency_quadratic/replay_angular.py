"""Replay only the supplied executable code block; preserve byte bindings."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

out = Path(__file__).resolve().parent
prompt = out.parent / "prompt.md"
blob = prompt.read_bytes()
text = blob.decode("utf-8")
marker = "# Complete accompanying file: exact_angular_checks.py"
start = text.index("```python", text.index(marker)) + len("```python")
start = text.index("\n", start) + 1
end = text.index("```", start)
code = text[start:end]
source = out / "exact_angular_checks.py"
source.write_bytes(code.encode("utf-8"))
run = subprocess.run([sys.executable, str(source)], cwd=out,
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
(out / "angular.stdout.txt").write_bytes(run.stdout)
(out / "angular.stderr.txt").write_bytes(run.stderr)
metadata = {
    "role": "quadratic_dependencies", "RH_MODE": "AUDIT_RH",
    "command": [sys.executable, str(source)], "exit_code": run.returncode,
    "prompt_sha256": hashlib.sha256(blob).hexdigest(),
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "source_binding": "Verbatim UTF-8 contents of the supplied exact_angular_checks.py fenced code block, retaining original line endings.",
    "scope": "Finite exact rational transcription tests, not an all-degree proof or an infinite-tail certificate."
}
(out / "angular_replay.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
print(json.dumps(metadata, indent=2))
print(run.stdout.decode("utf-8"))
if run.stderr:
    print(run.stderr.decode("utf-8"), file=sys.stderr)
raise SystemExit(run.returncode)
