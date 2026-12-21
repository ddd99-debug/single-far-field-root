"""CR release tooling. Run with Python 3.11+ and -B -X utf8, without -O.

From G:/cb3d-publish-20261213, after supplying D/intro.md and all P originals:
    python -B -X utf8 assemble_cr_20261221.py --draft
    python -B -X utf8 indexcheck_cr_20261221.py --draft
    python -B -X utf8 inspect_cr_20261221.py --draft
    python -B -X utf8 assemble_cr_20261221.py --candidate
    python -B -X utf8 release_cr_20261221.py --push
    python -B -X utf8 remote_tree_cr_20261221.py
    python -B -X utf8 replay_remote_cr_20261221.py

The default assembly only builds and checks local files. Only --candidate
writes Git objects or creates a commit. Only release --push publishes it.
The last command verifies the cold index, every file and the unpacked ZIP.
No script fills in or modifies original research material or intro.md.
"""
import argparse
import csv
from datetime import datetime, timezone
from hashlib import sha256
import io
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
from urllib.parse import quote, unquote, urlsplit
import zipfile

if not __debug__:
    raise SystemExit("Use Python without -O")
ROOT = Path(__file__).resolve().parent
BASE = "27d5735e82224fea3a5ded11f7f2afac92c53b02"
REF = "refs/heads/author/cb3d-rethlas-20261213"
REPO = "https://github.com/ddd99-debug/single-far-field-root"
SERVER = REPO + ".git"
PREFIX = "research/cb3d-cr-20261221"
D = ROOT / "publish-cr-20261221"
P = D / PREFIX
ZIP = "CB-CR-20261221.zip"
SUMS = "SHA256SUMS.txt"
TAG = "CR-20261221"
ANCHOR = "cr-20261221"
NAV = "[交缝 Robin 与双相匹配](#cr-20261221) · "
OLD_ANCHOR = '<a id="mt-20261221"></a>'
OLD_NAV = "[真实镜面迹与整圈校准](#mt-20261221)"
MAP_HASH = {
    "map.md": "6f766f1ebc7834ad6481b0a0e55fec39a5752b43cfc9c898aa11c36e4b74be02",
    "map-index.tsv": "ed25cce861b80c52974cd75e0b79ca466991b262d417ce68bb130697b0bcf971",
}
HEADER = "group key status path line title related digest commit utc".split()
REQUIRED = {"README.md", "reading-guide.md", "physical-gap.md", "problem.md",
            "prompt.txt", "audit.md", "work-log.md", "status.json", "verify-package.py"}

def now():
    return datetime.now(timezone.utc).isoformat()

def sha(data):
    return sha256(data).hexdigest()

def write(file, text):
    file.write_bytes((text.rstrip("\r\n") + "\n").encode("utf8"))

def save(name, value):
    write(D / name, json.dumps(value, ensure_ascii=False, indent=2))

def git(*args, data=None, env=None, cwd=ROOT, db="publish.git"):
    git_env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1",
               "GIT_OPTIONAL_LOCKS": "0", **(env or {})}
    return subprocess.run(
        ["git", "-c", "core.longpaths=true", "--git-dir=" + str(ROOT / db), *args],
        cwd=cwd, env=git_env, input=data, check=True, stdout=subprocess.PIPE).stdout

def base_map(name):
    raw = git("show", BASE + ":" + name)
    assert sha(raw) == MAP_HASH[name], "Frozen baseline mismatch for " + name
    return raw

def remote_tip():
    assert git("remote", "get-url", "origin").decode().strip() == SERVER
    lines = git("ls-remote", "--exit-code", "origin", REF).decode().splitlines()
    assert len(lines) == 1 and lines[0].split()[1] == REF, lines
    return lines[0].split()[0]

def safe_rel(name):
    parts = name.split("/")
    assert name and not any(x in name for x in ("\\", ":", '"', "\r", "\n", "\t", "\0")), name
    assert all(p and p not in (".", "..") and p == p.rstrip(". ") and
               p.casefold() != ".git" for p in parts), name
    return name

def inv():
    assert P.is_dir() and P.resolve().is_relative_to(D.resolve()), "Missing prepared package tree"
    entries = {}
    for f in sorted(P.rglob("*")):
        assert not f.is_symlink() and f.resolve().is_relative_to(P.resolve()), f
        if f.is_file():
            name = safe_rel(f.relative_to(P).as_posix())
            entries[name] = sha(f.read_bytes())
    assert len(entries) == len({s.casefold() for s in entries}), "Case-insensitive collision"
    return entries

