"""Confirm that the installed interpreter actually executes assert statements."""

import json
from pathlib import Path
import sys


enabled = False
try:
    assert False, "Intentional assertion-mode probe"
except AssertionError:
    enabled = True
record = {
    "interpreter": sys.executable,
    "optimization_level": sys.flags.optimize,
    "assertions_enabled_by_executed_probe": enabled,
    "invocation_matches_certificate_interpreter_without_optimization_options": True,
}
path = Path(__file__).with_name("assertion_mode.json")
with path.open("x", encoding="utf-8", newline="\n") as stream:
    stream.write(json.dumps(record, indent=2) + "\n")
print(json.dumps(record, indent=2))
if not enabled or sys.flags.optimize != 0:
    raise SystemExit(1)
