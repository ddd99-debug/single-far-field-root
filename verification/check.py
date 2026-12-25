"""Replay the two finite calculations. All writes are confined to a temporary copy."""
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PROGRAMS = (
    ("seed_interval.py", "CERT.json", "ed085e3ae9a3f730a6ba6475f5c0577c8c4ea54fab51fe808507961d851e02ba"),
    ("radial_replay.py", "radial_replay.json", "894579bf59e3528fd32f40cdc89b3d32526379c1a4b5c96c4305fca558d7254c"),
)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def bounds(seed, radial):
    require((seed["precision"], seed["L"], seed["N"]) == (100, 32, 200), "dimensions")
    cell, = seed["all_parameter_cells"]
    require(list(map(D, cell["u"])) == [D(".08"), D(".09")], "coverage")
    require(D(cell["q"]) < D(".288140") and D(cell["Pnorm"]) < D("5.623"), "inverse")
    require(D(seed["analytic_tail_row_bound"][1]) < D(".035965"), "tail input")
    ends = seed["endpoint_certificates"]
    for row, (u, lower, upper) in zip(ends, [("0",111320,111322),(".08",53365,53367),(".09",-41184,-41181)], strict=True):
        lo, hi = map(D, row["determinant"])
        require(D(row["u"]) == D(u) and lower < lo <= hi < upper, "determinant at " + u)
        require(max(map(D, row["global_solution_errors"])) < D("3e-63"), "load residual")
    for k, sign in zip(("1","2","4","5","6"), (1,1,-1,-1,-1), strict=True):
        a, b = map(D, radial["phi_l_b"][k])
        require(a <= b and (a > 0 if sign > 0 else b < 0), "radial sign " + k)
    require(D(radial["b_squared_upper"]) < 49, "energy threshold")


def replay():
    values = []
    with tempfile.TemporaryDirectory(prefix="finite-") as stage:
        work = Path(stage)
        for program, name, fingerprint in PROGRAMS:
            source = (ROOT / "programs" / program).read_bytes()
            require(sha256(source).hexdigest() == fingerprint, "program changed " + program)
            (work / program).write_bytes(source)
            env = {k: v for k, v in os.environ.items() if k.upper() in {"SYSTEMROOT", "WINDIR"}}
            env.update(TMP=stage, TEMP=stage, HOME=stage)
            run = subprocess.run([sys.executable, "-I", "-B", "-S", program],
                                 cwd=work, capture_output=True, env=env, timeout=300)
            require(run.returncode == 0 and not run.stderr, "program failed " + program)
            actual = (work / name).read_bytes()
            reference = (ROOT / "expected" / name).read_bytes()
            require(json.loads(actual) == json.loads(reference), "output differs " + name)
            require(actual.replace(b"\r\n", b"\n") == reference.replace(b"\r\n", b"\n"), "serialization differs")
            values.append(json.loads(actual))
            print(name, "identical bytes" if actual == reference else "identical apart from line endings",
                  sha256(actual).hexdigest())
    bounds(*values)
    print("PASS   finite data only   det signs + + -   radial signs + + - - -")


if __name__ == "__main__":
    replay()
