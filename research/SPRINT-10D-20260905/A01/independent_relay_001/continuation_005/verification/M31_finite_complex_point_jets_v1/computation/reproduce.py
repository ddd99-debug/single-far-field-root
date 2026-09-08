"""Reproduce the two supplied finite algebra certificates without editing them.

The Python and expected-text blocks are copied byte for byte from prompt.md.
This extracts accompanying artifacts only; it does not segment or verify the proof.
"""

import hashlib
import json
from pathlib import Path
import subprocess
import sys


base = Path(__file__).resolve().parent
prompt = base.parent / "prompt.md"
prompt_bytes = prompt.read_bytes()
lines = prompt_bytes.splitlines(keepends=True)


def accompanying_block(filename, language):
    heading = ("# Complete accompanying file: " + filename).encode("utf-8")
    matches = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == heading]
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one accompanying-file heading: " + filename)
    start = matches[0] + 1
    while start < len(lines) and not lines[start].strip():
        start += 1
    if lines[start].rstrip(b"\r\n") != ("```" + language).encode("ascii"):
        raise RuntimeError("Unexpected opening fence for " + filename)
    end = start + 1
    while end < len(lines) and lines[end].rstrip(b"\r\n") != b"```":
        end += 1
    if end == len(lines):
        raise RuntimeError("Missing closing fence for " + filename)
    return b"".join(lines[start + 1:end])


def write_fresh(path, data):
    with path.open("xb") as stream:
        stream.write(data)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def normalize_newlines(data):
    return data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


expected_dir = base / "expected"
expected_dir.mkdir(exist_ok=False)
cases = [
    ("check_complex_algebra.py", "COMPLEX_ALGEBRA_OUTPUT.txt"),
    ("check_complex_green_amplitudes.py", "COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt"),
]
records = []
for program_name, output_name in cases:
    program = base / program_name
    program_bytes = accompanying_block(program_name, "python")
    write_fresh(program, program_bytes)
    expected_bytes = accompanying_block(output_name, "text")
    expected_path = expected_dir / output_name
    write_fresh(expected_path, expected_bytes)
    completed = subprocess.run(
        [sys.executable, str(program)],
        cwd=base,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    stdout_path = base / (program_name + ".stdout.txt")
    stderr_path = base / (program_name + ".stderr.txt")
    write_fresh(stdout_path, completed.stdout)
    write_fresh(stderr_path, completed.stderr)
    output_path = base / output_name
    actual = output_path.read_bytes() if output_path.exists() else None
    records.append({
        "program": program_name,
        "command": [sys.executable, str(program)],
        "exit_code": completed.returncode,
        "source_sha256": sha256(program_bytes),
        "copied_source_equals_prompt_block": program.read_bytes() == program_bytes,
        "stdout_path": stdout_path.name,
        "stdout_sha256": sha256(completed.stdout),
        "stderr_path": stderr_path.name,
        "stderr_sha256": sha256(completed.stderr),
        "stderr_bytes": len(completed.stderr),
        "generated_output": output_name,
        "generated_output_sha256": sha256(actual) if actual is not None else None,
        "expected_output": str(expected_path.relative_to(base)),
        "expected_output_sha256": sha256(expected_bytes),
        "generated_equals_expected_bytes": actual == expected_bytes,
        "generated_equals_expected_text_after_newline_normalization": (
            actual is not None and normalize_newlines(actual) == normalize_newlines(expected_bytes)
        ),
        "stdout_equals_expected_bytes": completed.stdout == expected_bytes,
        "stdout_equals_expected_text_after_newline_normalization": (
            normalize_newlines(completed.stdout) == normalize_newlines(expected_bytes)
        ),
    })

report = {
    "run_id": "20260908T175938Z_014e66aaa827",
    "interpreter": sys.executable,
    "python_version": sys.version,
    "prompt_path": str(prompt),
    "prompt_sha256": sha256(prompt_bytes),
    "source_copy_method": "Verbatim bytes inside each accompanying-file fenced block in preserved prompt.md",
    "comparisons": "Raw bytes and separately UTF-8 text with CRLF/CR normalized to LF",
    "cases": records,
    "limitations": [
        "These are finite exact algebraic consistency checks, not verification of the full theorem.",
        "Phase polynomial and involution checks cover M=2 through 8; all-M validity requires the written argument.",
        "Derivative-path checks cover 35 multiindices through total order four; all-order validity requires the induction.",
        "The orphan-variable check is the formal numerator identity and does not numerically sample actual phase fibers.",
        "Neither program verifies Ax, analytic continuation, surface regularization, synchronization, geometric dimension claims, or Sommerfeld asymptotics.",
    ],
}
write_fresh(base / "reproduction.json", (json.dumps(report, indent=2) + "\n").encode("utf-8"))
manifest = []
for path in sorted(base.rglob("*")):
    if path.is_file() and path.name != "CHECKSUMS.sha256":
        manifest.append(sha256(path.read_bytes()) + "  " + path.relative_to(base).as_posix())
write_fresh(base / "CHECKSUMS.sha256", ("\n".join(manifest) + "\n").encode("ascii"))
print(json.dumps(report, indent=2))
if any(case["exit_code"] != 0 or not case["generated_equals_expected_text_after_newline_normalization"] for case in records):
    raise SystemExit(1)
