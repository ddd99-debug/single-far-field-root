"""Verify preservation of the frozen maps, per-file rows and all physical JSONL lines."""
import argparse
from collections import Counter
import json
from pathlib import PurePosixPath

import assemble_cr_20261221 as mt

def check_content(paths, read):
    files = {p: h for p, h in paths.items() if p.startswith(mt.PREFIX + "/")}
    assert len(files) + 2 == len(paths)
    full = read("map-index.tsv")
    old = mt.base_map("map-index.tsv")
    assert full.startswith(old), "The previous index changed"
    old_rows = mt.parse_rows(old)
    extra = mt.parse_rows(full[len(old):])
    assert old_rows[0] == mt.HEADER
    assert all(len(row) == len(mt.HEADER) for row in extra)
    assert {r[1] for r in old_rows}.isdisjoint(r[1] for r in extra)
    assert len({r[1] for r in extra}) == len(extra)
    visible = {}
    native = {}
    groups = Counter()
    events = 0
    ledger = mt.PREFIX + "/native/"
    for path in files:
        if not path.startswith(ledger) or not path.endswith(".jsonl"):
            continue
        for i, line in enumerate(read(path).split(b"\n"), 1):
            if line.strip():
                item = json.loads(line)
                native[(path, i)] = item
                events += int(isinstance(item, dict) and "event_type" in item and "record" not in item)
    ledger_count = len(native)
    for group, key, state, path, idx, title, rel, digest, commit, utc in extra:
        assert path in files and digest == files[path] and title and key and not commit, path
        if group == "CB":
            assert not idx and not utc and path not in visible
            visible[path] = state
        else:
            assert group == "M" and key.startswith("CR:") and idx.isdigit()
            i = int(idx)
            obj = native.pop((path, i))
            item = obj if isinstance(obj, dict) else {}
            wrapped = item.get("record")
            timestamp = item.get("timestamp_utc") or (wrapped.get("timestamp_utc") if isinstance(wrapped, dict) else "")
            assert mt.tidy(timestamp or "") == utc, (path, i)
            assert key.endswith("@" + str(i)) and key.startswith(
                "CR:" + path[len(ledger):-len(".jsonl")] + ":"), (path, i)
            if PurePosixPath(path).name == "failed_paths.jsonl":
                assert state == "failed"
            groups[state] += 1
    assert not native, list(native)[:5]
    assert set(files) == set(visible)
    status = json.loads(read(mt.PREFIX + "/status.json"))
    reviews = status.get("reviews") or {}
    states = Counter()
    for path, state in visible.items():
        rel = path[len(mt.PREFIX)+1:]
        if not (rel.startswith("review-") and rel.endswith("/manuscript.md") and rel.count("/") == 1):
            continue
        tag = rel.partition("/")[0]
        info = reviews.get(tag) or {}
        declared = mt.verdict_text(info.get("verdict"))
        vpath = mt.PREFIX + "/" + tag + "/verification.json"
        reported = ""
        if vpath in files:
            try:
                result = json.loads(read(vpath))
            except (ValueError, UnicodeError):
                result = {}
            if isinstance(result, dict):
                reported = mt.verdict_text(result.get("verdict"))
        if declared in ("correct", "wrong"):
            assert reported == declared, (tag, reported, declared)
        if declared == "wrong":
            assert state == "rejected"
        elif declared == "correct":
            assert state == ("superseded" if tag in (status.get("superseded") or ()) else "verified-scope-only")
        else:
            assert state == "unverified", (tag, state)
        states[state] += 1
    old_guide = mt.base_map("map.md")
    guide = read("map.md")
    marker = ('<a id="' + mt.ANCHOR + '"></a>').encode()
    previous = mt.OLD_ANCHOR.encode()
    assert guide.count(marker) == guide.count(previous) == 1
    start, tail = old_guide.split(previous, 1)
    nav, section = guide.split(marker, 1)
    body, old_tail = section.split(previous, 1)
    assert nav == start.replace(mt.OLD_NAV.encode(), (mt.NAV + mt.OLD_NAV).encode(), 1)
    assert tail == old_tail and nav.count(("#" + mt.ANCHOR).encode()) == 1
    relfiles = {n[len(mt.PREFIX)+1:]: h for n, h in files.items()}
    links = mt.check_links(relfiles, body.decode(), read(mt.PREFIX + "/README.md").decode("utf-8-sig"))
    assert mt.sha(guide) == paths["map.md"] and mt.sha(full) == paths["map-index.tsv"]
    return dict(old_rows=len(old_rows)-1, old_rows_preserved=True, old_guide_tail_preserved=True,
                new_rows=len(extra), file_records=len(files), native_records=ledger_count,
                native_unwrapped_events=events, ledger_classification=dict(groups), review_statuses=dict(states),
                links_checked=links, map_sha256=mt.sha(guide), index_sha256=mt.sha(full))

def check(*, draft=False):
    if draft:
        paths = mt.snapshot()
        source = "unpublished"
        def read(name):
            content = (mt.D / name).read_bytes()
            assert mt.sha(content) == paths[name], name
            return content
    else:
        from remote_tree_cr_20261221 import batch_blobs
        src, store = mt.load_cold()
        source = src["commit"]
        paths = {name: p["sha256"] for name, p in src["files"].items()}
        blobs = batch_blobs(store, {p["oid"] for p in src["files"].values()})
        def read(name):
            content = blobs[src["files"][name]["oid"]]
            assert mt.sha(content) == paths[name], name
            return content
    result = check_content(paths, read)
    result.update(commit=source, verified_utc=mt.now())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not draft:
        mt.save("remote-maps-verified.json", result)
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true", help="check local maps instead of verified remote bytes")
    check(draft=parser.parse_args().draft)