def check_zip(data, files):
    """Check the complete member set and digests. files excludes the ZIP."""
    prefix = ZIP[:-4] + "/"
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        assert len(names) == len(files) == len({s.casefold() for s in names})
        assert set(names) == {prefix + safe_rel(k) for k in files}
        assert z.testzip() is None
        for e in z.infolist():
            name = e.filename[len(prefix):]
            assert not e.is_dir() and (e.external_attr >> 16) & 0o170000 != 0o120000, name
            assert sha(z.read(e)) == files[name], name

def make_zip(files, read):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for key, digest in sorted(files.items()):
            content = read(key)
            assert sha(content) == digest, "File changed during ZIP assembly: " + key
            meta = zipfile.ZipInfo(ZIP[:-4] + "/" + safe_rel(key), (2026, 12, 21, 0, 0, 0))
            meta.create_system = 3
            meta.external_attr = 0o100644 << 16
            z.writestr(meta, content, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    archive = stream.getvalue()
    check_zip(archive, files)
    return archive

def run_verifier(root):
    return subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(root / "verify-package.py")],
        cwd=root, stdout=subprocess.PIPE, check=True).stdout.decode("utf8")

def pack():
    files = inv()
    assert REQUIRED <= files.keys(), REQUIRED - files.keys()
    files.pop(SUMS, None)
    files.pop(ZIP, None)
    write(P / SUMS, "\n".join(digest + "  " + name for name, digest in sorted(files.items())))
    files[SUMS] = sha((P / SUMS).read_bytes())
    data = make_zip(files, lambda name: (P / name).read_bytes())
    (P / ZIP).write_bytes(data)
    files[ZIP] = sha(data)
    print(run_verifier(P), flush=True)
    assert files == inv(), "Package mutated during local verification"
    print("Archive", len(files), "files, ZIP bytes", len(data), "SHA-256", files[ZIP], flush=True)
    return files

def tidy(value, limit=300):
    if isinstance(value, (list, dict)):
        value = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return " ".join(str(value).split()).replace('"', "”")[:limit]

FIXED = {
    "review-index.md": ("CR-REVIEWS","guide","按送审时间列出精确输入、原始回执和工作进程状态"),
    "findings.md": ("CR-FINDINGS","record","未完成的核验和驳回原因"),
    "reproducibility.md": ("CR-COMPUTE","guide","符号与有理数计算、输入、版本及独立回读方法"),
    "replay-algebra.py": ("CR-REPLAY","archived","十三项计算离线复放"),
    "baseline.tsv": ("CR-BASELINE","manifest","冻结历史文件、行及 SHA-256"),
    "intro.md": ("CR-MAP","guide","本轮地图新增内容副本"),
    "README.md": (TAG, "paused", "交缝 Robin、整面压力与真实几何代价"),
    "problem.md": ("CR-PROBLEM", "open", "原题、术语与物理条件"),
    "prompt.txt": ("CR-INPUT", "archived", "阶段任务原始输入"),
    "physical-gap.md": ("CR-GAP", "open", "真实场与完整匹配之间的缺口"),
    "audit.md": ("CR-AUDIT", "scope", "独审原件、版本变更与反查"),
    "reading-guide.md": ("CR-GUIDE", "guide", "本轮证明依赖与阅读次序"),
    "work-log.md": ("CR-CLOCK", "record", "研究过程与实际墙钟记录"),
    "status.json": ("CR-STATE", "paused", "本轮终态及审核范围"),
    "verify-package.py": ("CR-VERIFY", "archived", "离线包核验程序"),
    "author-index.md": ("CR-AUTHOR-INDEX", "guide", "作者稿分组和版本导读"),
    "author-files.tsv": ("CR-AUTHOR-FILES", "manifest", "作者稿相对路径与来源清单"),
    SUMS: ("CR-CHECKSUMS", "manifest", "归档原件 SHA-256 校验清单"),
    ZIP: ("CR-ZIP", "archived", "交缝 Robin 阶段离线包"),
}

def verdict_text(value):
    return tidy(value, 80).lower() if value else ""

