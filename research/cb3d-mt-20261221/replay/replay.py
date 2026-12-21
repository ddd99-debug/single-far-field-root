#!/usr/bin/env python3
"""Offline replay of selected author calculations in clean temporary directories.

The catalog pins the scripts and the pre-existing output files, including
their original line endings. Only the version-zero assertion is expected to
fail. This is a computational replay, not an audit of any manuscript.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
EXPECTED_FAILURE = "edge-v0-order-check"
# Each row gives the author, script stem and digest, old output file and digest.
CATALOG = (
    ('mt-edge-20261221', 'edge-energy-check',
     '92f3bc16a1b363255c3b206b6e3bcc9dd54507597a443c9b92c5d5a1eb3e901b',
     'edge-energy-check.txt', '0e83d4e32352e1a874c07460223a1fd860899a70304aa37167368acdddb261cc'),
    ('mt-edge-20261221', 'edge-order-check',
     '5ea6fd54e0a8c9cb686f5f5f8eca58fb265ad6ecb8d3e5b5d76c66e7d858f324',
     'edge-order-check.txt', '1767d6f222583339d5561b2904eb53d74904d0b70201744938c60c902aa95d72'),
    ('mt-edge-20261221', 'edge-v0-order-check',
     'bd02577658860c4f762e3dad2139fd2506972e03002470204ff4b803a670993a',
     'edge-v0-order-check.txt', 'ab8f7d6d1299a119c9e316fa8239a64f3074010583943a36fa9c37425de5e4d6'),
    ('mt-cost-20261221', 'cost-check',
     'ce3d8c1cc9ee3f0bcca98e42febc3b00b0a22ccb15f98af00f321d2efabad010',
     'cost-check.txt', '7777feb4b1ebf08f9d210a0d1131385f38e5a2f04423452094dcf77a167dda91'),
    ('mt-cost-20261221', 'cost-shell-check',
     'ebcaa3dc9274b91656164e1e2917dea6d782a66a45afba0e84265844a655d0bb',
     'cost-shell-check.txt', 'b2a27884bd5dc852da195493d90b2496ccdca74c7ae6c3e1cb30916c78fdc84f'),
    ('mt-cost-20261221', 'cost21-j8',
     'f7c639df3198f66ea2a67a15a7e4f74cde0fae2315934d0b2ea7ac132f350bf8',
     None, None),
    ('mt-spectrum-20261221', 'sp-ball-cert',
     'd002a55c12caf0f003c96ff4cbb9072445482c03ecb46ef3f64765bae8e1cc6d',
     'sp-ball-output.txt', 'a01da684cf31ec6b7689da579f03073524e6a5e8f42985d77745bc7a26718d78'),
    ('mt-spectrum-20261221', 'sp-j5',
     '32b5b33a872bd85a4253410ba1728eaa2434caf54f6f5df0cc7c674c19ba9afd',
     'sp-j5-output.txt', '6bb1554871cf658fa26da4c58d22caee7e52d303de082d3730f6740c89d11abc'),
    ('mt-spectrum-20261221', 'sp-seam',
     'ecb7af71bdde344926e732cbf6ae3341b35b6922588c6e0203dfcc94512199f0',
     'sp-seam-output.txt', '1e23d78e89ef55a4ce52045d053367c7239189c136531cc829fb6fe003619327'),
    ('mt-spectrum-20261221', 'sp6-six',
     '1dd7add32a7dcbba99ba16568ebcb7106cb82ba533ca14dd99a9fcce5e3f2239',
     'sp6-six.txt', '1e3baa346e7f18a3b75d0cc300e42489773d09acb0abd95b1c19586aa9c864e0'),
)


HELPERS = {"edge-energy-check": "edge-order-check", "cost-shell-check": "cost-check"}
CHILD = """
import sys
if not __debug__:
    raise RuntimeError("assertions disabled")
