#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import sys
import tempfile
import zipfile
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_member(name: str) -> bool:
    p = Path(name)
    return not p.is_absolute() and ".." not in p.parts and ".git" not in p.parts


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a research packet ZIP and its SHA-256 manifest.")
    parser.add_argument("zip_path")
    args = parser.parse_args()
    zip_path = Path(args.zip_path).resolve()
    if not zip_path.is_file():
        raise SystemExit(f"Not a file: {zip_path}")

    with tempfile.TemporaryDirectory(prefix="verify-packet-") as tmp:
        stage = Path(tmp)
        with zipfile.ZipFile(zip_path) as zf:
            for info in zf.infolist():
                if not safe_member(info.filename):
                    raise SystemExit(f"Unsafe archive member: {info.filename}")
            zf.extractall(stage)

        manifest = stage / "CHECKSUMS.sha256"
        if not manifest.is_file():
            raise SystemExit("Missing CHECKSUMS.sha256")

        failures: list[str] = []
        checked = 0
        for raw in manifest.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            try:
                expected, rel = raw.split("  ", 1)
            except ValueError:
                failures.append(f"Malformed checksum line: {raw}")
                continue
            path = stage / rel
            if not path.is_file():
                failures.append(f"Missing file: {rel}")
                continue
            actual = sha256(path)
            checked += 1
            if actual != expected:
                failures.append(f"Hash mismatch: {rel}")

        if failures:
            print("PACKET VERIFICATION FAILED", file=sys.stderr)
            for item in failures:
                print(f"- {item}", file=sys.stderr)
            return 1

        print(f"PACKET VERIFIED: {checked} files")
        return 0


if __name__ == "__main__":
    sys.exit(main())
