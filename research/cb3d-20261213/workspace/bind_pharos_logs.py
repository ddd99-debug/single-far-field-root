"""Read the native Pharos prompts and distinguish input-level bindings from table duplicates."""

import gzip
import json
import re
from collections import Counter
from pathlib import Path

from map_pharos import BASE, ROOT, REV, read, sha


def stored(entry):
    data = read(entry["repository_path"])
    if len(data) != entry["stored_bytes"] or sha(data) != entry["stored_sha256"]:
        raise ValueError(entry["logical_path"])
    if entry["encoding"] == "gzip":
        data = gzip.decompress(data)
    elif entry["encoding"] != "identity":
        raise ValueError(entry["encoding"])
    if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
        raise ValueError("Logical bytes differ " + entry["logical_path"])
    return data


def native_input(log, run):
    header = re.search(rb"Run_id: " + run.encode() + rb"\. Statement: ", log)
    if not header:
        return None
    tail = log[header.end():]
    cut = re.search(rb"\. Proof:\r?\n", tail)
    if not cut:
        return None
    after = tail[cut.end():]
    end = re.search(rb"\r?\n\r?\nUse AGENTS\.md to verify the above proof", after)
    if not end:
        return None
    return tail[:cut.start()], after[:end.start()]


def main():
    catalogue = json.loads((ROOT / "pharos-history.json").read_text("utf-8"))
    manifest = json.loads(read(BASE.rsplit("/browse/", 1)[0]+"/MANIFEST.json"))
    project = "projects/cb-uniqueness-20261010t153933z/"
    entries = {e["logical_path"][len(project):]:e for e in manifest["entries"]
               if e["logical_path"].startswith(project)}
    by_run = {r["run"]:r for r in catalogue["returns"]}
    facts = {r["run"]:f for f in catalogue["facts"] for r in f["statement_linked_returns"]
             if r["verdict"] == "correct"}
    rows=[]
    for run, returned in sorted(by_run.items()):
        entry = entries.get("verifier/runs/"+run+"/log.md")
        if not entry:
            rows.append(dict(run=run, verdict=returned["verdict"], binding="canonical-log-missing"))
            continue
        data = stored(entry)
        parsed = native_input(data,run)
        row = dict(run=run, verdict=returned["verdict"], return_sha256=returned["sha256"],
                   log_path=entry["repository_path"], log_sha256=entry["sha256"])
        if not parsed:
            row["binding"]="prompt-delimiters-unmatched"
        else:
            statement, proof = parsed
            row.update(statement_sha256=sha(statement), proof_sha256=sha(proof),
                       statement_bytes=len(statement), proof_bytes=len(proof),
                       run_prefix_matches_statement=sha(statement)[:12]==run.rsplit("_",1)[1])
            if run in facts:
                f=facts[run]
                wire=(ROOT/"pharos"/"facts"/(f["id"]+".md")).read_bytes()
                st,suffix=wire.split(b"\n## statement\n",1)[1].split(b"\n## proof\n",1)
                row["fact_id"]=f["id"]
                row["source_statement_exact_ignoring_outer_whitespace"]=st.strip()==statement.strip()
                # Locate the WHOLE native proof before any optional final intuition.
                cleaned_proof=proof.strip()
                start=len(suffix)-len(suffix.lstrip())
                prefix_equal=suffix[start:].startswith(cleaned_proof)
                leftover=suffix[start+len(cleaned_proof):].strip() if prefix_equal else b""
                canonical_end=not leftover or leftover.startswith(b"## intuition\n")
                row["whole_native_proof_in_fact_section"]=bool(cleaned_proof and prefix_equal and canonical_end)
                row["proof_comparison"]="original bytes, outer whitespace removed"
                if not row["whole_native_proof_in_fact_section"]:
                    source=suffix.replace(b"\r\n",b"\n").lstrip()
                    norm=cleaned_proof.replace(b"\r\n",b"\n")
                    rem=source[len(norm):].strip()
                    if norm and source.startswith(norm) and (not rem or rem.startswith(b"## intuition\n")):
                        row["whole_native_proof_in_fact_section"]=True
                        row["proof_comparison"]="CRLF converted to LF, outer whitespace removed"
                row["binding"]="complete-prompt-and-fact" if (row["source_statement_exact_ignoring_outer_whitespace"]
                                     and row["whole_native_proof_in_fact_section"]
                                     and row["run_prefix_matches_statement"]) else "inspect-byte-difference"
            else:
                row["binding"]="actual-rejected-prompt" if row["run_prefix_matches_statement"] else "inspect-rejected-prefix"
        rows.append(row)
    summary=dict(commit=REV, manifest_3d_files=len(entries),
                 logical_3d_content_hashes=len({e["sha256"] for e in entries.values()}),
                 native_unique_verdicts=dict(Counter(r["verdict"] for r in rows)),
                 bindings=dict(Counter(r["binding"] for r in rows)),
                 scope="Binding whole historical native prompt and terminal artifact, independent of truth or validity beyond the submitted scope.")
    (ROOT/"pharos-prompt-bindings.json").write_text(json.dumps(dict(summary=summary,runs=rows),indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
    for row in rows:
        if row["binding"] not in {"complete-prompt-and-fact","actual-rejected-prompt"}:
            print(row["run"],row.get("fact_id"),row["binding"])


if __name__=="__main__":
    main()