def review_fields(tag, info, files, read, superseded):
    """Missing verdicts, failed requests and pending work are never rejections."""
    mpath, vpath = tag + "/manuscript.md", tag + "/verification.json"
    info = info if isinstance(info, dict) else {}
    scope = tidy(info.get("title_zh") or tag)
    declared = verdict_text(info.get("verdict"))
    reported = ""
    if vpath in files:
        try:
            proof = json.loads(read(vpath))
        except (ValueError, UnicodeError):
            proof = {}
        if isinstance(proof, dict):
            reported = verdict_text(proof.get("verdict"))
    if reported and declared and {reported, declared} == {"correct", "wrong"}:
        raise ValueError("Conflicting verdicts for " + tag)
    if declared in ("correct", "wrong"):
        assert reported == declared, "Missing matching verification.json for " + tag
    # The stage status decides whether a verdict was accepted. An old response
    # left by an interrupted run must not override a pending or failed status.
    verdict = declared if declared in ("correct", "wrong") and reported == declared else ""
    if verdict == "correct":
        state = "superseded" if tag in superseded else "verified-scope-only"
        label = ("保留原回执，后续修订或范围限制见 audit.md"
                 if tag in superseded else "独审通过，仅限稿内范围")
    elif verdict == "wrong":
        state, label = "rejected", "独审驳回"
    else:
        state, label = "unverified", "无确定审核结论"
        reason = declared
        if reason:
            label += "（" + reason + "）"
    return {
        mpath: ("CR-" + tag, state, scope + "，" + label),
        vpath: ("CR-" + tag + "-V", "review" if verdict else "review-record",
                scope + "，Rethlas " + label),
    }

def file_key(name, read):
    if name.startswith("author/"):
        status = "superseded" if "-before-" in name else "research-draft"
        if status != "superseded" and name.endswith(("-index.md", "-guide.md")):
            status = "author-guide"
        title = ""
        if name.endswith(".md"):
            sample = read(name)[:8192].decode("utf-8-sig", errors="replace")
            match = re.search(r"^#{1,6}\s+(.+)$", sample, re.M)
            if match:
                title = tidy(match.group(1))
        return ("CR-author:" + name[len("author/"):], status, title or name)
    return (TAG + ":" + name, "archived", name)

def ledger_line(name, physical_line, obj):
    relative = name[len("native/"):-len(".jsonl")]
    kind = PurePosixPath(relative).name
    row = obj if isinstance(obj, dict) else {}
    r = row.get("record", row)
    if not isinstance(r, dict):
        r = {}
    state = r.get("state")
    state = state if isinstance(state, dict) else {}
    rid = r.get("id") or r.get("branch_id") or r.get("plan_id") or kind
    title = (r.get("title") or state.get("status") or r.get("event_type")
             or row.get("event_type") or r.get("goal") or kind)
    status = {
        "failed_paths": "failed", "proof_steps": "historical",
        "counterexamples": "intermediate-test", "toy_examples": "intermediate-test",
        "branch_states": "historical", "events": "record",
        "big_decisions": "record", "subgoals": "record",
    }.get(kind, "record")
    if kind == "branch_states" and state.get("status") == "paused_open":
        status = "paused"
    if kind == "verification_reports":
        verdict = verdict_text(r.get("verdict"))
        if r.get("endpoint") and verdict in ("correct", "wrong") and "verification_report" in r:
            title = "原生独审回执副本 " + verdict + " " + str(r.get("run_id") or "")
            status = "review-copy"
        elif r.get("endpoint") or "verification_report" in r:
            title = "未确认的原生审核记录 " + str(title)
            status = "review-record"
        else:
            title = "作者核对 · " + str(title)
            status = "author-check"
    key = "CR:" + relative + ":" + quote(tidy(rid, 90), safe="._-") + "@" + str(physical_line)
    related = r.get("plan_id") or r.get("branch_id") or TAG
    return (key, status, tidy(title, 220) or kind, tidy(related) or TAG,
            tidy(row.get("timestamp_utc") or r.get("timestamp_utc") or ""))

def native_entries(raw):
    # Preserve physical line numbers, including skipped blank lines. Events can
    # have no "record" wrapper and still require their own searchable entry.
    for n, data in enumerate(raw.split(b"\n"), 1):
        if data.strip():
            yield n, json.loads(data)

def index_rows(files, read):
    status = json.loads(read("status.json"))
    reviews = status.get("reviews") or {}
    tags = {p.partition("/")[0] for p in files if p.startswith("review-") and "/" in p}
    metadata = FIXED.copy()
    for tag in tags:
        metadata.update(review_fields(tag, reviews.get(tag), files, read, status.get("superseded") or ()))
    rows = []
    for name, digest in sorted(files.items()):
        path = PREFIX + "/" + safe_rel(name)
        key, state, title = metadata[name] if name in metadata else file_key(name, read)
        rows.append(["CB", key, state, path, "", tidy(title) or name, TAG, digest, "", ""])
        if name.startswith("native/") and name.endswith(".jsonl"):
            for n, obj in native_entries(read(name)):
                k, state, title, related, utc = ledger_line(name, n, obj)
                rows.append(["M", k, state, path, str(n), title, related, digest, "", utc])
    return rows

