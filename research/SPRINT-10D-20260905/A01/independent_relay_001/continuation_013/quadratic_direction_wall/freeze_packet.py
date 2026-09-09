"""Create-once or read-only full-file freeze checker; standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "CHECKSUMS.sha256"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def actual_files() -> dict[str, Path]:
    result = {}
    for path in BASE.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Symlinks are not permitted: {path}")
        if path.is_file() and path != MANIFEST:
            result[path.relative_to(BASE).as_posix()] = path
    return result


def check() -> dict:
    expected = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        sha, relative = line.split("  ", 1)
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            raise ValueError(f"Invalid SHA-256: {sha}")
        target = (BASE / relative).resolve()
        target.relative_to(BASE)
        if target == MANIFEST or relative in expected:
            raise ValueError(f"Self-reference or duplicate: {relative}")
        expected[relative] = sha
    actual = actual_files()
    if set(expected) != set(actual):
        raise ValueError({"missing": sorted(set(expected) - set(actual)),
                          "extra": sorted(set(actual) - set(expected))})
    for relative, sha in expected.items():
        if digest(actual[relative]) != sha:
            raise ValueError(f"Hash mismatch: {relative}")
    return {
        "status": "PASS",
        "scope": "byte integrity only; no mathematical verification",
        "manifest_base": str(BASE),
        "manifest_sha256": digest(MANIFEST),
        "manifest_rows": len(expected),
        "files": [{"relative": name, "bytes": actual[name].stat().st_size,
                   "sha256": expected[name]} for name in sorted(expected)],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--freeze", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.freeze:
        content = "".join(f"{digest(path)}  {relative}\n"
                          for relative, path in sorted(actual_files().items()))
        with MANIFEST.open("xb") as stream:
            stream.write(content.encode("utf-8"))
    print(json.dumps(check(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
