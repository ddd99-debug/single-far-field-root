"""Independent post-replay checks on the complete certificate and its scope."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys
import flint
from flint import arb, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
author_path = out / "AUTHOR_complex_dipole_certificate.json"
replay_path = out / "complex_dipole_certificate.json"
author_bytes = author_path.read_bytes()
replay_bytes = replay_path.read_bytes()
assert author_bytes == replay_bytes
data = json.loads(replay_bytes)
assert data["status"] == "PASS"
assert data["precision_bits"] == 768
widths = {}
for label in ("root_a", "root_b"):
    item = data[label]
    left, right = fmpq(item["left"]), fmpq(item["right"])
    width = right - left
    assert width == fmpq(1, 1000 * 2**320)
    assert 0 < width < fmpq(1, 10**99)
    widths[label] = str(width)
count = 0
for block, indices in zip(data["blocks"], [(2, 128), (3, 129)]):
    assert (block["first_index"], block["last_index"]) == indices
    assert block["dimension"] == 64
    bounds = block["inverse_row_sum_enclosures"]
    assert len(bounds) == 64
    for bound in bounds:
        assert arb(bound) < 1000
        count += 1
assert count == 128
result = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "status": "PASS",
    "executable": sys.executable,
    "python_version": sys.version,
    "python_flint_version": flint.__version__,
    "certificate_sha256": sha256(replay_bytes).hexdigest(),
    "author_replay_byte_identical": True,
    "root_bracket_widths_exact": widths,
    "all_128_printed_inverse_bounds_strictly_below_1000": True,
    "finite_certificate_not_infinite_proof": True,
    "nonlinear_family_established": False,
}
(out / "REPLAY_CHECK.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(result, indent=2))