def parse_rows(raw):
    return list(csv.reader(io.StringIO(raw.decode("utf8")), delimiter="\t"))

def extend_index(old, rows):
    whole = parse_rows(old)
    assert whole[0] == HEADER and old.endswith(b"\n")
    previous = {r[1] for r in whole[1:]}
    keys = {r[1] for r in rows}
    assert len(keys) == len(rows) and not previous.intersection(keys)
    assert all(len(row) == len(HEADER) and all(not re.search(r'[\t\r\n"]', v) for v in row) for row in rows)
    extra = "".join("\t".join(r) + "\n" for r in rows).encode("utf8")
    assert parse_rows(extra) == rows
    return old + extra, len(whole) - 1 + len(rows)

def extend_map(old, intro):
    head, sep, tail = old.partition(OLD_ANCHOR.encode())
    assert sep and head.count(OLD_NAV.encode()) == 1 and ANCHOR.encode() not in old
    intro = intro.strip().lstrip("\ufeff").strip()
    assert intro, "Empty intro.md"
    marker = '<a id="' + ANCHOR + '"></a>'
    if marker not in intro:
        intro = marker + "\n" + intro
    assert intro.count(marker) == 1 and OLD_ANCHOR not in intro
    head = head.replace(OLD_NAV.encode(), (NAV + OLD_NAV).encode(), 1)
    return head + (intro + "\n\n").encode("utf8") + sep + tail

def check_links(files, intro, readme, preview=False):
    base_tree = None
    count = 0
    for name, body in (("map.md", intro), (PREFIX + "/README.md", readme)):
        for href in re.findall(r"\[[^\]\n]+\]\((<[^>\n]+>|(?:[^()\n]|\([^()\n]*\))+)\)", body):
            href = re.sub(r'\s+"[^"]*"$', "", href.strip()).strip("<>")
            url = urlsplit(href)
            if not url.path or url.scheme or url.netloc:
                continue
            link = unquote(url.path)
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), link)).lstrip("/")
            if path.startswith(PREFIX + "/"):
                rel = path[len(PREFIX) + 1:]
                if preview and rel in (ZIP, SUMS):
                    continue
                assert rel in files or any(p.startswith(rel + "/") for p in files), (name, href, path)
            elif path not in (PREFIX, "map.md", "map-index.tsv", "."):
                if base_tree is None:
                    raw = git("ls-tree", "-rzt", "--name-only", BASE)
                    base_tree = set(raw.decode("utf8").split("\0"))
                assert path in base_tree, (name, href, path)
            count += 1
    return count

def build(files, *, preview=False):
    intro = (D / "intro.md").read_text(encoding="utf-8-sig")
    read = lambda k: (P / k).read_bytes()
    guide = extend_map(base_map("map.md"), intro)
    old = base_map("map-index.tsv")
    rows = index_rows(files, read)
    updated, total = extend_index(old, rows)
    links = check_links(files, intro, read("README.md").decode("utf-8-sig"), preview)
    assert files == inv(), "Input changed while indexing"
    (D / "map.md").write_bytes(guide)
    (D / "map-index.tsv").write_bytes(updated)
    print("Appended", len(rows), "rows,", len(files), "files,", len(rows) - len(files),
          "native entries,", total, "total rows,", links, "links", flush=True)
    return len(rows), total, links

def snapshot(files=None):
    if files is None:
        files = inv()
    paths = {PREFIX + "/" + name: h for name, h in files.items()}
    paths.update({name: sha((D / name).read_bytes()) for name in MAP_HASH})
    return paths

def check_diff(tree, files, db="publish.git"):
    # -z protects UTF-8 paths from C quoting and other presentation settings.
    raw = git("diff-tree", "--no-renames", "--no-commit-id", "--name-status", "-r", "-z",
              BASE, tree, db=db)
    pieces = raw.rstrip(b"\0").decode("utf8").split("\0")
    expected = {(("M" if name in MAP_HASH else "A"), name) for name in files}
    assert len(pieces) == 2 * len(files)
    actual = set(zip(pieces[::2], pieces[1::2]))
    assert actual == expected, (actual - expected, expected - actual)

