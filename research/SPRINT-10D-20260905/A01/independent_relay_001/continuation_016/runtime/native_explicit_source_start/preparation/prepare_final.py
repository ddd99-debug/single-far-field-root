"""Private exact preparation only. No staging, native/model call, or math execution."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, ast, copy, difflib, hashlib, json, re, sys
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
B = Path(r"G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001")
D = B / ".runtime/c016_explicit_prep_001"
W = B / ".runtime/generation"
A = B / ".runtime/c016_residual_prep_002"
P = D / "payload"
OLD = "relay001/continuation_016_endpoint_residual"
PID = "relay001/continuation_016_explicit_source"
OR = A / "payload/data" / (OLD + ".refs")
N = W / "results" / OLD
L = W / "logs" / OLD
REFREL = "data/" + PID + ".refs"
REF = P / REFREL
DELIM = b"## New matching native task: independent continuation research"
CANON = B / "continuation_016/inputs/ORIGINAL_PROBLEM.md"
H = lambda raw: hashlib.sha256(raw).hexdigest()
def jb(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
def wb(path, raw):
    assert path.resolve().is_relative_to(D.resolve()), path
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(raw)
    assert path.read_bytes() == raw
def sj(path):
    return json.loads(path.read_bytes())
def row(path):
    raw = path.read_bytes()
    return {"path": str(path), "bytes": len(raw), "sha256": H(raw)}
def final_author_file(name, old, new):
    p = D / name
    raw = p.read_bytes()
    wb(D / "drafts" / name, raw)
    txt = raw.decode("utf-8")
    assert txt.count(old) == 1
    out = txt.replace(old, new).encode("utf-8")
    p.write_bytes(out)
    assert p.read_bytes() == out
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    args = ap.parse_args()
    if not args.prepare:
        raise SystemExit("Preparation script only; root-authorized private --prepare required. Never stages or launches.")
    assert Path(__file__).resolve() == D / "prepare_final.py"
    assert not P.exists(), "Never overwrite an existing private payload."
    for path in [W/"data"/(PID+".md"), W/"data"/(PID+".refs"),
                 W/"logs"/PID, W/"results"/PID, W/"memory"/PID]:
        assert not path.exists(), path
    status_raw = (L/"run_status.json").read_bytes()
    status = json.loads(status_raw)
    assert status["problem_id"] == OLD and status["state"] == "terminal"
    assert status["exit_code"] == 0
    assert status["started_at_utc"] == "2026-09-10T18:19:22.5371378Z"
    assert status["finished_at_utc"] == "2026-09-10T18:50:55.3900868Z"
    oldbind = sj(OR/"REFS_BINDINGS.json")
    oldinput_path = A/"payload/data"/(OLD+".md")
    oldinput = oldinput_path.read_bytes()
    canonical = CANON.read_bytes()
    assert H(canonical) == "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
    assert oldinput.split(DELIM)[0] == canonical+b"\n\n"
    assert H(oldinput) == status["input_sha256"]
    assert H((OR/"REFS_BINDINGS.json").read_bytes()) == status["refs_bindings_sha256"]
    assert (N/"ORIGINAL_TASK.md").read_bytes() == oldinput
    assert H((W/"AGENTS.md").read_bytes()) == "8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8"
    architecture = [
        (A/"prepare_final.py", "prepare_previous.py"),
        (A/"stage_once.py", "stage_previous.py"),
        (A/"payload/logs"/OLD/"preparation/launch.ps1", "launch_previous.ps1"),
        (A/"payload/logs"/OLD/"preparation/LAUNCH_CONFIG.json", "config_previous.json"),
        (oldinput_path, "input_previous.md"),
        (OR/"REFS_BINDINGS.json", "refs_previous.json"),
        (OR/"CHECKSUMS.sha256", "refs_previous.sha256"),
        (W/"AGENTS.md", "generation_AGENTS.md"),
        (CANON, "ORIGINAL_PROBLEM.md"),
    ]
    archrows = []
    for source, name in architecture:
        raw = source.read_bytes()
        wb(D/"arch"/name, raw)
        archrows.append({**row(source), "snapshot": "arch/"+name})
    wb(D/"ARCHITECTURE_BINDING.json", jb(archrows))
    wb(D/"ROOT_REPORTED_TERMINAL.json", jb({
        "scope": "Parent-message attribution plus direct final run_status byte read; not a raw root tool capture or independent gate audit.",
        "root_reported_outer_session": 82787, "root_reported_terminal_chunk": "73b6fd",
        "root_reported_exit_code": 0, "predecessor": OLD,
        "run_status_source": row(L/"run_status.json"),
        "directly_read_status": status,
        "new_lane": PID, "new_lane_started": False,
        "read_permission": "Root supplied terminal and final owned-file list before these new result snapshots.",
    }))
    sources = []
    def add(source, relative, role, group):
        raw = source.read_bytes()
        wb(REF/relative, raw)
        r = {"source_path": str(source), "staged_relative_path": relative,
             "staged_workspace_path": REFREL+"/"+relative, "bytes": len(raw),
             "sha256": H(raw), "complete_original_byte_copy": True,
             "role": role, "group": group, "source_origin_paths_provenance_only": True}
        sources.append(r)
        return r
    older = oldbind["selected_complete_original_references"]
    assert len(older) == 174 and sum(r["bytes"] for r in older) == 2077352
    for r in older:
        source = OR/r["staged_relative_path"]
        raw = source.read_bytes()
        assert len(raw) == r["bytes"] and H(raw) == r["sha256"], source
        add(source, r["staged_relative_path"], "Complete unchanged older source, available on demand; source status is not a premise.", "older_174")
    result_names = [
        "blueprint.md", "PROOF_NEW.md", "SOURCE_AUDIT.md", "METHOD.md",
        "RESULT.md", "RESUME.md", "RETRIEVAL_SCOPE.md", "SOURCE_BINDINGS.json",
        "STATE_DELTA.json", "exact_checks.py", "certify_blocks.py",
        "prepare_and_run.py", "finalize_packet.py", "CHECKSUMS.sha256",
        "PACKAGE_CHECK.json", "SEAL.json", "ORIGINAL_TASK.md",
        "INITIAL_ASSESSMENT.md", "DEPENDENCY_GRAPH.mmd",
    ]
    assert {p.name for p in N.iterdir() if p.is_file()} == set(result_names)
    for name in result_names:
        add(N/name, "new/"+name, "Complete final predecessor owned source/proof/code/provenance; AUTHOR checkpoint, not acceptance.", "new_terminal")
    arcpaths = sorted(p for p in (N/"archive").rglob("*") if p.is_file())
    assert {p.relative_to(N/"archive").as_posix() for p in arcpaths} == {
        "certify_blocks.adaptation.diff", "certify_blocks.original.py"}
    for path in arcpaths:
        add(path, "new/ar/"+path.relative_to(N/"archive").as_posix(),
            "Original computation code or exact actual adaptation preserved separately.", "new_archive")
    log_names = [
        "block_02_certificate.json", "exact_checks.stdout.json", "exact_checks.stderr.txt",
        "exact_checks_execution.json", "m02_execution.json", "m02.stdout.txt",
        "m02.stderr.txt", "packet_build.stdout.json", "packet_build.stderr.txt",
        "run_status.json", "final.md",
    ]
    for name in log_names:
        add(L/name, "new/logs/"+name,
            "Complete actual owned report/stdout/stderr or terminal record. No math rerun here.", "new_reports")
    for name in ["PROOF.md", "PROOF_v1.md"]:
        add(B/"continuation_016/root_tangential_borel"/name, "authors/tangent/"+name,
            "Root AUTHOR theorem (final PROOF) or preserved superseded prose version (v1); conditional exterior lower is not proved for Psi1.", "tangent_author")
    assert H((REF/"authors/tangent/PROOF.md").read_bytes()) == "aaf98a8d00056736984dc3b6d29029ec3475a0701fbbca45efb1cca054ab1272"
    orders = B/".runtime/c016_all_orders_countertest_001"
    for path in sorted(p for p in orders.rglob("*") if p.is_file()):
        add(path, "authors/all_orders/"+path.relative_to(orders).as_posix(),
            "Complete AUTHOR all-orders countertest and its original scope/source/code provenance; not an actual-source example.", "all_orders_author")
    assert len({r["staged_relative_path"] for r in sources}) == len(sources)

    # Actual source/output version checks. These read saved reports; no computation is rerun.
    c0 = (N/"archive/certify_blocks.original.py").read_bytes()
    c1 = (N/"certify_blocks.py").read_bytes()
    before = b"logs/relay001/continuation_016_mellin_borel/block_"
    after = b"logs/relay001/continuation_016_endpoint_residual/block_"
    assert c0.count(before) == 1 and c0.replace(before, after) == c1
    cert = sj(L/"block_02_certificate.json")
    m02 = sj(L/"m02_execution.json")
    exc = sj(L/"exact_checks_execution.json")
    assert cert["source_sha256"] == H(c1) == m02["adapted_sha256"]
    assert m02["original_sha256"] == H(c0) and m02["returncode"] == 0
    for report, prefix in [(m02, "m02"), (exc, "exact_checks")]:
        stdout = L/(prefix+".stdout."+("json" if prefix=="exact_checks" else "txt"))
        stderr = L/(prefix+".stderr.txt")
        assert report["stdout_sha256"] == H(stdout.read_bytes())
        assert report["stderr_sha256"] == H(stderr.read_bytes())
    assert exc["source_sha256"] == H((N/"exact_checks.py").read_bytes()) and exc["returncode"] == 0
    assert len(c0) == 8669 and len(c1) == 8674
    upstream_binding = sj(N/"SOURCE_BINDINGS.json")
    by_old_workspace = {
        "data/"+OLD+".refs/"+r["staged_relative_path"]: r for r in sources if r["group"]=="older_174"
    }
    closure = []
    for br in upstream_binding["sources"]:
        source_rel = br["path"]
        if source_rel in by_old_workspace:
            rr = by_old_workspace[source_rel]
            assert (br["bytes"], br["sha256"]) == (rr["bytes"], rr["sha256"])
            closure.append({"original_binding_path": source_rel, "matching_copy": rr["staged_relative_path"],
                            "sha256": br["sha256"], "kind": "complete_older_source"})
        elif source_rel in ["AGENTS.md", "data/"+OLD+".md"]:
            checkraw = (W/"AGENTS.md").read_bytes() if source_rel=="AGENTS.md" else oldinput
            assert (len(checkraw), H(checkraw)) == (br["bytes"], br["sha256"])
            closure.append({"original_binding_path": source_rel, "matching_copy": "new/ORIGINAL_TASK.md" if source_rel!="AGENTS.md" else "actual workspace AGENTS.md",
                            "sha256": br["sha256"], "kind": "historical_task_or_workspace_contract"})
        elif source_rel in ["data/"+OLD+".refs/LANE_OBJECTIVE.md", "data/"+OLD+".refs/REFERENCE_SCOPE.md"]:
            name = source_rel.rsplit("/",1)[1]
            source = OR/name
            assert (source.stat().st_size, H(source.read_bytes())) == (br["bytes"], br["sha256"])
            rr = add(source, "new/input/"+name, "Complete predecessor task prose for provenance; current LANE_OBJECTIVE controls.", "new_input_provenance")
            closure.append({"original_binding_path": source_rel, "matching_copy": rr["staged_relative_path"],
                            "sha256": br["sha256"], "kind": "historical_task_prose"})
        else:
            raise AssertionError(("Missing original complete bound dependency", source_rel))
    for eq in upstream_binding["checked_duplicate_bindings"]:
        left = by_old_workspace[eq["read_source"]]
        right = by_old_workspace[eq["bound_copy"]]
        assert left["sha256"] == right["sha256"] == eq["sha256"]
    wb(D/"DEPENDENCY_COPY_CHECK.json", jb({"sources": closure,
        "checked_duplicate_pairs": upstream_binding["checked_duplicate_bindings"],
        "scope": "Byte presence and original source binding only, not mathematics or native read order."}))

    # Verify selected original seal entries without opening omitted memory/retrieval/raw logs.
    sealed = {}
    for line in (N/"CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        if line:
            hh, pp = line.split("  ", 1)
            assert re.fullmatch("[0-9a-f]{64}", hh)
            sealed[pp] = hh
    seal_checked, seal_uncovered = [], []
    for r in sources:
        sp = Path(r["source_path"])
        if sp.is_relative_to(N) or sp.is_relative_to(L):
            rr = sp.relative_to(W).as_posix()
            if rr in sealed:
                assert sealed[rr] == r["sha256"]
                seal_checked.append(rr)
            else:
                seal_uncovered.append(rr)
    omitted = [{"path": pp, "sha256": hh, "reason": "Original seal scope outside selected complete owned reference bytes; not opened for this preparation."}
               for pp, hh in sealed.items() if pp not in seal_checked]
    wb(D/"FINAL_SOURCE_CHECK.json", jb({
        "source_seal": row(N/"CHECKSUMS.sha256"),
        "selected_entries_verified_against_native_seal": seal_checked,
        "selected_runtime_or_self_checksum_entries_bound_directly": seal_uncovered,
        "original_seal_entries_not_copied": omitted,
        "final_code_original_bytes": len(c0), "final_code_adapted_bytes": len(c1),
        "only_code_adaptation": {"old": before.decode(), "new": after.decode(), "count": 1},
        "original_code_sha256": H(c0), "final_code_sha256": H(c1),
        "m02_complete_report_sha256": H((L/"block_02_certificate.json").read_bytes()),
        "exact_check_code_sha256": H((N/"exact_checks.py").read_bytes()),
        "exact_check_report_sha256": H((L/"exact_checks.stdout.json").read_bytes()),
        "all_actual_report_code_hashes_match": True, "math_rerun": False,
        "raw_native_log_session_memory_and_third_party_retrieval_not_copied": True,
    }))

    # Preserve drafts, then create final root-assigned task prose.
    old_top = """DRAFT ROOT-ASSIGNED NATIVE SUBTASK. This file is not a launch or a claim that
