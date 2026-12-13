"""Search original Git proof sections, local recovery texts, native references and reviews."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sqlite3

ROOT = Path(__file__).resolve().parent
REFS = ROOT / "upstream-rethlas/agents/generation/data/cb3d/original.refs"
BLUEPRINT = ROOT / "upstream-rethlas/agents/generation/results/cb3d/original/blueprint.md"
LOCAL_DB = ROOT / "local-cb-proof-sections.sqlite"
HEADING = re.compile(r"^#{1,6}\s+\S")


def documents():
    files = set(ROOT.glob("*.md")) | set(ROOT.glob("*/binding.json")) | {BLUEPRINT}
    files.update(f for f in REFS.iterdir() if f.is_file())
    return sorted(path for path in files if path.is_file())


def decoded_text(path, raw):
    if path.suffix.lower() == ".json":
        try:
            return json.dumps(json.loads(raw.decode("utf-8-sig")), ensure_ascii=False, indent=2)
        except (ValueError, UnicodeError):
            pass
    return raw.decode("utf-8-sig", errors="replace")


def sections(content):
    title = "(opening)"
    first = 1
    lines = content.splitlines()
    for i, line in enumerate(lines, 1):
        if HEADING.match(line) and i != first:
            yield first, title, "\n".join(lines[first - 1:i - 1])
            first = i
        if HEADING.match(line):
            title = line
    if first <= len(lines):
        yield first, title, "\n".join(lines[first - 1:])


def refresh(connection):
    connection.executescript("""
        create table if not exists bodies(digest text primary key);
        create table if not exists copies(path text primary key, digest text not null);
        create index if not exists by_digest on copies(digest);
        create virtual table if not exists sections using fts5(
            title, body, digest unindexed, first_line unindexed
        );
    """)
    paths = documents()
    refreshed = set()
    for path in paths:
        raw = path.read_bytes()
        key = hashlib.sha256(raw).hexdigest()
        relative = path.relative_to(ROOT).as_posix()
        refreshed.add(relative)
        existing = connection.execute("select 1 from bodies where digest=?", (key,)).fetchone()
        if not existing:
            text = decoded_text(path, raw)
            connection.execute("insert into bodies values (?)", (key,))
            connection.executemany("insert into sections values (?,?,?,?)",
                                   ((title, body, key, i) for i, title, body in sections(text)))
        connection.execute("insert into copies values (?,?) on conflict(path) do update set digest=excluded.digest",
                           (relative, key))
    stale = [row for row in connection.execute("select path from copies") if row[0] not in refreshed]
    connection.executemany("delete from copies where path=?", stale)
    connection.commit()
    return len(refreshed), connection.execute("select count(distinct digest) from copies").fetchone()[0]


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("query", nargs="?", help="SQLite FTS5 expression")
    arg.add_argument("--limit", type=int, default=6)
    arg.add_argument("--refresh", action="store_true", help="scan live proofs and native receipts before searching")
    args = arg.parse_args()
    needs_index = not LOCAL_DB.exists()
    with sqlite3.connect(LOCAL_DB) as local:
        if args.refresh or needs_index:
            count, unique = refresh(local)
            print(f"local files {count}, distinct current payloads {unique}")
        if not args.query:
            return
        for title, key, first, snippet in local.execute("""
            select title,digest,first_line,snippet(sections,1,'[',']',' ... ',22)
            from sections where sections match ?
            and exists(select 1 from copies c where c.digest=sections.digest)
            order by rank limit ?
        """, (args.query, args.limit)):
            copies = [r[0] for r in local.execute(
                "select path from copies where digest=? order by length(path),path", (key,))]
            print(json.dumps(dict(source="workspace", line=first, title=title, sha256=key,
                                  paths=copies, excerpt=snippet), ensure_ascii=False))
    uri = "file:" + (ROOT / "proof-sections.sqlite").as_posix() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as git:
        for oid, path, first, title, snippet in git.execute("""
            select i.raw_oid,i.path,b.start_line,b.heading,snippet(search,1,'[',']',' ... ',22)
            from search join blocks b on b.id=search.rowid join items i on i.id=b.item_id
            where search match ? order by rank limit ?
        """, (args.query, args.limit)):
            print(json.dumps(dict(source="git", oid=oid, path=path, line=first, title=title,
                                  excerpt=snippet), ensure_ascii=False))


if __name__ == "__main__":
    main()