sys.path.extend(sys.argv[2:])
"""
RUN = CHILD + """
import runpy
sys.argv = [sys.argv[1]]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
VERSIONS = CHILD + """
import flint, sympy, mpmath, json, platform
print(json.dumps({"python": platform.python_version(), "python-flint": flint.__version__,
                  "FLINT": flint.__FLINT_VERSION__, "SymPy": sympy.__version__,
                  "mpmath": mpmath.__version__}))
"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def lf(data):
    return data.replace(b"\r\n", b"\n")


def frozen(root, name, expected):
    data = (root / name).read_bytes()
    require(digest(data) == expected, "input SHA-256 mismatch " + name)
    return data


def load_author_files(author):
    scripts, originals = {}, {}
    for section, stem, source_sha, old, old_sha in CATALOG:
        require(stem not in scripts, "duplicate script")
        scripts[stem] = frozen(author, section + "/" + stem + ".py", source_sha)
        if old is not None:
            originals[stem] = frozen(author, section + "/" + old, old_sha)
    return scripts, originals


def child(tmp, program, filename, options):
    cmd = [sys.executable, "-I", "-B", "-X", "utf8", "-c", program, filename]
    return subprocess.run(cmd + options.packages, cwd=tmp, timeout=options.timeout,
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, check=False)


def replay_one(stem, scripts, originals, options):
    print("Running", stem, flush=True)
    with TemporaryDirectory(prefix="cb-mt-") as tmp:
        path = Path(tmp) / (stem + ".py")
        path.write_bytes(scripts[stem])
        if stem in HELPERS:
            helper = HELPERS[stem]
            (Path(tmp) / (helper + ".py")).write_bytes(scripts[helper])
        proc = child(tmp, RUN, str(path), options)
    stdout, stderr = lf(proc.stdout), lf(proc.stderr)
    old = lf(originals[stem]) if stem in originals else None
    if stem == EXPECTED_FAILURE:
        # Stable evidence is the entire rational residual, including the failed
        # test index. Paths, source filename and wrapper stack differ by design.
        require(proc.returncode == 1 and not stdout and stderr,
                "did not reproduce the expected negative control")
        result = stderr.splitlines()[-1] + b"\n"
        require(result.startswith(b"AssertionError: ('fourth', 2, 1, {") and
                result == old.splitlines()[-1] + b"\n", "different rejected formula residual")
        disposition = "expected failure reproduced"
    else:
        require(proc.returncode == 0 and not stderr and stdout,
                stem + " failed or emitted a diagnostic\n" + stderr.decode("utf-8", "replace")[-1200:])
        result = stdout
        if old is None:
            require(stem == "cost21-j8" and result.splitlines()[-1] ==
                    b"PA4a checked, including the arbitrary j+4 harmonic.",
                    "unexpected symbolic check output")
            disposition = "new replay output, no separate author stdout"
        else:
            require(result == old, "author stdout mismatch " + stem)
            disposition = "author stdout reproduced"
    return result, {"disposition": disposition, "exit_code": proc.returncode,
                    "normalized_sha256": digest(result)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--author", type=Path, default=HERE.parent / "author",
                        help="directory holding the three author ID subdirectories")
    parser.add_argument("--packages", type=Path, action="append", default=[],
                        help="trusted optional local Python package directory, repeatable")
    parser.add_argument("--capture", type=Path,
                        help="write a new result directory instead of comparing with results/")
    parser.add_argument("--timeout", type=int, default=120, help="per-process seconds")
    options = parser.parse_args()
    require(options.timeout > 0, "timeout must be positive")
    require(all(p.is_dir() for p in options.packages), "missing additional packages directory")
    options.packages = [str(p.resolve()) for p in options.packages]
    author = options.author.resolve(strict=True)
    if options.capture is not None:
        target = options.capture.resolve()
        require(not target.exists() and target != author and author not in target.parents,
                "choose an unused result directory outside the author tree")
    scripts, originals = load_author_files(author)
    with TemporaryDirectory(prefix="cb-mt-versions-") as tmp:
        proc = child(tmp, VERSIONS, "-", options)
    require(proc.returncode == 0 and not proc.stderr, "local packages unavailable\n" +
            proc.stderr.decode("utf-8", "replace")[-900:])
    versions = json.loads(proc.stdout)
    print("Local versions", versions, flush=True)
    files, records = {}, {}
    for section, stem, source_sha, old, old_sha in CATALOG:
        body, row = replay_one(stem, scripts, originals, options)
        row["source"] = section + "/" + stem + ".py"
        row["source_sha256"] = source_sha
        row["archived_output"] = (section + "/" + old) if old else None
        row["archived_sha256"] = old_sha
        row["helper"] = HELPERS.get(stem)
        records[stem] = row
        files[stem + ".txt"] = body
    report = {"versions": versions, "runs": records}
    if options.capture is not None:
        target.mkdir()
        files["records.json"] = (json.dumps(report, indent=2, sort_keys=True) + "\n").encode()
        for name, data in files.items():
            with (target / name).open("xb") as out:
                out.write(data)
    else:
        target = HERE / "results"
        saved = json.loads((target / "records.json").read_bytes())
        require(saved["runs"] == records, "different run records")
        if saved["versions"] != versions:
            print("Original versions", saved["versions"])
        for name, raw in files.items():
            require((target / name).read_bytes() == raw, "different replay output " + name)
    print("Reproduced", len(records), "calculations including one expected failure.")
    print("No review verdict or physical conclusion is inferred.")


if __name__ == "__main__":
    main()