def candidate(files, added, total, links):
    """Create but do not push a single child of the pinned commit."""
    assert git("rev-parse", REF).decode().strip() == BASE
    paths = snapshot(files)
    assert paths == snapshot(), "Local files changed"
    assert all((D / p).stat().st_size < 100 * 1024 * 1024 for p in paths)
    env = {"GIT_INDEX_FILE": str(D / "publish.index")}
    git("read-tree", BASE, env=env)
    names = sorted(paths)
    ids = git("hash-object", "-w", "--no-filters", "--stdin-paths",
              cwd=D, env=env, data=("\n".join(names) + "\n").encode()).decode().splitlines()
    assert len(ids) == len(names) and all(re.fullmatch("[0-9a-f]{40}", s) for s in ids)
    listing = "".join("100644 " + oid + "\t" + key + "\0" for oid, key in zip(ids, names))
    git("update-index", "-z", "--index-info", env=env, data=listing.encode("utf8"))
    tree = git("write-tree", env=env).decode().strip()
    check_diff(tree, paths)
    assert paths == snapshot()
    previous = D / "candidate.json"
    if previous.is_file():
        prior = json.loads(previous.read_bytes())
        if (prior.get("tree"), prior.get("base"), prior.get("ref"), prior.get("files")) == (
                tree, BASE, REF, paths):
            c = prior.get("commit", "")
            assert re.fullmatch("[0-9a-f]{40}", c)
            assert git("rev-parse", c + "^{tree}").decode().strip() == tree
            assert git("show", "-s", "--format=%P", c).decode().strip() == BASE
            print("Reusing the exact unpublished candidate", c)
            return prior
    name = git("show", "-s", "--format=%an", BASE).decode().strip()
    email = git("show", "-s", "--format=%ae", BASE).decode().strip()
    msg = ("Archive crossing Robin tests and actual pressure descents for single-plane CB\n\n"
           "Preserve the author material, original reviews and limitations. "
           "Update the research map and append each native record. CB remains open and paused.\n")
    commit = git("-c", "user.name=" + name, "-c", "user.email=" + email, "commit-tree",
                 tree, "-p", BASE, data=msg.encode()).decode().strip()
    assert git("show", "-s", "--format=%P", commit).decode().strip() == BASE
    record = dict(commit=commit, base=BASE, tree=tree, ref=REF, archive_path=PREFIX,
                  archive_files=len(files), new_index_rows=added, total_index_rows=total,
                  navigation_links_checked=links, stage="INCOMPLETE — OPEN", files=paths)
    save("candidate.json", record)
    print("Local candidate only", commit, "tree", tree, len(paths), "files")
    return record

def load_candidate():
    record = json.loads((D / "candidate.json").read_bytes())
    assert (record["base"], record["ref"], record["archive_path"]) == (BASE, REF, PREFIX)
    assert all(re.fullmatch("[0-9a-f]{40}", record[key]) for key in ("commit", "tree"))
    for name, digest in record["files"].items():
        assert safe_rel(name) in MAP_HASH or name.startswith(PREFIX + "/")
        assert re.fullmatch("[0-9a-f]{64}", digest)
    assert set(MAP_HASH) | {PREFIX + "/" + v for v in REQUIRED | {SUMS, ZIP}} <= record["files"].keys()
    assert len(record["files"]) == record["archive_files"] + len(MAP_HASH)
    return record

def load_cold():
    candidate = load_candidate()
    src = json.loads((D / "independent-readback.json").read_bytes())
    assert (src["remote"], src["ref"], src["commit"], src["parent"], src["tree"]) == (
        SERVER, REF, candidate["commit"], BASE, candidate["tree"])
    assert {p: v["sha256"] for p, v in src["files"].items()} == candidate["files"]
    db = (D / src["readback_git"]).resolve()
    assert db.parent == D.resolve() and db.name.startswith("cold-fetch-")
    assert not (db / "objects/info/alternates").exists()
    assert git("rev-parse", src["commit"] + "^{tree}", db=db).decode().strip() == src["tree"]
    return src, db

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--draft", action="store_true", help="rebuild package and index only (default)")
    flags.add_argument("--preview", action="store_true", help="build maps only without a new ZIP")
    flags.add_argument("--candidate", action="store_true", help="also create one unpublished Git commit")
    options = parser.parse_args()
    files = inv() if options.preview else pack()
    counts = build(files, preview=options.preview)
    if options.candidate:
        from indexcheck_cr_20261221 import check
        check(draft=True)
        candidate(files, *counts)
