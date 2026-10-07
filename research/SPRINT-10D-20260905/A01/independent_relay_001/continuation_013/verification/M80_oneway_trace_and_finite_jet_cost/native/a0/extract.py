from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
prompt = (ROOT / "prompt.md").read_text(encoding="utf-8")
heading = "# Complete accompanying file: check_exact_algebra.py"
start = prompt.index(heading)
match = re.search(r"```python\r?\n(.*?)\r?\n```", prompt[start:], re.S)
if match is None:
    raise RuntimeError("The explicitly named auxiliary code block was not found")
code = match.group(1) + "\n"
aux = ROOT / "arithmetic_rerun"
aux.mkdir(exist_ok=True)
source = aux / "check_exact_algebra.py"
source.write_text(code, encoding="utf-8", newline="\n")
digest = hashlib.sha256(source.read_bytes()).hexdigest()
expected = "0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47"
if digest != expected:
    raise AssertionError(("supplied auxiliary code hash mismatch", digest, expected))
proc = subprocess.run([sys.executable, str(source)], capture_output=True, text=True, encoding="utf-8", check=False)
(aux / "EXACT_ALGEBRA.stdout.log").write_text(proc.stdout, encoding="utf-8", newline="\n")
(aux / "EXACT_ALGEBRA.stderr.log").write_text(proc.stderr, encoding="utf-8", newline="\n")
if proc.returncode != 0:
    raise RuntimeError(("auxiliary arithmetic failed", proc.returncode, proc.stderr))
actual = json.loads(proc.stdout)
outhead = "# Complete accompanying file: EXACT_ALGEBRA.json"
outstart = prompt.index(outhead)
outmatch = re.search(r"```text\r?\n(.*?)\r?\n```", prompt[outstart:], re.S)
expected_result = json.loads(outmatch.group(1))
assert actual["checks"] == expected_result["checks"]
assert actual["check_count"] == 16 and actual["all_equal"]
report = {
    "source": "Exact auxiliary code block from current run prompt.md; no mathematical proof splitting",
    "supplied_code_sha256": expected,
    "executed_code_sha256": digest,
    "all_16_check_records_match_supplied": actual["checks"] == expected_result["checks"],
    "return_code": proc.returncode,
    "python_executable": sys.executable,
    "scope": "Exact rational arithmetic only; analytic verification is separate",
}
(aux / "RERUN_COMPARISON.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))

