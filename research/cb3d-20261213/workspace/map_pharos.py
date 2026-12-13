"""Bind the final 3D Pharos catalogue to its frozen proof bodies and actual verifier returns."""

import hashlib
import json
import posixpath
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO = ROOT / "history.git"
REV = "c2fb6fdc56f5e53530de8ff9a8502481790ec644"
BASE = "research/PHAROS_CONNECTED_FOCUS_20261022T024743Z/paused-20261023t163013z/browse/3d"
FACT_LIST = BASE + "/accepted-facts/001.md"
RETURN_LIST = BASE + "/VERDICT_TABLE.md"


def git(*args):
    return subprocess.check_output(["git", "--git-dir", str(REPO), *args])


def resolve(source, target):
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), target))
    if not path.startswith("research/PHAROS_CONNECTED_FOCUS_"):
        raise ValueError((source, target))
    return path


def read(path):
    return git("show", REV + ":" + path)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def records():
    returns = []
    keyed = defaultdict(list)
    for line in read(RETURN_LIST).decode().splitlines():
        hit = re.match(r"\| (\d{8}T\d{6}Z_[0-9a-f]{12}) \| ([^| ]+) \| (\d+) \| (\d+) \| .*\]\(([^)]+)\) \|", line)
        if not hit:
            continue
        run, printed, errors, gaps, target = hit.groups()
        path = resolve(RETURN_LIST, target)
        blob = read(path)
        result = json.loads(blob)
        report = result["verification_report"]
        if printed != result["verdict"] or int(errors) != len(report["critical_errors"]) or int(gaps) != len(report["gaps"]):
            raise ValueError((run, path))
        row = dict(run=run, path=path, verdict=printed, critical_errors=int(errors), gaps=int(gaps),
                   blob=git_blob(blob), sha256=sha(blob), report_excerpt=report["summary"][:220])
        keyed[run.rsplit("_", 1)[1]].append(row)
        returns.append(row)
    facts = []
    for fid, target in re.findall(r"\[fact_graph/facts/([a-f0-9]{16})\.md\]\(([^)]+)\)", read(FACT_LIST).decode()):
        path = resolve(FACT_LIST, target)
        blob = read(path)
        normalized = blob.replace(b"\r\n", b"\n")
        body = normalized.decode()
        if "\nfact_id: " + fid + "\n" not in body:
            raise ValueError(fid)
        remaining = normalized.split(b"\n## statement\n", 1)[1]
        statement, proof_tail = remaining.split(b"\n## proof\n", 1)
        before, marker, last = proof_tail.rpartition(b"\n## intuition\n")
        has_footer = bool(marker and len(last) < 12_000 and not re.search(rb"^#{1,3} ", last, re.M))
        proof = before if has_footer else proof_tail
        if not statement.strip() or not proof.strip():
            raise ValueError("Empty proof or statement " + fid)
        variants = {"archive": statement, "trim": statement.strip(), "final_lf": statement.strip()+b"\n",
                    "final_blank": statement.strip()+b"\n\n"}
        matches = {}
        for variant, value in variants.items():
            digest = sha(value)
            for ret in keyed.get(digest[:12], []):
                key = ret["run"]
                if key not in matches:
                    matches[key] = dict(run=key, matched_statement_sha256=digest, newline_variant=variant,
                                        return_sha256=ret["sha256"], verdict=ret["verdict"])
                elif matches[key]["return_sha256"] != ret["sha256"]:
                    raise ValueError("Return content differs between copies " + key)
        parents = re.search(r"^predecessors: \[([^]]*)\]",body,re.M)
        title = re.search(r"^# (.+?)\s*$",statement.decode(),re.M)
        intro = last.decode().strip() if has_footer else ""
        facts.append(dict(id=fid, path=path, sha256=sha(blob), blob=git_blob(blob),
                          processed_statement_sha256=sha(statement), processed_proof_sha256=sha(proof),
                          statement_bytes=len(statement), proof_bytes=len(proof),
                          raw_file_is_authority=True, parsed_final_intuition=has_footer,
                          predecessors=re.findall(r"[a-f0-9]{16}",parents[1]) if parents else [],
                          heading=title[1] if title else "", intuition=intro,
                          statement_linked_returns=list(matches.values())))
    if len({f["id"] for f in facts}) != 78 or len(returns) != 101:
        raise ValueError((len(facts),len(returns)))
    return facts, returns


def main():
    facts, returns = records()
    variants = defaultdict(set)
    for ret in returns:
        variants[ret["run"]].add((ret["sha256"],ret["verdict"]))
    counts = Counter(r["verdict"] for r in returns)
    summary = dict(commit=REV, fact_catalogue=FACT_LIST, verification_catalogue=RETURN_LIST,
                   facts=len(facts), statement_bytes=sum(f["statement_bytes"] for f in facts),
                   proof_bytes=sum(f["proof_bytes"] for f in facts),
                   verifier_rows=len(returns), unique_runs=len(variants), unique_raw_returns=len({r["sha256"] for r in returns}),
                   verdicts_by_row=dict(counts), unique_runs_with_different_returns=[k for k,v in variants.items() if len(v)>1],
                   facts_with_statement_digest_match=sum(bool(f["statement_linked_returns"]) for f in facts),
                   scope="Frozen text and historical verifier attribution. A statement hash prefix is not a proof-input binding. Counts are not semantic reading credits.")
    destination = ROOT / "pharos-history.json"
    destination.write_text(json.dumps(dict(summary=summary,facts=facts,returns=returns),indent=2,ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

