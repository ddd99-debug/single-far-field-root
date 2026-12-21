"""Read the remote branch into an isolated object store and compare every changed path byte for byte.

Use --preflight before publishing to test the two pinned map blobs only.
A normal run after release creates independent-readback.json and remote-verified.json.
"""
import argparse
from hashlib import sha1
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote

import assemble_cr_20261221 as mt

def tree_oids(commit, expected, db, exact=True):
    listing = mt.git("ls-tree", "-rz", commit, db=db)
    found = {}
    for line in listing.split(b"\0"):
        if not line:
            continue
        spec, name = line.split(b"\t", 1)
        name = name.decode("utf8")
        if name not in expected:
            if exact:
                assert not name.startswith(mt.PREFIX + "/"), name
            continue
        mode, kind, oid = spec.split()
        assert mode == b"100644" and kind == b"blob" and name not in found, name
        found[name] = oid.decode()
    assert set(found) == set(expected), list(set(expected)-set(found))[:5]
    return found

def batch_blobs(db, ids):
    keys = sorted(set(ids))
    assert keys and all(re.fullmatch("[a-f0-9]{40}", key) for key in keys)
    data = ("\n".join(keys) + "\n").encode("ascii")
    buf = io.BytesIO(mt.git("cat-file", "--batch", db=db, data=data))
    result = {}
    for oid in keys:
        header = buf.readline().split()
        assert len(header) == 3 and header[:2] == [oid.encode(), b"blob"], (oid, header)
        size = int(header[2])
        raw = buf.read(size)
        assert len(raw) == size and buf.read(1) == b"\n"
        h = sha1(b"blob " + str(size).encode("ascii") + b"\0")
        h.update(raw)
        assert h.hexdigest() == oid, oid
        result[oid] = raw
    assert not buf.read()
    return result

def compare_files(db, mapping, expected):
    blobs = batch_blobs(db, mapping.values())
    proof = {}
    assert set(mapping) == set(expected)
    for name, oid in sorted(mapping.items()):
        raw = blobs[oid]
        assert mt.sha(raw) == expected[name], name
        proof[name] = dict(oid=oid, bytes=len(raw), sha256=expected[name])
    print("Verified", len(proof), "paths,", len(blobs), "distinct blobs,",
          sum(r["bytes"] for r in proof.values()), "bytes", flush=True)
    return proof

def read_unique(target, ref, paths, prior=None):
    assert ref == mt.REF and re.fullmatch("[0-9a-f]{40}", target)
    assert not any(os.environ.get(k) for k in (
        "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR",
        "GIT_WORK_TREE", "GIT_DIR", "GIT_INDEX_FILE"))
    assert mt.remote_tip() == target
    store = Path(tempfile.mkdtemp(prefix="cold-fetch-", dir=mt.D))
    subprocess.run(["git", "init", "--bare", "-q", str(store)], check=True)
    def cold(*args, data=None):
        return mt.git(*args, db=store, data=data)
    assert not (store / "objects/info/alternates").exists()
    cold("remote", "add", "origin", mt.SERVER)
    assert cold("remote", "get-url", "origin").decode().strip() == mt.SERVER
    cold("config", "remote.origin.promisor", "true")
    cold("config", "remote.origin.partialclonefilter", "blob:none")
    assert cold("count-objects", "-v").splitlines()[0] == b"count: 0"
    local = "refs/heads/checked"
    cold("fetch", "--no-tags", "--no-recurse-submodules", "--depth=2",
         "--filter=blob:none", "origin", ref + ":" + local)
    assert cold("rev-parse", local).decode().strip() == target
    tree = cold("rev-parse", target + "^{tree}").decode().strip()
    parent = cold("show", "-s", "--format=%P", target).decode().strip()
    if prior is not None:
        assert prior == mt.BASE and parent == prior, (prior, parent)
        mt.check_diff(target, paths, store)
    mapping = tree_oids(target, paths, store, exact=prior is not None)
    ids = sorted(set(mapping.values()))
    print("Fresh remote readback", store.name, tree, len(paths), "files", flush=True)
    for start in range(0, len(ids), 512):
        request = ("\n".join(ids[start:start + 512]) + "\n").encode("ascii")
        cold("-c", "fetch.negotiationAlgorithm=noop", "fetch", "--no-tags",
             "--no-recurse-submodules", "--no-write-fetch-head", "--filter=blob:none",
             "--stdin", "origin", data=request)
    proof = compare_files(store, mapping, paths)
    assert not (store / "objects/info/alternates").exists()
    assert mt.remote_tip() == target
    return dict(remote=mt.SERVER, readback_git=store.name, verified_utc=mt.now(), tree=tree,
                commit=target, parent=parent, ref=ref, files=proof)

def verify(preflight=False):
    if preflight:
        result = read_unique(mt.BASE, mt.REF, mt.MAP_HASH)
        mt.save("readback-dryrun.json", result)
        return result
    r = mt.load_candidate()
    remote = read_unique(r["commit"], mt.REF, r["files"], mt.BASE)
    assert remote["tree"] == r["tree"]
    mt.save("independent-readback.json", remote)
    base = mt.REPO + "/blob/" + r["commit"] + "/"
    root = base + mt.PREFIX + "/"
    rec = {key: value for key, value in r.items() if key != "files"}
    rec.update(verified_utc=remote["verified_utc"], remote_files_byte_verified=len(remote["files"]),
               guide_url=root+"README.md", map_url=base+"map.md#"+mt.ANCHOR,
               reading_guide_url=root+"reading-guide.md", gap_url=root+"physical-gap.md",
               audit_url=root+"audit.md", index_url=base+"map-index.tsv", zip_url=root+mt.ZIP,
               commit_url=mt.REPO+"/commit/"+r["commit"], zip_sha256=r["files"][mt.PREFIX+"/"+mt.ZIP],
               failures_urls=[base+quote(n, safe="/") for n in sorted(r["files"])
                              if n.startswith(mt.PREFIX+"/native/") and n.endswith("/failed_paths.jsonl")])
    mt.save("remote-verified.json", rec)
    print(json.dumps(rec, ensure_ascii=False, indent=2))
    return rec

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preflight", action="store_true")
    verify(parser.parse_args().preflight)
