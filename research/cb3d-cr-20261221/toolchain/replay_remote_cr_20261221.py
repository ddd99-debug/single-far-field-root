"""Offline CR verification from cold GitHub bytes, or --draft for a local rehearsal.

The only package program invoked is the supplied verify-package.py. The proof,
review and work-log files are data. This script does not infer a mathematical verdict.
"""
import argparse
import json

import assemble_cr_20261221 as mt
from indexcheck_cr_20261221 import check
from inspect_cr_20261221 import inspect
import remote_tree_cr_20261221 as remote

def replay(*, draft=False):
    started = mt.now()
    if not draft:
        src, db = mt.load_cold()
        candidate = mt.load_candidate()
        commit = src["commit"]
        assert mt.git("show", "-s", "--format=%P", commit, db=db).decode().strip() == mt.BASE
        mt.check_diff(commit, candidate["files"], db)
        oids = remote.tree_oids(commit, candidate["files"], db)
        proof = remote.compare_files(db, oids, candidate["files"])
        assert proof == src["files"]
    index = check(draft=draft)
    archive = inspect(draft=draft)
    assert index["file_records"] == archive["files"] + 1
    if not draft:
        assert archive["commit"] == index["commit"] == commit
        assert archive["zip_sha256"] == candidate["files"][mt.PREFIX + "/" + mt.ZIP]
        assert index["new_rows"] == candidate["new_index_rows"]
        assert index["file_records"] == candidate["archive_files"]
        assert index["new_rows"] + index["old_rows"] == candidate["total_index_rows"]
    report = dict(started=started, finished=mt.now(), commit=index["commit"],
                  archive_files=index["file_records"], native_rows=index["native_records"],
                  new_rows=index["new_rows"], ledger_classification=index["ledger_classification"],
                  review_statuses=index["review_statuses"], zip_sha256=archive["zip_sha256"],
                  unpacked_files=archive["files"], contents_unchanged=True,
                  map_sha256=index["map_sha256"], index_sha256=index["index_sha256"])
    if not draft:
        report.update(verified_paths=len(proof), verified_bytes=sum(f["bytes"] for f in proof.values()),
                      readback_git=src["readback_git"], commit_url=mt.REPO+"/commit/"+commit,
                      map_url=mt.REPO+"/blob/"+commit+"/map.md#"+mt.ANCHOR,
                      guide_url=mt.REPO+"/blob/"+commit+"/"+mt.PREFIX+"/reading-guide.md")
    mt.save(("draft" if draft else "remote") + "-replayed.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true")
    replay(draft=parser.parse_args().draft)