the predecessor has terminated. Final source bindings and the precise first
reading index will be generated only after root supplies actual terminal
evidence and the final unchanged file list."""
    new_top = """PREPARED_NOT_LAUNCHED. Root-assigned scope for this single native subtask.
The completed predecessor is bound byte-for-byte in new/. Its actual
terminal run_status records exit 0 at 2026-09-10T18:50:55.3900868Z; this is
execution provenance, not mathematical acceptance. No new native process
or original-first gate has occurred during private preparation."""
    final_author_file("LANE_OBJECTIVE.md", old_top, new_top)
    old_scope = (D/"REFERENCE_SCOPE.md").read_bytes()
    wb(D/"drafts/REFERENCE_SCOPE.md", old_scope)
    scope = old_scope.decode("utf-8")
    scope = scope.replace("The latter will name the exact complete final predecessor statements,\nproof/audit and necessary current code/report files after actual terminal\nbinding.", "The latter names the complete final predecessor statements, proof/audit\nand necessary current code/report files, bound after its actual terminal.")
    scope = scope.replace("consists of174", "consists of 174")
    scope = scope.replace("Those complete bytes will be carried forward unchanged.", "Those complete bytes are carried forward unchanged.")
    scope = scope.replace("The final predecessor's new complete mathematical files and every selected\nactual code/report/archive/error will be separate exact originals.", "The completed predecessor's new complete mathematical files and every selected\nactual code/report/archive/error are separate exact originals under new/.")
    scope = scope.replace("The final reading index will point to their complete\ncurrent statements/proofs and original scope, with source hashes.", "The reading index points to their complete current statements/proofs and\noriginal scope; REFS_BINDINGS.json gives every source hash.")
    scope = scope.replace("No live endpoint_residual or M100 output, model verdict, private memory,\nhelper result, other task's filesystem, or original provenance path may\nbe read by the new native lead. Root will first freeze the completed\npredecessor material into this task's exact refs.", "No live task or M100 output, model verdict, private memory, helper result,\nother task's filesystem, or original provenance path may be read by the\nnew native lead. The completed predecessor material is already frozen\ninto this task's exact refs.")
    scope += """
