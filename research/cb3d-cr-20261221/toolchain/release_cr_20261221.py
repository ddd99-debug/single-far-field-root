"""Preflight the pinned CR candidate. Without --push the remote branch is read only.

--push permits only the designated branch, exact pinned parent and candidate content.
--all also runs the cold GitHub fetch, index verification and archive reproduction.
"""
import argparse
import json
import assemble_cr_20261221 as mt
import remote_tree_cr_20261221 as remote

def release(push=False, full=False):
    r = mt.load_candidate()
    commit = r["commit"]
    assert mt.git("remote", "get-url", "origin").decode().strip() == mt.SERVER
    assert mt.git("remote", "get-url", "--push", "--all", "origin").decode().splitlines() == [mt.SERVER]
    assert mt.git("show", "-s", "--format=%P", commit).decode().strip() == mt.BASE
    assert mt.git("rev-parse", commit + "^{tree}").decode().strip() == r["tree"]
    local_ref = mt.git("rev-parse", mt.REF).decode().strip()
    assert local_ref in (mt.BASE, commit), local_ref
    assert mt.snapshot() == r["files"], "Prepared content changed after candidate assembly"
    mt.check_diff(commit, r["files"])
    mapping = remote.tree_oids(commit, r["files"], "publish.git")
    remote.compare_files("publish.git", mapping, r["files"])
    from indexcheck_cr_20261221 import check
    result = check(draft=True)
    assert (result["new_rows"], result["file_records"]) == (r["new_index_rows"], r["archive_files"])
    head = mt.remote_tip()
    if not push:
        assert not full
        print("Read-only preflight", mt.REF, "current", head, "candidate", commit)
        assert head in (mt.BASE, commit), "Unexpected remote branch tip"
        return
    if head == mt.BASE:
        print("Normal fast-forward to", commit, "on", mt.REF, flush=True)
        output = mt.git("-c", "push.followTags=false", "push", "--porcelain",
                        "origin", commit + ":" + mt.REF)
        print(output.decode("utf8", "replace"))
    else:
        assert head == commit, "Remote branch advanced. No push performed: " + head
        print("Remote branch already equals this candidate")
    assert mt.remote_tip() == commit
    local_ref = mt.git("rev-parse", mt.REF).decode().strip()
    if local_ref == mt.BASE:
        mt.git("update-ref", mt.REF, commit, mt.BASE)
    else:
        assert local_ref == commit, local_ref
    marker = dict(commit=commit, parent=mt.BASE, branch=mt.REF,
                  remote_head_verified_utc=mt.now(), check="branch_tip_only")
    mt.save("remote-head.json", marker)
    print(json.dumps(marker), flush=True)
    if full:
        remote.verify()
        from replay_remote_cr_20261221 import replay
        replay()
    else:
        print("Next run remote_tree_cr_20261221.py and replay_remote_cr_20261221.py")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--push", action="store_true", help="publish this one candidate")
    parser.add_argument("--all", action="store_true", help="with --push, include independent readback and replay")
    args = parser.parse_args()
    if args.all and not args.push:
        parser.error("--all requires --push")
    release(args.push, args.all)
