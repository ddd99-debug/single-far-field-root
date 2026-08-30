#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

FORBIDDEN_PARTS = {".git", "audit", "adjudication"}
FORBIDDEN_EXACT = {
    "control/HUMAN_CONTROL_PANEL.md",
    "control/CLAIM_LEDGER.csv",
    "control/workflow.json",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_root() -> Path:
    out = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True)
    return Path(out.strip()).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an isolated hostile-audit ZIP.")
    parser.add_argument("round_id", help="Round ID, e.g. R001")
    args = parser.parse_args()

    root = git_root()
    round_dir = root / "rounds" / args.round_id
    manifest = round_dir / "AUDIT_MANIFEST.txt"
    if not manifest.exists():
        raise SystemExit(f"Missing manifest: {manifest}")

    rel_paths: list[Path] = []
    for raw in manifest.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        rel = Path(line)
        if rel.is_absolute() or ".." in rel.parts:
            raise SystemExit(f"Unsafe path in manifest: {line}")
        norm = rel.as_posix()
        if any(part in FORBIDDEN_PARTS for part in rel.parts) or norm in FORBIDDEN_EXACT:
            raise SystemExit(f"Forbidden audit-packet path: {line}")
        src = (root / rel).resolve()
        try:
            src.relative_to(root)
        except ValueError as exc:
            raise SystemExit(f"Path escapes repository: {line}") from exc
        if not src.is_file():
            raise SystemExit(f"Manifest entry is not a file: {line}")
        rel_paths.append(rel)

    if not rel_paths:
        raise SystemExit("Audit manifest contains no files.")

    export_dir = root / "exports"
    export_dir.mkdir(exist_ok=True)
    zip_path = export_dir / f"{args.round_id}_AUDIT_PACKET.zip"

    base_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

    with tempfile.TemporaryDirectory(prefix="audit-packet-") as tmp:
        stage = Path(tmp)
        checksums: list[str] = []
        for rel in rel_paths:
            src = root / rel
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(src.read_bytes())
            checksums.append(f"{sha256(dst)}  {rel.as_posix()}")

        metadata = {
            "schema_version": "1.0",
            "round_id": args.round_id,
            "base_commit": base_commit,
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "files": [p.as_posix() for p in rel_paths],
            "audit_isolation": "NO_AUTHOR_ADJUDICATION_OR_PRIOR_AUDIT",
        }
        (stage / "PACKET_METADATA.json").write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        checksums.append(f"{sha256(stage / 'PACKET_METADATA.json')}  PACKET_METADATA.json")
        (stage / "CHECKSUMS.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")

        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    zf.write(path, path.relative_to(stage).as_posix())

    print(zip_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