The original predecessor CHECKSUMS and source bindings retain their full
historical scope, including names/hashes of omitted native memory or raw
retrieval. Those original manifests are not a claim that all historical
bytes are supplied. Raw native.log, sessions, native memory and retrieved
third-party theorem text are excluded here. Complete owned result files,
their actual code/archive/diff and selected full stdout/stderr/reports are
included. Runtime status and predecessor INITIAL_ASSESSMENT are history,
not proof that the new lead has satisfied its own gate.
"""
    (D/"REFERENCE_SCOPE.md").write_bytes(scope.encode("utf-8"))
    first_read = """# Post-gate complete reading index

Do not open this index until the current original-only assessment has
actually been saved both in native memory and INITIAL_ASSESSMENT.md.
Then read LANE_OBJECTIVE.md and REFERENCE_SCOPE.md.

1. Read new/PROOF_NEW.md in full, especially the complete N9--N18 definitions,
   all-index transfers, N21 identity Psi1=M1+R1, and the complete final heading
   'Adverse tests and the first unproved implication'.
   Read new/SOURCE_AUDIT.md in full for actual source equations, normalizations
   and complete load-bearing arguments. The combined new/blueprint.md is
   retained in full as an exact original, including the unchanged physical
   target. No author status discharges any argument.
2. Read new/RESULT.md and new/RESUME.md to distinguish established author
   claims from the unresolved complete signed source. Make new mathematics
   promptly. M1 alone or W1 nonzero is not the next target.
