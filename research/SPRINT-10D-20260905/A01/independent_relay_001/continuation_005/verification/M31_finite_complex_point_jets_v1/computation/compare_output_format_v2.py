"""Correct the initial comparison narrative using directly measured raw bytes."""

import hashlib
import json
from pathlib import Path


base = Path(__file__).resolve().parent
records = []
for filename in ["COMPLEX_ALGEBRA_OUTPUT.txt", "COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt"]:
    actual = (base / filename).read_bytes()
    expected = (base / "expected" / filename).read_bytes()
    records.append({
        "filename": filename,
        "actual_bytes": len(actual),
        "expected_bytes": len(expected),
        "actual_crlf_count": actual.count(b"\r\n"),
        "expected_crlf_count": expected.count(b"\r\n"),
        "actual_bare_lf_count": actual.count(b"\n") - actual.count(b"\r\n"),
        "expected_bare_lf_count": expected.count(b"\n") - expected.count(b"\r\n"),
        "raw_expected_is_actual_plus_one_crlf": expected == actual + b"\r\n",
        "all_line_content_equal_after_removing_terminal_newlines": actual.rstrip(b"\r\n") == expected.rstrip(b"\r\n"),
    })
report = {
    "correction_of": "comparison_details.json explanatory descriptions only",
    "correction": "The prior numeric counts were correct, but its descriptions incorrectly stated that expected blocks used LF and attributed a difference to line-ending conventions. Both actual and expected use CRLF. The only difference is precisely one extra terminal CRLF in each supplied expected text block.",
    "interpretation": "Both supplied programs exited zero with empty stderr and all exact-arithmetic assertions passed. Every substantive output byte agrees. Exact quoted-output equality fails solely because each expected fenced block has one extra terminal blank line.",
    "cases": records,
}
with (base / "comparison_details_v2.json").open("xb") as stream:
    stream.write((json.dumps(report, indent=2) + "\n").encode("utf-8"))
manifest = []
for path in sorted(base.rglob("*")):
    if path.is_file() and path.name != "CHECKSUMS_COMPLETE.sha256":
        manifest.append(hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(base).as_posix())
with (base / "CHECKSUMS_COMPLETE.sha256").open("xb") as stream:
    stream.write(("\n".join(manifest) + "\n").encode("ascii"))
print(json.dumps(report, indent=2))
if not all(record["raw_expected_is_actual_plus_one_crlf"] for record in records):
    raise SystemExit(1)
