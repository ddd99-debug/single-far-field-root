"""Describe exact output-format differences without changing run artifacts."""

import hashlib
import json
from pathlib import Path


base = Path(__file__).resolve().parent
records = []
for filename in ["COMPLEX_ALGEBRA_OUTPUT.txt", "COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt"]:
    actual_bytes = (base / filename).read_bytes()
    expected_bytes = (base / "expected" / filename).read_bytes()
    actual = actual_bytes.decode("utf-8").replace("\r\n", "\n")
    expected = expected_bytes.decode("utf-8").replace("\r\n", "\n")
    records.append({
        "filename": filename,
        "actual_bytes": len(actual_bytes),
        "expected_bytes": len(expected_bytes),
        "actual_crlf_count": actual_bytes.count(b"\r\n"),
        "expected_crlf_count": expected_bytes.count(b"\r\n"),
        "actual_lf_count": actual_bytes.count(b"\n"),
        "expected_lf_count": expected_bytes.count(b"\n"),
        "actual_terminal_lf_count_after_normalization": len(actual) - len(actual.rstrip("\n")),
        "expected_terminal_lf_count_after_normalization": len(expected) - len(expected.rstrip("\n")),
        "expected_is_actual_plus_one_lf_after_normalization": expected == actual + "\n",
        "all_output_lines_match_after_removing_terminal_empty_lines": actual.rstrip("\n") == expected.rstrip("\n"),
        "raw_bytes_match": actual_bytes == expected_bytes,
        "normalized_text_matches": actual == expected,
        "description": "Generated output uses Windows CRLF and has one terminal newline. The quoted block uses LF and has an additional terminal blank line. All nonempty output lines agree exactly.",
    })
report = {
    "cases": records,
    "interpretation": "Both programs exited zero with empty stderr. Exact quoted-output equality fails only for line-ending convention and the extra terminal blank line in each supplied text block; no assertion or output-line-content discrepancy was found.",
    "initial_driver_exit_code": 1,
    "initial_driver_exit_reason": "The reproduction driver intentionally rejects an exact text mismatch; this exit code is distinct from the two certificate program exit codes, which were both zero.",
}
data = (json.dumps(report, indent=2) + "\n").encode("utf-8")
with (base / "comparison_details.json").open("xb") as stream:
    stream.write(data)
manifest = []
for path in sorted(base.rglob("*")):
    if path.is_file() and path.name != "CHECKSUMS_FINAL.sha256":
        manifest.append(hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(base).as_posix())
with (base / "CHECKSUMS_FINAL.sha256").open("xb") as stream:
    stream.write(("\n".join(manifest) + "\n").encode("ascii"))
print(json.dumps(report, indent=2))
if not all(record["expected_is_actual_plus_one_lf_after_normalization"] for record in records):
    raise SystemExit(1)