3. For source/code use, new/SOURCE_BINDINGS.json and this directory's
   REFS_BINDINGS.json bind exact complete copies. All 174 older files retain
   their original relative names and are available ON DEMAND. Check full
   necessary source proofs before relying on them; no need to read every
   old file before exploring a new route.
4. The actual new code is new/certify_blocks.py (8674 bytes), with
   new/ar/certify_blocks.original.py (8669 bytes) and the exact historical
   path adaptation. new/prepare_and_run.py and new/finalize_packet.py preserve
   the actual procedure. new/logs/block_02_certificate.json binds the final
   code. new/exact_checks.py and its complete stdout/execution/stderr are
   finite diagnostics only. Read code and inspect output paths before any
   permitted matching-lane adaptation. Never run an old path-writing script
   unchanged or overwrite its saved report.
5. Read authors/tangent/PROOF.md for the complete conditional exterior
   Borel-path theorem and explicit Phi model. PROOF_v1.md preserves an older
   prose version; the final proof has corrected Section 4 and is controlling.
   No lower for actual Psi1 is supplied by this reference.
6. Read authors/all_orders/STATEMENT.md, PROOF.md, ADVERSE_CHECKS.md and
   SOURCES_AND_SCOPE.md for the complete auxiliary all-orders countertest,
   its positive-moment construction and analytic-germ limitations. This
   example does not satisfy the actual forced equations.

