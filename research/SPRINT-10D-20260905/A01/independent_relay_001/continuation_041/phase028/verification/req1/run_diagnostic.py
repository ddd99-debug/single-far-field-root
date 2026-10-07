"""Run the submitted finite diagnostic with this installed interpreter."""
from pathlib import Path
import json
import subprocess
import sys

base = Path(__file__).resolve().parent
process = subprocess.run(
    [sys.executable, str(base / "cusp.py")],
    capture_output=True,
    check=False,
)
(base / "cusp.stdout.log").write_bytes(process.stdout)
(base / "cusp.stderr.log").write_bytes(process.stderr)
assert process.returncode == 0, process.stderr.decode(errors="replace")
actual = json.loads(process.stdout)
written = json.loads((base / "cusp.json").read_bytes())
assert actual == written
expected = [
    ("0", "2/3"), ("0", "0"), ("0", "1"), ("-4/3", "0"),
    ("0", "-13/12"), ("2/3", "0"), ("0", "121/360"),
    ("-13/90", "0"), ("0", "-1093/20160"),
]
assert actual["coefficients"] == [
    {"n": n, "real": real, "imag": imag}
    for n, (real, imag) in enumerate(expected)
]
assert actual["cusp_second_third_direction_determinant"] == "4/3"
assert actual["inner_Q"] == "1/2"
assert actual["inner_chord_factor_lower"] == "3/4"
assert actual["outer_derivative_at_i"] == "1-s"
assert actual["no_physical_pair_assumed"] is True
report = {
    "status": "PASS",
    "interpreter": sys.executable,
    "python_version": sys.version,
    "returncode": process.returncode,
    "all_nine_coefficient_rows_match_submitted_output": True,
    "stdout_matches_written_json": True,
    "finite_scope_only": True,
    "physical_pair_existence_certified": False,
}
(base / "diagnostic_run.json").write_bytes(
    json.dumps(report, indent=2).encode("utf-8")
)
print(json.dumps(report, indent=2))
