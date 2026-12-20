"""Replay author-side exact tests from frozen inputs in a temporary folder.
Does not rerun exploratory optimizers, the native audit or a Helmholtz solver.
Run with assertions enabled and the pinned packages in computations.md.
"""
from pathlib import Path
from hashlib import sha256
import json
import os
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    sys.exit("Run without -O")
root = Path(__file__).resolve().parent
a = root / "author"
cases = [
    ["certify-ms.py"], ["edge-identity.py"], ["straight-jet.py"],
    ["pressure-parabolic-check.py", "6"],
    ["pressure-parabolic-check.py", "6", "physical"],
    ["spectrum-global-phases.py"], ["spectrum-load-confocal.py"],
    ["spectrum-load-rigidity.py"], ["unify-local.py"],
]

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def replay():
    observed = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for p in ([a / argv[0] for argv in cases] + list(a.glob("ms?.npz")) +
                  [a / "review-proposal.md", a / "roots-tilted-power.md"]):
            shutil.copyfile(p, work / p.name)
        for argv in cases:
            print("Checking", *argv, flush=True)
            p = subprocess.run([sys.executable, "-X", "utf8", *argv], cwd=work,
                               check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               env={**os.environ, "PYTHONOPTIMIZE": "0"})
            stdout = p.stdout.decode("utf8").replace("\r\n", "\n")
            stderr = p.stderr.decode("utf8").replace("\r\n", "\n")
            observed.append(dict(argv=argv, source_sha256=digest(a/argv[0]), output=stdout, diagnostics=stderr))
            if argv[0] == "unify-local.py":
                observed[-1]["generated_sha256"] = digest(work / "tilted-integrated.md")
                observed[-1]["audited_sha256"] = digest(root/"review-tilt"/"manuscript.md")
            if argv[0] in ("edge-identity.py", "certify-ms.py"):
                observed[-1]["previous_stdout_equal"] = stdout == (a / argv[0]).with_suffix(".txt").read_text("utf8")
    return observed

if __name__ == "__main__":
    expected = json.loads((root / "replay-record.json").read_bytes())
    for old, new in zip(expected, replay(), strict=True):
        assert old == new, new["argv"]
    print("Replay outputs agree. No proof of existence or uniqueness is tested.")
