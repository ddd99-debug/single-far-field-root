"""Extract the SHA-256-verified draft or cold ZIP, run its offline verifier and check immutability."""
import argparse
import io
import json
from pathlib import Path
import tempfile
import zipfile

import assemble_cr_20261221 as mt

def check_mt(deposited, manifest, label):
    mt.check_zip(deposited, manifest)
    with tempfile.TemporaryDirectory(prefix="CR-archive-replay-", dir=mt.D) as tmp:
        base = Path(tmp).resolve()
        root = base / mt.ZIP[:-4]
        with zipfile.ZipFile(io.BytesIO(deposited)) as archive:
            for item in archive.infolist():
                target = (base / item.filename).resolve()
                assert not item.is_dir() and root in target.parents
                archive.extract(item, base)
        def inventory():
            return {f.relative_to(root).as_posix(): mt.sha(f.read_bytes())
                    for f in root.rglob("*") if f.is_file()}
        assert inventory() == manifest, "ZIP extraction mismatch"
        sums = {}
        for line in (root / mt.SUMS).read_text(encoding="utf8").splitlines():
            digest, name = line.split("  ", 1)
            assert mt.safe_rel(name) not in sums
            sums[name] = digest
        assert sums == {name: h for name, h in manifest.items() if name != mt.SUMS}
        output = mt.run_verifier(root)
        assert inventory() == manifest, "Verifier changed the extracted package"
        print(output, flush=True)
    return dict(source=label, verified_utc=mt.now(), files=len(manifest), bytes=len(deposited),
                zip_sha256=mt.sha(deposited), result=output.splitlines(), contents_unchanged=True)

def inspect(*, draft=False):
    if draft:
        files = mt.inv()
        data = (mt.P / mt.ZIP).read_bytes()
        assert files.pop(mt.ZIP) == mt.sha(data)
        report = check_mt(data, files, "local-draft-unpublished")
        mt.save("trial-archive-readback.json", report)
    else:
        src, db = mt.load_cold()
        key = mt.PREFIX + "/" + mt.ZIP
        data = mt.git("cat-file", "blob", src["files"][key]["oid"], db=db)
        assert mt.sha(data) == src["files"][key]["sha256"]
        files = {p[len(mt.PREFIX)+1:]: row["sha256"]
                 for p, row in src["files"].items() if p.startswith(mt.PREFIX + "/") and p != key}
        report = check_mt(data, files, "GitHub " + src["commit"])
        report["commit"] = src["commit"]
        mt.save("remote-unpacked-verified.json", report)
    print(report["source"], "unpacked", report["files"], "files, unchanged")
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true")
    inspect(draft=parser.parse_args().draft)
