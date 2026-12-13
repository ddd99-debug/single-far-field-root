"""Index actual archived Rethlas S/P and verdict JSON in the original three-dimensional campaigns."""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import subprocess
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent
PREFIXES = ("research/SPRINT-10D-20260905/", "research/RETHLAS_CB_")
FILE = re.compile(r"(?:resp|verif|req|verdict|native.return|returned|fresh.return)", re.I)
NUM = re.compile(r"(?:req(?:uest)?|resp(?:onse)?)[_-]?(\d+)", re.I)
RUN = re.compile(r"\b\d{8}T\d{6}Z_[0-9a-f]{12}\b")


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def from_git(oids):
    reader = subprocess.Popen(["git", "--git-dir", str(ROOT / "history.git"), "cat-file", "--batch"],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for oid in sorted(oids):
            reader.stdin.write((oid + "\n").encode())
            reader.stdin.flush()
            returned, typ, size = reader.stdout.readline().split()
            assert returned.decode() == oid and typ == b"blob"
            data = reader.stdout.read(int(size))
            assert len(data) == int(size) and reader.stdout.read(1) == b"\n"
            yield oid, data
    finally:
        reader.stdin.close()
        reader.stdout.close()
        reader.wait()


def structured(value):
    """Traverse saved tool envelopes; freeform summaries and binding labels are not verdicts."""
    if not isinstance(value, dict):
        return
    yield value
    for key in ("structuredContent", "result", "response", "body", "request", "payload", "arguments"):
        child = value.get(key)
        if isinstance(child, str) and child.lstrip().startswith("{"):
            try:
                child = json.loads(child)
            except ValueError:
                continue
        if isinstance(child, dict):
            yield from structured(child)
    for content in value.get("content", []) if isinstance(value.get("content"), list) else []:
        if isinstance(content, dict) and content.get("type") == "text":
            raw = content.get("text", "")
            if isinstance(raw, str) and raw.lstrip().startswith("{"):
                try:
                    yield from structured(json.loads(raw))
                except ValueError:
                    continue


def main():
    db = sqlite3.connect("file:" + (ROOT / "history.sqlite").as_posix() + "?mode=ro", uri=True)
    selected = defaultdict(list)
    for oid, path in db.execute("select oid,path from path"):
        name = PurePosixPath(path).name
        if path.startswith(PREFIXES) and name.endswith(".json") and FILE.search(name):
            selected[oid].append(path)
    requests, reports = {}, {}
    reqdirs = defaultdict(set)
    by_statement = defaultdict(set)
    unreadable = 0
    for oid, raw in from_git(selected):
        try:
            obj = json.loads(raw)
        except (ValueError, UnicodeError):
            unreadable += 1
            continue
        for node in structured(obj):
            st, pr = node.get("statement"), node.get("proof")
            if isinstance(st, str) and st.strip() and isinstance(pr, str) and pr.strip():
                ss, ps = digest(st), digest(pr)
                key = ss + "/" + ps
                rec = requests.setdefault(key, dict(statement_sha256=ss, proof_sha256=ps, files=set(),
                                                     title=st.strip().splitlines()[0][:200]))
                by_statement[ss].add(key)
                for path in selected[oid]:
                    rec["files"].add((oid, path))
                    reqdirs[str(PurePosixPath(path).parent)].add(key)
            vr = node.get("verification_report")
            verdict = node.get("verdict")
            if not isinstance(vr, dict) or verdict not in ("correct", "wrong"):
                continue
            if not isinstance(vr.get("summary"), str) or not all(isinstance(vr.get(n), list)
                                                               for n in ("gaps", "critical_errors")):
                continue
            core = dict(verdict=verdict, verification_report=vr, repair_hints=node.get("repair_hints", ""))
            signature = digest(json.dumps(core, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
            rec = reports.setdefault(signature, dict(verdict=verdict, gaps=len(vr["gaps"]),
                                                    errors=len(vr["critical_errors"]), files=set(),
                                                    echoed_statements=set(), named_runs=set(),
                                                    summary=vr["summary"][:360]))
            for path in selected[oid]:
                rec["files"].add((oid, path))
                rec["named_runs"].update(RUN.findall(path))
            for key in ("run_id", "verification_id"):
                if isinstance(node.get(key), str):
                    rec["named_runs"].update(RUN.findall(node[key]))
            if isinstance(st, str) and st.strip():
                rec["echoed_statements"].add(digest(st))
    for status in reports.values():
        matched = set().union(*(by_statement[s] for s in status["echoed_statements"]))
        local = set()
        for _, path in status["files"]:
            parent = str(PurePosixPath(path).parent)
            mm = NUM.search(PurePosixPath(path).name)
            for key in reqdirs[parent]:
                for _, rqpath in requests[key]["files"]:
                    preq = PurePosixPath(rqpath)
                    if str(preq.parent) != parent:
                        continue
                    mr = NUM.search(preq.name)
                    if not mm or not mr or int(mm.group(1)) == int(mr.group(1)):
                        local.add(key)
        if status["echoed_statements"]:
            choices = (matched & local) or matched
            relation = "echoed-statement/unique-stored-proof" if len(choices) == 1 else "echoed-statement/ambiguous-or-missing-proof"
        else:
            choices = local
            relation = "same-directory-numbered-candidate" if len(choices) == 1 else "no-unique-local-packet"
        status.update(request_candidates=sorted(choices), request_relation=relation)
    def freeze(table):
        for rec in table.values():
            for key, value in list(rec.items()):
                if isinstance(value, set):
                    rec[key] = sorted(value)
        return table
    summary = dict(selected_git_blobs=len(selected), selected_path_blob_aliases=sum(map(len, selected.values())),
                   non_json_candidate_blobs=unreadable, distinct_exact_request_pairs=len(requests),
                   distinct_semantic_return_bodies=len(reports),
                   return_bodies_by_verdict=dict(Counter(v["verdict"] for v in reports.values())),
                   association=dict(Counter(v["request_relation"] for v in reports.values())),
                   prefixes=PREFIXES,
                   scope="Branch-tip primary JSON artifacts in the specified roots. Counts are distinct text/packet identities, not run counts, new theorems or full-chain review. Path co-location alone is never labeled a wire-proof binding. Pharos is separately bound.")
    output=dict(summary=summary, requests=freeze(requests), returns=freeze(reports))
    (ROOT / "rethlas-history.json").write_bytes((json.dumps(output, ensure_ascii=False, indent=2)+"\n").encode())
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
