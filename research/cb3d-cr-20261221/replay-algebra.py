"""Run only the explicitly listed computational inputs after local integrity checks.

Python 3.12 with SymPy 1.14, mpmath 1.3. No audit service, Git or network.
Runs actual Python sources. Use a trusted archive in a fresh environment.
"""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
import csv
import runpy
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = {
    "cap_ray", "contact_series", "parabola-check", "six-return", "turn-eight",
    "edge-check", "edge-poles", "edge-star-v2", "edge-star", "edge-ten",
    "outer-plane-log", "outer-rim-fourteen", "outer-rim-lattice"
}

def digest(b):
    return sha256(b).hexdigest()

def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    rows = list(csv.DictReader((ROOT / "replay/records.tsv").open(encoding="utf8"), delimiter="\t"))
    assert len(rows) == len(SCRIPTS)
    assert {Path(r["script"]).stem for r in rows} == SCRIPTS
    for r in rows:
        script = (ROOT / r["script"]).resolve()
        assert (ROOT / "author") in script.parents and script.suffix == ".py"
        assert digest(script.read_bytes()) == r["source_sha256"]
        assert r["exit"] == "0"
        assert digest((ROOT / r["output"]).read_bytes()) == r["output_sha256"]
    for r in rows:
        script = ROOT / r["script"]
        buf = StringIO()
        with redirect_stdout(buf):
            try:
                runpy.run_path(str(script), run_name="__main__")
            except SystemExit as exc:
                if exc.code not in (None,0):
                    raise
        data = buf.getvalue().replace("\r\n","\n").encode("utf8")
        if digest(data) != r["output_sha256"]:
            sys.stderr.write("Different stdout in " + script.name + "\n")
            raise SystemExit(1)
        print(script.name, "OK", flush=True)

if __name__ == "__main__":
    main()