These are testable AUTHOR references, not a mandatory method or an old
verification premise. Fresh primary searches may be useful for exact
identities or asymptotics, but no suggested paper or route is compulsory.
The present whole physical problem and one fresh Astra/ultra/no-helper/
no-internal-verifier contract remain unchanged.
"""
    wb(D/"FIRST_READ_INDEX.md", first_read.encode("utf-8"))
    inp = oldinput.replace(OLD.encode(), PID.encode())
    old_gate = b"Only after both saves, read LANE_OBJECTIVE.md and REFERENCE_SCOPE.md, then"
    new_gate = b"Only after both saves, read LANE_OBJECTIVE.md, REFERENCE_SCOPE.md and\nFIRST_READ_INDEX.md, then"
    assert inp.count(old_gate) == 1
    inp = inp.replace(old_gate, new_gate)
    assert inp.split(DELIM)[0] == canonical+b"\n\n"
    wb(P/("data/"+PID+".md"), inp)
    taskfiles = []
    for name in ["LANE_OBJECTIVE.md", "REFERENCE_SCOPE.md", "FIRST_READ_INDEX.md"]:
        raw = (D/name).read_bytes()
        wb(REF/name, raw)
        taskfiles.append({"path": name, "bytes": len(raw), "sha256": H(raw)})
    bind = {
        "problem_id": PID, "state": "PREPARED_NOT_LAUNCHED",
        "input_path": "data/"+PID+".md", "input_bytes": len(inp),
        "input_sha256": H(inp), "reference_dir": REFREL,
        "original_problem": copy.deepcopy(oldbind["original_problem"]),
        "actual_generation_contract": copy.deepcopy(oldbind["actual_generation_contract"]),
        "original_prefix_exact": {"canonical_bytes": len(canonical), "canonical_sha256": H(canonical),
             "added_bytes_hex": "0a0a", "prefix_bytes": len(canonical)+2,
             "prefix_sha256": H(canonical+b"\n\n"), "following_delimiter": DELIM.decode()},
        "selected_complete_original_references": sources, "new_task_files": taskfiles,
        "selected_groups": {g: sum(r["group"]==g for r in sources) for g in sorted({r["group"] for r in sources})},
        "boundary": "Complete exact source bytes, old 174 on demand, final new owned source first. Root-assigned single fresh lead/no helpers/no verifier. Private preparation is not a native gate or launch. Source status never supplies a premise.",
    }
    wb(REF/"REFS_BINDINGS.json", jb(bind))
    checks = "".join(H(p.read_bytes())+"  "+p.relative_to(REF).as_posix()+"\n"
                     for p in sorted(REF.rglob("*")) if p.is_file())
    wb(REF/"CHECKSUMS.sha256", checks.encode("utf-8"))

    oldlaunchraw = (A/"payload/logs"/OLD/"preparation/launch.ps1").read_bytes()
    oldlaunch = oldlaunchraw.decode("utf-8-sig")
    launch = oldlaunch.replace("continuation_016_endpoint_residual", "continuation_016_explicit_source")
    launch = launch.replace("eResidual", "explicitSource").replace("EResidual", "ExplicitSource")
    matches = re.findall(r"(?m)^      '(Use the actual native AGENTS[^\r\n]*)' "+chr(96)+r"\r?$", launch)
    assert len(matches) == 1
    prompt = ("Use the actual native AGENTS.md and the authoritative complete task data/"+PID+
        ".md, problem_id="+PID+", reference_dir="+REFREL+"/. Perform the mandatory original-first "
        "native-memory and saved-assessment gate before opening or listing any matching reference. "
        "After both real saves, read the new LANE_OBJECTIVE, REFERENCE_SCOPE and FIRST_READ_INDEX. "
        "This is one fresh gpt-6-astra/ultra lead, no helpers or other model calls and no verifier. "
        "Read the complete new explicit-source proof/audit and necessary new arguments, then make a "
        "substantive independent attack on COMPLETE Psi1=M1+R1, defined by full N9--N18/N21, "
        "with no unsolved recurrence substituted. Prove a signed lower that survives the retained "
        "whole E7 error, determine exact cancellation or a structural contrary result, or establish "
        "a materially new precise first obstruction. Keep both radii, all angular and radial indices, "
        "shifts, parity, commutator, finite heads and actual fixed coefficients. Do not merely repeat "
        "W1 nonzero or that the seventh-factorial error is small; M1 alone is not Psi1. Mathematical "
        "method is autonomous: joint analytic Mellin closure, holonomic identities, complex Borel or "
        "direct full-coefficient analysis are options, not premises. You may explore and then test "
        "a new idea. The complete tangential and all-orders AUTHOR references are testable auxiliary "
        "results, not actual-source conclusions. Consult the old 174 complete sources ON DEMAND, "
        "with full load-bearing proofs checked before relying on them. No verifier status is a premise "
        "and no live other-lane output is allowed. Preserve every actual derivation, counterattack, "
        "source binding, code version, failed attempt and raw owned report. Return a complete CANDIDATE "
        "or substantive CHECKPOINT to root. No minimum duration/token quota, no inherited acceptance, "
        "and no physical endpoint claim from an auxiliary type result.")
    assert "'" not in prompt and len(prompt) < 8000
    launch = launch.replace(matches[0], prompt)
    assert "eResidual" not in launch and OLD not in launch
    prep = P/("logs/"+PID+"/preparation")
    wb(prep/"launch.ps1", launch.encode("utf-8"))
    cfg = sj(A/"payload/logs"/OLD/"preparation/LAUNCH_CONFIG.json")
    cfg.update(problem_id=PID, input_path=bind["input_path"], reference_dir=REFREL,
        input_sha256=H(inp), refs_bindings_sha256=H((REF/"REFS_BINDINGS.json").read_bytes()),
        refs_checksums_sha256=H((REF/"CHECKSUMS.sha256").read_bytes()),
        launcher_path=str(W/"logs"/PID/"preparation/launch.ps1"),
        launcher_sha256=H((prep/"launch.ps1").read_bytes()),
        prepared_at_utc=datetime.now(timezone.utc).isoformat(),
        prepared_from_actual_terminal={"problem_id": OLD, "run_status_sha256": H(status_raw),
                                      "finished_at_utc": status["finished_at_utc"]})
    cfg["launch_command"] = "& '"+cfg["launcher_path"]+"' -Start"
    assert cfg["state"]=="PREPARED_NOT_LAUNCHED" and not cfg["native_process_started"]
    wb(prep/"LAUNCH_CONFIG.json", jb(cfg))
    stage0 = (A/"stage_once.py").read_bytes()
    stage = stage0.decode("utf-8").replace(OLD, PID)
    old_assert = "assert files['data/'+PID+'.md'].startswith(Path(binding['original_problem']['source_path']).read_bytes())"
    new_assert = "assert files['data/'+PID+'.md'].split(b'## New matching native task: independent continuation research')[0] == Path(binding['original_problem']['source_path']).read_bytes()+b'\\n\\n'"
    assert stage.count(old_assert)==1
    stage = stage.replace(old_assert,new_assert)
    wb(D/"stage_once.py", stage.encode("utf-8"))
    for name, oldtxt, newtxt in [
        ("launch.diff", oldlaunch, launch),
        ("stage.diff", stage0.decode("utf-8"), stage),
        ("input.diff", oldinput.decode("utf-8"), inp.decode("utf-8"))]:
        wb(D/name, "".join(difflib.unified_diff(oldtxt.splitlines(True), newtxt.splitlines(True),
            fromfile="preserved predecessor "+name, tofile="new private explicit-source "+name)).encode("utf-8"))
    wb(D/"prepare.diff", "".join(difflib.unified_diff(
        (A/"prepare_final.py").read_text(encoding="utf-8").splitlines(True),
        Path(__file__).read_text(encoding="utf-8").splitlines(True),
        fromfile="preserved predecessor prepare_final.py", tofile="new private prepare_final.py")).encode("utf-8"))
    for p in [Path(__file__), D/"stage_once.py"]:
        ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
    maxpath = max(len(str(p)) for p in P.rglob("*") if p.is_file())
    assert maxpath < 260, maxpath
    for r in sources:
        assert Path(r["source_path"]).read_bytes() == (P/r["staged_workspace_path"]).read_bytes()
    assert (L/"run_status.json").read_bytes() == status_raw
    files = [{"path": p.relative_to(P).as_posix(), "bytes": p.stat().st_size,
              "sha256": H(p.read_bytes())} for p in sorted(P.rglob("*")) if p.is_file()]
    plan = {"problem_id": PID, "workspace": str(W),
        "created_at_utc": datetime.now(timezone.utc).isoformat(), "files": files,
        "source_checks": sources, "state": "PREPARED_NOT_LAUNCHED",
        "native_model_started": False, "original_goal_completed": False}
    wb(D/"FROZEN_PLAN.json", jb(plan))
    receipt = {"status": "PRIVATE_PAYLOAD_PREPARED_NOT_STAGED_NOT_LAUNCHED",
        "at_utc": datetime.now(timezone.utc).isoformat(), "complete_sources": len(sources),
        "source_bytes": sum(r["bytes"] for r in sources), "groups": bind["selected_groups"],
        "payload_files": len(files), "input_bytes": len(inp), "input_sha256": H(inp),
        "canonical_plus_two_LF_exact": True, "max_payload_path_characters": maxpath,
        "max_physical_payload_file_bytes": max(r["bytes"] for r in files),
        "refs_bindings_sha256": cfg["refs_bindings_sha256"],
        "launcher_sha256": cfg["launcher_sha256"],
        "plan_sha256": H((D/"FROZEN_PLAN.json").read_bytes()),
        "launch_prompt_characters": len(prompt),
        "conservative_windows_command_characters": len(prompt)+len(str(W))*2+len(cfg["launcher_path"])+1000,
        "windows_command_limit": 32767,
        "native_http_payload_generated": False,
        "payload_cap_scope": "This native CLI architecture reads full files on demand; refs are not flattened into a submitted HTTP prompt. Measured input and CLI command are below relevant local text/command limits; no future native prompt size or backend gate is claimed.",
        "preparation_python_AST_parse": "prepare_final.py and stage_once.py parsed successfully",
        "powershell_AST": "independent ParseFile check remains to be executed",
        "all_source_current_bytes_equal_private_copies": True, "math_code_executed": False,
        "generation_changed": False, "new_native_started": False}
    assert receipt["conservative_windows_command_characters"] < 32767
    wb(D/"PREPARATION_RECEIPT.json", jb(receipt))
    print(json.dumps(receipt, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

