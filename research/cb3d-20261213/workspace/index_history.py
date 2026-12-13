"""Index immutable source objects and their branch coverage without checking files out."""

import argparse
import ast
import os
import re
import sqlite3
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent
DB = ROOT / "history.sqlite"


def git(repo, *args):
    return subprocess.check_output(["git", "--git-dir", str(repo), *args],
                                   env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})


def as_text(data):
    return data.decode("utf-8", "replace")


def inventory(repo):
    refs = [line.split("\t", 1) for line in
            as_text(git(repo, "for-each-ref", "--format=%(objectname)%09%(refname:short)", "refs/heads")).splitlines()]
    expected = {line.strip().replace("refs/heads/", "", 1) for line in
                (ROOT / "remote-heads.tsv").read_text(encoding="utf-8-sig").splitlines()}
    if {f"{sha}\t{ref}" for sha, ref in refs} != expected:
        raise ValueError("A branch differs from the initial ls-remote snapshot.")
    existed = DB.exists()
    db = sqlite3.connect(DB)
    if existed:
        stages = dict(db.execute("SELECT stage,status FROM state"))
        if stages.get("branch_tips") != "complete" or "historical_objects" in stages:
            raise SystemExit("Inspect the inventory database before rebuilding.")
        if set(db.execute("SELECT head,name FROM branch")) != set(map(tuple, refs)):
            raise ValueError("Stored inventory belongs to another branch snapshot")
        historical_objects(db, repo)
        return
    db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE branch(id INTEGER PRIMARY KEY, name TEXT UNIQUE, head TEXT, tip_files INTEGER);
        CREATE TABLE path(oid TEXT, path TEXT, branches TEXT, PRIMARY KEY(oid, path));
        CREATE TABLE history(oid TEXT PRIMARY KEY, first_path TEXT);
        CREATE TABLE commits(sha TEXT PRIMARY KEY, commit_date TEXT, subject TEXT);
        CREATE VIRTUAL TABLE docs USING fts5(oid UNINDEXED, path, body, tokenize='unicode61');
        CREATE TABLE state(stage TEXT, status TEXT);
    """)
    masks = {}
    for i, (sha, name) in enumerate(refs):
        records = git(repo, "ls-tree", "-rz", "--full-tree", sha).split(b"\0")
        bit = 1 << i
        count = 0
        for row in records:
            if not row:
                continue
            meta, rawpath = row.split(b"\t", 1)
            _, typ, oid = meta.split()
            if typ != b"blob":
                continue
            key = (oid, rawpath)
            masks[key] = masks.get(key, 0) | bit
            count += 1
        db.execute("INSERT INTO branch VALUES(?,?,?,?)", (i, name, sha, count))
    db.executemany("INSERT INTO path VALUES(?,?,?)",
                   ((as_text(oid), as_text(p), format(mask, "x")) for (oid, p), mask in masks.items()))
    db.execute("CREATE INDEX path_name ON path(path)")
    db.execute("INSERT INTO state VALUES('branch_tips','complete')")
    db.commit()
    print("Indexed", len(refs), "tips,", len(masks), "distinct path/object pairs", flush=True)
    del masks
    historical_objects(db, repo)


def historical_objects(db, repo):
    hist = as_text(git(repo, "log", "--all", "--format=%H%x09%cI%x09%s")).splitlines()
    db.executemany("INSERT OR IGNORE INTO commits VALUES(?,?,?)",
                   (line.split("\t", 2) for line in hist if line.count("\t") >= 2))
    objects = {}
    for line in git(repo, "rev-list", "--objects", "--all", "--missing=print-info").splitlines():
        oid, sep, rawpath = line.partition(b" ")
        if oid.startswith(b"?"):
            oid = oid[1:]
            if not rawpath.startswith(b"path="):
                continue
            rawpath = rawpath[5:].rsplit(b" type=", 1)[0]
            if rawpath.startswith(b'"'):
                rawpath = ast.literal_eval("b" + rawpath.decode("ascii"))
        if sep and rawpath:
            objects[as_text(oid)] = as_text(rawpath)
    db.executemany("INSERT INTO history VALUES(?,?)", objects.items())
    db.execute("INSERT INTO state VALUES('historical_objects','complete')")
    db.commit()
    db.close()
    print("Commits", len(hist), "named historical objects", len(objects), flush=True)


def index_text(repo):
    db = sqlite3.connect(DB)
    stages = dict(db.execute("SELECT stage,status FROM state"))
    if stages.get("historical_objects") != "complete" or "indexed_text" in stages:
        raise SystemExit("Text indexing requires a finished inventory and an unindexed text stage.")
    extensions = {".md", ".tex", ".lean", ".rst"}
    selected = {}
    for oid, p in db.execute("SELECT oid,first_path FROM history UNION ALL SELECT oid,path FROM path"):
        ext = PurePosixPath(p).suffix.lower()
        if ext in extensions or (ext in {".json", ".txt", ".jsonl"} and
                re.search(r"statement|proof|verdict|verification|review|audit|reject|gap|result|decision|"
                          r"failure|open.arrow|resp\d|lean|pharos|horizon|reference", p, re.I)):
            if oid not in selected or len(p) < len(selected[oid]):
                selected[oid] = p
    stats = Counter()
    request = "".join(oid + "\n" for oid in selected).encode()
    info = subprocess.check_output(["git", "--git-dir", str(repo), "cat-file", "--batch-check"],
                                   input=request).splitlines()
    if len(info) != len(selected):
        raise OSError("Incomplete git object sizes")
    prior = {row[0] for row in db.execute("SELECT oid FROM docs")}
    stats["text"] = len(prior)
    proc = subprocess.Popen(["git", "--git-dir", str(repo), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for j, ((oid, p), metadata) in enumerate(zip(selected.items(), info, strict=True)):
        size_row = metadata.split()
        if len(size_row) != 3 or as_text(size_row[0]) != oid:
            raise ValueError(metadata)
        if size_row[1] != b"blob":
            continue
        if int(size_row[2]) > 4_000_000:
            stats["over_4MB_retrievable_via_git"] += 1
            continue
        if oid in prior:
            continue
        proc.stdin.write(oid.encode() + b"\n")
        proc.stdin.flush()
        hdr = proc.stdout.readline().split()
        if len(hdr) != 3:
            raise ValueError(hdr)
        n = int(hdr[2])
        data = proc.stdout.read(n)
        if proc.stdout.read(1) != b"\n" or len(data) != n:
            raise IOError(oid)
        if hdr[1] != b"blob" or b"\0" in data[:8192]:
            stats["nontext"] += 1
            continue
        db.execute("INSERT INTO docs(oid,path,body) VALUES(?,?,?)", (oid, p, as_text(data)))
        stats["text"] += 1
        if (j + 1) % 2000 == 0:
            db.commit()
    proc.stdin.close()
    if proc.wait() != 0:
        raise OSError("git cat-file failed")
    db.execute("INSERT INTO state VALUES('indexed_text',?)", (str(dict(stats)),))
    db.commit()
    db.close()
    print("Documents", dict(stats), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("inventory", "text", "all"), default="all", nargs="?")
    parser.add_argument("--repo", default=str(ROOT / "history.git"))
    args = parser.parse_args()
    if args.stage in {"all", "inventory"}:
        inventory(args.repo)
    if args.stage in {"all", "text"}:
        index_text(args.repo)
