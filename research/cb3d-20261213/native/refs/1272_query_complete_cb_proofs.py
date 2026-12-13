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


def words(value):
    return set(re.findall(r"[^\W_]+", value.casefold()))


def title_match(terms, candidates):
    """Prefer a single complete title to keywords scattered through the document."""
    token_sets = [words(candidate) for candidate in candidates if candidate]
    if not token_sets or not terms.issubset(set().union(*token_sets)):
        return None
    direct = [len(tokens) - len(terms) for tokens in token_sets if terms <= tokens]
    return (0, min(direct)) if direct else (1, 0)


def show_title_matches(local, git, query, limit):
    terms = words(query)
    if not terms:
        return
    records = {}
    for key, path in local.execute("select digest,path from copies order by length(path),path"):
        record = records.setdefault(key, {"paths": [], "titles": []})
        record["paths"].append(path)
    for key, title in local.execute("select distinct digest,title from sections where title like '#%'"):
        if key in records:
            records[key]["titles"].append(title)
    hits = []
    for key, record in records.items():
        paths = record["paths"]
        names = [Path(path).stem for path in paths]
        score = title_match(terms, names + record["titles"])
        if score is None:
            continue
        refs = sorted(int(m.group(1)) for path in paths
                      if (m := re.search(r"/original\.refs/(\d+)_", path)))
        titles = [s for s in record["titles"] if terms <= words(s)]
        hit = dict(source="workspace-title", path=paths[0], refs=refs,
                   title=(titles or record["titles"] or names)[0], sha256=key)
        hits.append((score, min(refs, default=10**12), paths[0], hit))
    for *_, hit in sorted(hits, key=lambda row: row[:3])[:limit]:
        print(json.dumps(hit, ensure_ascii=False))

    groups = {}
    for oid, path, title in git.execute("""
        select i.raw_oid,i.path,b.heading from items i join blocks b on b.item_id=i.id
        where b.heading like '#%' order by i.id,b.start_line
    """):
        groups.setdefault((oid, path), []).append(title)
    hits = []
    for (oid, path), titles in groups.items():
        score = title_match(terms, [Path(path).stem] + titles)
        if score is None:
            continue
        matched = [s for s in titles if terms <= words(s)]
        hits.append((score, path, oid, (matched or titles)[0]))
    for _, path, oid, title in sorted(hits)[:limit]:
        print(json.dumps(dict(source="git-title", oid=oid, path=path, title=title),
                         ensure_ascii=False))


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("query", nargs="?", help="SQLite FTS5 expression")
    arg.add_argument("--limit", type=int, default=6)
    arg.add_argument("--refresh", action="store_true", help="scan live proofs and native receipts before searching")
    arg.add_argument("--titles", action="store_true",
                     help="find words across filenames and headings, including old numbered inputs")
    args = arg.parse_args()
    needs_index = not LOCAL_DB.exists()
    with sqlite3.connect(LOCAL_DB) as local:
        if args.refresh or needs_index:
            count, unique = refresh(local)
            print(f"local files {count}, distinct current payloads {unique}")
        if not args.query:
            return
        if args.titles:
            uri = "file:" + (ROOT / "proof-sections.sqlite").as_posix() + "?mode=ro"
            with sqlite3.connect(uri, uri=True) as git:
                show_title_matches(local, git, args.query, args.limit)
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

