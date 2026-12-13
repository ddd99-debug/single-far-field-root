"""Reconstruct historical native receipts by content, independently of folder names."""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import PurePosixPath

from map_rethlas_history import PREFIXES, ROOT, RUN, digest, from_git, structured


def normalized(value):
    return re.sub(r"\r+\n", "\n", value).replace("\r", "\n")


def read_json(data):
    try:
        return json.loads(data)
    except (ValueError, UnicodeError):
        return {}


def parse_prompt(raw):
    s = normalized(raw.decode("utf-8-sig"))
    match = re.match(r"Run_id:\s*(" + RUN.pattern + r")\.\s*Statement:\s?", s)
    if not match:
        return
    statement, marker, remainder = s[match.end():].partition(". Proof:\n")
    if not marker:
        return
    proof, marker, rest = remainder.rpartition("\n\nUse AGENTS.md to verify the above proof for the statement.")
    if marker and not rest.strip():
        return match.group(1), statement, proof


def main():
    catalog = json.loads((ROOT / "rethlas-history.json").read_bytes())
    db = sqlite3.connect("file:" + (ROOT / "history.sqlite").as_posix() + "?mode=ro", uri=True)
    selected, bindings, prompts = defaultdict(set), set(), set()
    req_oids = {o for r in catalog["requests"].values() for o, _ in r["files"]}
    ret_oids = {o for r in catalog["returns"].values() for o, _ in r["files"]}
    for oid, path in db.execute("select oid,path from path"):
        if not path.startswith(PREFIXES):
            continue
        name = PurePosixPath(path).name.lower()
        if name == "native_run_binding.json":
            bindings.add(oid)
        if "prompt" in name and name.endswith((".md", ".txt")):
            prompts.add(oid)
        if oid in bindings or oid in prompts or oid in req_oids or oid in ret_oids:
            selected[oid].add(path)
    receipt_data, hash_to_oid, parsed, requests, returns = {}, {}, {}, defaultdict(set), defaultdict(set)
    for oid, raw in from_git(selected):
        hash_to_oid[hashlib.sha256(raw).hexdigest()] = oid
        if oid in prompts:
            try:
                decoded = parse_prompt(raw)
            except UnicodeError:
                decoded = None
            if decoded:
                run, s, p = decoded
                parsed[oid] = (run, digest(s), digest(p))
        if oid in bindings:
            receipt_data[oid] = read_json(raw)
        if oid not in req_oids and oid not in ret_oids:
            continue
        for node in structured(read_json(raw)):
            s, p = node.get("statement"), node.get("proof")
            if isinstance(s, str) and isinstance(p, str):
                requests[oid].add((digest(normalized(s)), digest(normalized(p)), digest(s) + "/" + digest(p)))
            if node.get("verdict") not in ("correct", "wrong") or not isinstance(node.get("verification_report"), dict):
                continue
            core = dict(verdict=node["verdict"], verification_report=node["verification_report"],
                        repair_hints=node.get("repair_hints", ""))
            key = digest(json.dumps(core, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
            if key in catalog["returns"]:
                returns[oid].add(key)
    audited = {}
    for oid, rec in receipt_data.items():
        run = rec.get("run_id")
        if not isinstance(run, str) or not RUN.fullmatch(run):
            continue
        ref = [hash_to_oid.get(rec.get(key)) for key in
               ("request_sha256", "native_prompt_sha256", "native_verdict_sha256")]
        rq, pr, vr = ref
        payload = parsed.get(pr)
        matched = sorted(t for s, p, t in requests[rq] if payload and (run, s, p) == payload)
        recorded_verdict = rec.get("verdict", rec.get("observed_native_verdict"))
        reports = sorted(r for r in returns[vr] if catalog["returns"][r]["verdict"] == recorded_verdict)
        status = "three-hashes-and-full-prompt" if len(matched) == len(reports) == 1 else "unresolved"
        archived = dict(receipt_oid=oid, receipt_paths=sorted(selected[oid]), hash_bound_git_blobs=ref,
                        full_input_pairs=matched, report_bodies=reports, status=status)
        audited.setdefault(run, []).append(archived)
    complete = {run for run, rows in audited.items() if any(r["status"] != "unresolved" for r in rows)}
    verdicts = {catalog["returns"][r["report_bodies"][0]]["verdict"] for run in complete
                for r in audited[run] if r["status"] != "unresolved"}
    by_verdict = Counter()
    for run in complete:
        pairs = {(r["full_input_pairs"][0], r["report_bodies"][0]) for r in audited[run]
                 if r["status"] != "unresolved"}
        assert len(pairs) == 1, run
        by_verdict[catalog["returns"][next(iter(pairs))[1]]["verdict"]] += 1
    summary = dict(available_receipt_blobs=len(bindings), explicit_run_ids=len(audited),
                   full_native_prompt_texts=len(parsed), complete_unique_runs=len(complete),
                   complete_by_verdict=dict(by_verdict), observed_verdict_types=sorted(verdicts),
                   scope="Archives with native_run_binding.json, selected 3D Rethlas roots only. Three raw SHA-256 values must match the Git request, native prompt and terminal verdict. The complete original statement and proof must exactly reproduce the embedded prompt, with CRLF/CRCRLF normalization only. Local model and authentication metadata are not inferred.")
    out = {"summary": summary, "runs": audited}
    (ROOT / "rethlas-receipt-bindings.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                                                        encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
