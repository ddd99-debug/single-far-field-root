"""M80 native evidence: prepare privately, check, then root-owned one-shot export.

No native calls, solvers, Git, network, or installation. Only --export writes
the new public destination; it requires the exact reviewed plan SHA.
"""
from pathlib import Path
import argparse,difflib,importlib.util,json,re,sys
sys.dont_write_bytecode=True
from lossless_export_core import *

HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
assert HERE.name=="c013_m80_verifier_export_prepare" and HERE.parent.name==".runtime"
SOURCES={}

def cap(p):
    p=Path(p).resolve();raw=p.read_bytes()
    if not p.is_relative_to(HERE):
        key=relative(RELAY,p)
        if key in SOURCES and SOURCES[key]!=raw:raise ValueError("Source changed during read: "+key)
        SOURCES[key]=raw
    return raw
def txt(p):return cap(p).decode("utf-8-sig").replace("\r\n","\n").replace("\r","\n")
def jr(p):return strict_json(cap(p))
def sha(p):return digest(cap(p))
def rel(p):return relative(RELAY,p)
def put(name,raw):
    p=safe(HERE,name);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
def jout(name,obj):put(name,encoded(obj))
def source_file(name):return safe(RELAY,name)

def collect():
    cfg=jr(HERE/"export_spec.json")
    ack=require_terminal_authorization(HERE)
    assert ack["run_id"]==cfg["run_id"] and ack["candidate"]==cfg["candidate"]
    run=source_file(cfg["run_relative"]);mem=source_file(cfg["memory_relative"])
    request_dir=source_file(cfg["request_directory_relative"])
    out=source_file(cfg["destination_relative_to_relay"])
    validator=source_file(cfg["validator_relative"])
    assert sha(validator)==cfg["validator_sha256"]
    original_core=source_file(cfg["core_original_relative"])
    assert cap(original_core)==(HERE/"lossless_export_core.py").read_bytes()
    core_binding={"original_relative":rel(original_core),"bytes":len(cap(original_core)),
        "sha256":sha(original_core),"copied_core_sha256":digest((HERE/"lossless_export_core.py").read_bytes()),
        "byte_exact":True,"core_diff_bytes":0}

    # Read every native file, including private raw data, before classifying.
    run_paths=sorted(p for p in run.rglob("*") if p.is_file())
    run_data={p.relative_to(run).as_posix():cap(p) for p in run_paths}
    assert set(run_data)==set(cfg["run_mapping"])|set(cfg["explicit_private_run_files"])
    mem_paths=sorted(p for p in mem.rglob("*") if p.is_file())
    assert {p.relative_to(mem).as_posix() for p in mem_paths}==set(cfg["memory_mapping"])
    request_paths=sorted(p for p in request_dir.iterdir() if p.is_file())
    assert {p.name for p in request_paths}==set(cfg["request_mapping"])

    # Actual finalizer defines the checksum base as its own parent RUN.
    manifests=[]
    for item in cfg["manifests"]:
        base=run if item["base_relative_to_run"]=="" else safe(run,item["base_relative_to_run"])
        writer=cap(safe(run,item["writer"]))
        assert b"ROOT=Path(__file__).resolve().parent" in writer
        assert b'file.relative_to(ROOT).as_posix()' in writer
        m=verify_manifest(RELAY,safe(run,item["path"]),base)
        assert m["count"]==item["expected_rows"]
        actual={rel(p) for p in run_paths
                if p.relative_to(run).as_posix() not in item["excluded_from_writer"]}
        assert actual=={r["source_relative"] for r in m["rows"]}
        manifests.append(m)
    discovered={rel(p) for p in run.rglob("CHECKSUMS.sha256")}
    assert discovered=={m["manifest_relative"] for m in manifests}
    graph=check_manifest_graph(manifests)
    manifest_observation={"manifests":manifests,"all_discovered_native_manifests_checked":True,
        "discovered_native_manifest_count":len(discovered),"manifest_graph":graph,
        "finalizer_sha256":sha(run/"finalize_audit.py"),
        "base_explanation":"The actual finalize_audit.py sets ROOT to its own parent. "
          "The single manifest is relative to RUN; no nested native checksum manifest exists. "
          "The writer excludes itself and runner-owned log.md. Original manifest bytes are retained."}

    # Bind the entire actual request, not merely its heading/hash.
    input_spec_path=source_file(cfg["input_spec_relative"])
    assert sha(input_spec_path)==cfg["input_spec_sha256"]
    spec=jr(input_spec_path);assert spec["candidate"]==cfg["candidate"]
    raw_request=cap(request_dir/"request.json");request=strict_json(raw_request)
    assert digest(raw_request)==cfg["request_sha256"]
    transport=jr(request_dir/"TRANSPORT.json");assert transport["state"]=="FINISHED"
    assert transport["request_sha256"]==cfg["request_sha256"]
    source_st=source_file(spec["statement_source"]);source_pr=source_file(spec["author_source"])
    assert sha(source_st)==spec["statement_source_sha256"]==transport["statement_source_sha256"]
    assert sha(source_pr)==spec["author_source_sha256"]==transport["author_source_sha256"]
    assert spec["append_complete_files"]==transport["appended_files"]
    assembled=txt(source_pr);fence=chr(96)*3
    attachments=[]
    for item in spec["append_complete_files"]:
        p=source_file(item["path"]);assert sha(p)==item["sha256"]
        assembled+="\n\n# Complete accompanying file: "+p.name+"\n\n"+fence+(
            "python" if p.suffix==".py" else "text")+"\n"+txt(p)+"\n"+fence+"\n"
        attachments.append({"path":item["path"],"bytes":len(cap(p)),"sha256":sha(p),"complete":True})
    assembled+="\n\n# Fresh complete verification boundary\n\n"+spec["fresh_scope"]+"\n"
    assert request["statement"]==txt(source_st) and request["proof"]==assembled
    assert txt(request_dir/"statement.md")==request["statement"]
    assert txt(request_dir/"proof.md")==request["proof"]
    prompt=txt(run/"prompt.md");prefix="Run_id: "+cfg["run_id"]+". Statement:"
    assert prompt.startswith(prefix)
    native_st,native_pr=prompt[len(prefix):].split("Proof:",1)
    norm=lambda s:s.replace("\r\n","\n").replace("\r","\n").strip()
    expected_st=norm(request["statement"])
    assert norm(native_st).startswith(expected_st)
    assert norm(native_st)[len(expected_st):].strip() in ("",".")
    suffix="Use AGENTS.md to verify the above proof for the statement."
    assert suffix in native_pr and norm(native_pr.rsplit(suffix,1)[0])==norm(request["proof"])
    response_raw=cap(request_dir/"response.raw.json");response=strict_json(response_raw)
    native=jr(run/"verification.json")
    assert response==native and transport["response_sha256"]==digest(response_raw)
    final=jr(run/"FINALIZATION.json")
    assert final["verification_sha256"]==sha(run/"verification.json")

    # Preserve all actual review lines; live and finalizer snapshots are compared.
    memory_comparisons=[];review_counts={}
    for name in cfg["memory_mapping"]:
        live=cap(mem/name);frozen=cap(run/"memory_snapshot"/name)
        assert live==frozen
        count=None
        if name.endswith(".jsonl"):
            rows=jsonl_records(live);count=sum(not r["blank"] for r in rows)
            assert not any(r["has_raw_payload"] for r in rows)
            review_counts[name]=count
        memory_comparisons.append({"live_source_relative":rel(mem/name),
            "frozen_source_relative":rel(run/"memory_snapshot"/name),
            "bytes":len(live),"sha256":digest(live),"byte_identical":True,"complete_jsonl_records":count})
    sequential=jr(run/"SEQUENTIAL_CHECKS.json")
    foundational=jr(run/"FOUNDATIONAL_AND_REFERENCE_CHECKS.json")
    unpack=lambda name:[r["record"]["record"] for r in jsonl_records(cap(mem/name)) if not r["blank"]]
    assert unpack("statement_checks.jsonl")==sequential
    assert unpack("reference_checks.jsonl")==foundational
    assert len(sequential)==final["statement_check_items"]==18
    assert sum(len(r["steps"]) for r in sequential)==final["small_deduction_checks"]==113
    assert len(foundational)==final["foundational_and_contextual_checks"]==9
    native_reports=unpack("verification_reports.jsonl")
    assert native_reports[0]["payload"]==native

    # Compare actual source bytes; do NOT repeat the mistaken "omitted LF" narrative.
    first=cap(run/"arithmetic_rerun/check_exact_algebra.py")
    second=cap(run/"arithmetic_rerun_v2/check_exact_algebra.py")
    original=cap(source_file(cfg["original_author_code_relative"]))
    public=cap(source_file(cfg["public_author_code_relative"]))
    submitted=cap(source_file(next(r["path"] for r in spec["append_complete_files"]
                                 if r["path"].endswith("/check_exact_algebra.py"))))
    assert second==original==public==submitted
    assert first==second+b"\n"
    assert len(first)==2620 and len(second)==2619
    trailing=lambda raw:len(raw)-len(raw.rstrip(b"\n"))
    assert trailing(first)==3 and trailing(second)==2
    code_diff="".join(difflib.unified_diff(
        first.decode("utf-8").splitlines(True),second.decode("utf-8").splitlines(True),
        fromfile="native_first_attempt/check_exact_algebra.py",
        tofile="native_v2/check_exact_algebra.py"))
    arithmetic_sources=[]
    for label,p in [
        ("native_first_attempt",run/"arithmetic_rerun/check_exact_algebra.py"),
        ("native_v2",run/"arithmetic_rerun_v2/check_exact_algebra.py"),
        ("original_author_private",source_file(cfg["original_author_code_relative"])),
        ("original_author_public",source_file(cfg["public_author_code_relative"])),
        ("submitted_frozen_source",source_file(next(r["path"] for r in spec["append_complete_files"]
                                 if r["path"].endswith("/check_exact_algebra.py"))))]:
        raw=cap(p);arithmetic_sources.append({"label":label,"source_relative":rel(p),
            "bytes":len(raw),"sha256":digest(raw),"trailing_LF_bytes":trailing(raw)})
    output=jr(run/"arithmetic_rerun_v2/EXACT_ALGEBRA.json")
    stdout=jr(run/"arithmetic_rerun_v2/EXACT_ALGEBRA.stdout.log")
    assert output==stdout
    assert cap(run/"arithmetic_rerun_v2/EXACT_ALGEBRA.stderr.log")==b""
    expected_result=source_file(next(r["path"] for r in spec["append_complete_files"]
                                    if r["path"].endswith("/EXACT_ALGEBRA.json")))
    assert output==jr(expected_result)
    assert output["check_count"]==16 and output["all_equal"]
    comparison=jr(run/"arithmetic_rerun_v2/RERUN_COMPARISON.json")
    assert comparison["return_code"]==0 and comparison["all_equal"]
    narrative=[]
    for p in run_paths:
        if p.name=="log.md" or p.suffix not in (".md",".json",".jsonl",".py"):continue
        if p.relative_to(run).as_posix().startswith("retrieval/"):continue
        for number,line in enumerate(txt(p).splitlines(),1):
            if ("omitted" in line or "assumed one" in line) and (
                "LF" in line or "newline" in line or "trailing" in line):
                narrative.append({"source_relative":rel(p),"line":number,"text":line})
    arithmetic_observation={"sources":arithmetic_sources,"native_v2_equals_private_public_and_submitted":True,
        "first_equals_v2_plus_one_LF":True,"actual_correction":"The first extracted file has ONE EXTRA trailing LF: "
        "2620 bytes / 3 LF, versus 2619 bytes / 2 LF in native v2 and original author private/public/submitted sources. "
        "The native 'omitted LF' narrative reverses the direction of this byte difference.",
        "native_narrative_occurrences_preserved":narrative,
        "first_hash_guard_preceded_subprocess_execution":True,
        "all_16_saved_result_records_equal_supplied":True,"native_v2_stderr_bytes":0,
        "preparer_reran_solver_or_arithmetic":False,
        "scope":"Mechanical provenance correction only; native verdict and all original records remain unchanged."}

    files=[];excerpts=[];private=[];jsonl_selection=[]
    def add(p,desired):
        p=Path(p);raw=cap(p)
        if p.suffix==".jsonl":
            selected=select_jsonl(RELAY,p,out,desired)
            assert not selected["source_whole_private"],"Unexpected raw field; review classification"
            files.extend(selected["files"]);excerpts.extend(selected["excerpts"])
            jsonl_selection.append({"source_relative":rel(p),**{
                k:v for k,v in selected.items() if k not in ("files","excerpts","payload")}})
            return
        if p.suffix==".json":assert not has_raw_payload(strict_json(raw)),rel(p)
        row,value=whole_record(RELAY,p,out,desired)
        assert value==raw and row["byte_exact"]
        files.append(row)
    for name,desired in cfg["run_mapping"].items():add(run/name,desired)
    for name,why in cfg["explicit_private_run_files"].items():
        raw=cap(run/name);private.append({"source_relative":rel(run/name),
            "source_file_bytes":len(raw),"source_file_sha256":digest(raw),"reason":why})
    for name,desired in cfg["memory_mapping"].items():add(mem/name,desired)
    for name,desired in cfg["request_mapping"].items():add(request_dir/name,desired)
    add(input_spec_path,"q/spec.json")
    add(source_file(cfg["original_author_code_relative"]),"author/private.py")
    add(source_file(cfg["public_author_code_relative"]),"author/public.py")

    log=cap(run/"log.md")
    banner_end=re.search(rb"(?m)^user\r?$",log).start()
    banner=log[:banner_end].decode("utf-8-sig")
    session=re.search(r"(?m)^session id:\s*([0-9a-f-]{36})\s*$",banner).group(1)
    assert re.search(r"(?m)^model:\s*gpt-6-astra\s*$",banner)
    assert re.search(r"(?m)^reasoning effort:\s*ultra\s*$",banner)
    assert session=="01a085b3-efa9-76e3-b3df-f9c44b646349"
    row,_=excerpt_record(RELAY,run/"log.md",log,out,"log/banner.txt",0,banner_end)
    excerpts.append(row)
    traceback_rows=[]
    for match in re.finditer(rb"(?m)^Traceback \(most recent call last\):",log):
        start=match.start();separator=re.search(rb"\r?\n\r?\n",log[start:])
        assert separator
        sep_start=start+separator.start()
        end=sep_start+(2 if log[sep_start:sep_start+2]==b"\r\n" else 1)
        block=log[start:end]
        assert len(block)<8000 and b"AssertionError:" in block
        row,_=excerpt_record(RELAY,run/"log.md",log,out,
            "log/failure_"+str(len(traceback_rows)+1)+".txt",start,end,
            record_scope="Complete actual native traceback with its final line terminator.")
        traceback_rows.append(row);excerpts.append(row)
    assert len(traceback_rows)==1
    block=log[traceback_rows[0]["source_start_byte"]:traceback_rows[0]["source_end_byte_exclusive"]]
    assert b"supplied auxiliary code hash mismatch" in block
    assert b"bb98c5f193f64f2ca0b24290cda6d6e9f72cea801b8af1676b3e7bea5f88b8e8" in block
    footer_matches=list(re.finditer(rb"(?m)^\d{4}-\d\d-\d\dT[^\r\n]+WARN[^\r\n]+after_agent hook failed[^\r\n]*",log))
    assert len(footer_matches)==3
    for i,warning in enumerate(footer_matches[:-1],1):
        warning_end=log.find(b"\n",warning.end())+1
        assert warning_end>warning.end()
        row,_=excerpt_record(RELAY,run/"log.md",log,out,
            "log/hook_"+str(i)+".txt",warning.start(),warning_end,
            record_scope="Complete earlier native after_agent hook warning line.")
        excerpts.append(row)
    footer_start=footer_matches[-1].start()
    footer=log[footer_start:]
    assert b"os error 206" in footer and b"tokens used" in footer
    token_line=re.search(rb"(?m)^tokens used\r?\n([0-9,]+)\r?\n",footer)
    assert token_line
    footer_json=footer[token_line.end():].strip()
    assert strict_json(footer_json)==native
    row,_=excerpt_record(RELAY,run/"log.md",log,out,"log/terminal.txt",footer_start,len(log),
        record_scope="Complete native terminal hook warning, reported token line and final JSON; no source-retrieval payload.")
    excerpts.append(row)

    report=native["verification_report"]
    run_binding={"candidate":cfg["candidate"],"run_id":cfg["run_id"],"native_session_id":session,
        "request_sha256":digest(raw_request),"native_prompt_sha256":sha(run/"prompt.md"),
        "saved_response_sha256":digest(response_raw),"native_verdict_sha256":sha(run/"verification.json"),
        "source_statement_sha256":sha(source_st),"source_proof_sha256":sha(source_pr),
        "complete_attachments":attachments,"complete_original_statement_and_full_proof_reconstructed":True,
        "entire_native_prompt_matches_normalized_request":True,
        "prompt_normalization":"CRLF/CR to LF, outer whitespace and optional native protocol period only",
        "saved_response_equals_native_verification_json":True,
        "configured_model":"gpt-6-astra","configured_reasoning_effort":"ultra","effective_backend":"UNVERIFIED",
        "transport_started_at_utc":transport["started_at_utc"],
        "native_banner_started_at_utc":re.search(r"^started_at_utc: (.+)",banner).group(1).strip(),
        "transport_finished_at_utc":transport["finished_at_utc"],
        "root_terminal_observation":ack,
        "observed_native_verdict":native["verdict"],
        "observed_native_critical_errors":len(report["critical_errors"]),"observed_native_gaps":len(report["gaps"]),
        "native_statement_checks":len(sequential),"native_small_deduction_checks":sum(len(r["steps"]) for r in sequential),
        "native_foundational_checks":len(foundational),"arithmetic_records":16,
        "native_manifest_excluded_log_now_terminal_hash":digest(log),"native_log_bytes":len(log),
        "native_footer_reported_tokens":int(token_line.group(1).replace(b",",b"")),
        "mathematical_acceptance_by_preparer":False,"original_goal_completed":False}
    assert native["verdict"]=="correct" and not report["critical_errors"] and not report["gaps"]
    assert len({r["export_relative"].casefold() for r in files+excerpts})==len(files)+len(excerpts)
    assert len(files)==39 and len(excerpts)==5
    source_inventory=[{"source_relative":name,"bytes":len(raw),"sha256":digest(raw),
        "snapshot_relative":"snapshots/f"+str(i).zfill(3)+".bin"}
        for i,(name,raw) in enumerate(sorted(SOURCES.items()),1)]
    return {"candidate":cfg["candidate"],"run_id":cfg["run_id"],
        "destination_relative_to_relay":cfg["destination_relative_to_relay"],
        "files":files,"excerpts":excerpts,"private_raw_sources":private,
        "jsonl_selection":jsonl_selection,"memory_comparisons":memory_comparisons,
        "review_record_counts":review_counts,"run_binding":run_binding,
        "manifest_observation":manifest_observation,"arithmetic_observation":arithmetic_observation,
        "core_binding":core_binding,"source_inventory":source_inventory,
        "complete_arithmetic_code_diff":code_diff,
        "public_export_executed":False,"mathematical_scope":"Provenance only; root audits complete mathematics."}

METADATA={
 "export_m80.py":"p/export.py","lossless_export_core.py":"p/core.py",
 "export_spec.json":"p/spec.json","ROOT_TERMINAL_AUTHORIZATION.json":"p/terminal.json",
 "EXPORT_PLAN.json":"p/plan.json","NATIVE_RUN_BINDING.json":"p/run.json",
 "NATIVE_MANIFEST_CHECK.json":"p/manifests.json","ARITHMETIC_BYTE_OBSERVATION.json":"p/bytes.json",
 "ARITHMETIC_SOURCE.diff":"p/code.diff","CORE_BINDING.json":"p/core.json","CORE_SOURCE.diff":"p/core.diff",
 "SOURCE_SNAPSHOT_BINDING.json":"p/snapshot.json","COUNTS.json":"p/counts.json","README.md":"p/readme.md",
 "PREP_ATTEMPT_1.json":"p/attempt1.json","export_m80_attempt1.py":"p/attempt1.py",
 "PREP_SCRIPT.diff":"p/fix.diff",
}

def metadata_payload(plan):
    payload=materialize(RELAY,plan["files"],plan["excerpts"])
    rows=list(plan["files"])
    out=source_file(plan["destination_relative_to_relay"])
    for name,target in METADATA.items():
        row,raw=whole_record(RELAY,HERE/name,out,target)
        assert row["byte_exact"] and row["export_relative"] not in payload
        rows.append(row);payload[row["export_relative"]]=raw
    binding={"destination_relative_to_relay":plan["destination_relative_to_relay"],
        "candidate":plan["candidate"],"run_id":plan["run_id"],
        "files":rows,"excerpts":plan["excerpts"],"private_raw_sources":plan["private_raw_sources"],
        "scope":"Exact complete original records and exact bounded log excerpts. "
                "No native original is rewritten; extra-LF provenance correction is separate. "
                "Canonical binding includes all lossless renames. Root owns mathematical acceptance.",
        "manifest_bases":"The original native checksum is relative to RUN. "
            "The export checksum is relative to this destination and excludes only itself."}
    payload["EXPORT_BINDING.json"]=encoded(binding)
    cfg=jr(HERE/"export_spec.json")
    validator=source_file(cfg["validator_relative"]);assert sha(validator)==cfg["validator_sha256"]
    ms=importlib.util.spec_from_file_location("m80_lossless_validator",validator)
    mod=importlib.util.module_from_spec(ms);sys.modules[ms.name]=mod;ms.loader.exec_module(mod)
    checked=mod.check_exports({plan["destination_relative_to_relay"]+"/"+n:b
        for n,b in payload.items()},require_current=False)
    assert checked["complete_selected_binding_rows_checked"]==len(rows)
    assert checked["selected_excerpt_rows_checked"]==len(plan["excerpts"])
    payload["EXPORT_CHECKSUMS.sha256"]=checksum_bytes(payload)
    assert max(len(str(safe(out,name))) for name in payload)<260
    return payload,checked

def make_readme(plan):
    return """# M80 native evidence export preparation

This is mechanical provenance work, not an independent mathematical verdict.
Root reported the actual native terminal correct / 0 critical / 0 gaps,
session 40675, tool output d1b8df, exit 0, observed at 2026-09-09 10:46 UTC
(minute precision). The transport records the run itself finishing earlier,
at 2026-09-09T10:39:31.364089+00:00. Both observations are retained without
replacing one timestamp by the other. Configured model/effort are bound from
the actual banner and transport; effective backend is not independently proved.

## Complete contents and actual manifest base

The whole exact statement, full proof with all ten appended files, request
JSON, native prompt, response, transport, native verdict, complete sequential
and foundational review records, state/finalization records, all code from
both arithmetic extraction attempts, saved arithmetic outputs, and complete
safe JSONL files are retained. All six live memory files are byte-identical
to the finalizer snapshots; both sets are included without dropping records.
There are 18 statement items, 113 small deduction checks, 9 foundational/context
items, and 16 supplied arithmetic records in the native evidence.

The actual finalize_audit.py sets ROOT to its own parent. Its single native
CHECKSUMS.sha256 has 26 rows, relative to that run directory. Discovery found
no nested native checksum manifest. The checksum intentionally excludes itself
and log.md, which was runner-owned and mutable when finalized. We retain its
original bytes and independently bind the now terminal complete private log.
The original manifest remains a native-source manifest; renamed export files
are covered separately by EXPORT_BINDING.json and EXPORT_CHECKSUMS.sha256.

## Exact operational correction; original records remain unchanged

Native first extraction is 2620 bytes and ends in THREE LF bytes, SHA256
bb98c5f193f64f2ca0b24290cda6d6e9f72cea801b8af1676b3e7bea5f88b8e8.
Native v2 is 2619 bytes and ends in TWO LF bytes, SHA256
0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47.
The v2 bytes equal the original author private code, its actual public copy,
and the frozen source named in the submitted spec. The first file is exactly
the v2 file plus one LF byte. Thus the native narrative saying the first
attempt 'omitted' one LF reverses the actual direction: it added one LF.
ARITHMETIC_SOURCE.diff and ARITHMETIC_BYTE_OBSERVATION.json record the exact
comparison, including original private/public paths and hashes.

The actual traceback proves that the first extractor failed its hash guard
before the subprocess execution line. The first code, both extractors, the
representation inspector, the complete traceback, event/failed-check records,
and successful v2 outputs are all preserved. The corrected 16 saved result
records equal the supplied records. No solver or arithmetic program was rerun
by this preparer. This is a separate provenance correction, not a mathematical
failure and not an edit to the native correct/0/0 verdict.

All three after_agent hook failures (Windows os error 206) are retained:
two earlier complete warning lines and the terminal footer together with
the native final JSON and reported token line. Banner
warnings are retained in the exact banner excerpt. They are operational log
events; their presence is not hidden by the terminal exit 0 reported by root.

## Raw-source handling and complete record selection

The complete raw native conversation and both retrieval JSON files remain
private with exact byte counts and SHA256. WEB_SEARCH_RAW.json uses response
fields that are not caught by generic RAW_KEYS, so it is explicitly classified
private by its reviewed path. Nothing is field-redacted and then represented
as a whole original. Every line of every JSONL is parsed with duplicate-key
checks. All ten JSONL source files (five frozen and five live) are safe whole
files and exported completely, with original bytes and line endings.

The five native-log excerpts are exact contiguous byte ranges: the complete
initial banner; the one actual unescaped traceback including its final line
terminator; two earlier complete hook-warning lines; and the terminal
warning/token/final-JSON footer. They do not
replace the hash binding for the full private log. Full original authored
review records are retained independently of these excerpts.

## Preparation and root-owned execution

Only this new private preparation directory was written by the subagent.
The first private preparation attempt expected one after_agent warning and
stopped before creating the export plan when it found three. Its script and
tool-observation record are preserved as attempt 1. The corrected preparer
retains all three warnings; PREP_SCRIPT.diff gives the complete preparation
script change. This was a preparer assertion failure, not a native rerun or
a change to any mathematical evidence.
The compatible lossless_export_core.py is copied byte-for-byte from the
root-read M79 preparation core; CORE_SOURCE.diff is empty and its hashes
are explicit. The unchanged publication validator is used only through its
pure check_exports function on an in-memory map, never through its Git CLI.
This does not establish actual publication integrity.

The spec gives explicit short destination names; every source path and rename
remains in the binding. The native target uses a short native subdirectory.
The complete prepared public payload is in preview/. Its exact export map,
counts, actual manifest checks, source snapshots, diff and script are frozen
in PREPARATION_CHECKSUMS.sha256 for root review.

Running export_m80.py --check only rechecks the frozen preparation and actual
source state. The separately gated --export action requires root to provide
the SHA256 of the reviewed EXPORT_PLAN.json, requires a nonexistent target,
and writes only that new native directory. The subagent did not use --export.
It does not submit or rerun anything, modify existing request/response/native
files, change Git, or amend the actual native verdict.

LG, global complete bounded strict-cap zero-wall resolution, global factor
growth/support control, and the original physical fixed-plane scattering
bridge remain outside the accepted mathematical claims.
"""

def main():
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--check",action="store_true")
    group.add_argument("--export",action="store_true")
    parser.add_argument("--reviewed-plan-sha256")
    args=parser.parse_args()
    plan=collect()
    if not args.check and not args.export:
        assert not (HERE/"EXPORT_PLAN.json").exists(),"Preparation already frozen; preserve existing records"
        jout("EXPORT_PLAN.json",plan)
        for name,key in [("NATIVE_RUN_BINDING.json","run_binding"),
          ("NATIVE_MANIFEST_CHECK.json","manifest_observation"),
          ("ARITHMETIC_BYTE_OBSERVATION.json","arithmetic_observation"),
          ("CORE_BINDING.json","core_binding")]:
            jout(name,plan[key])
        put("ARITHMETIC_SOURCE.diff",plan["complete_arithmetic_code_diff"].encode("utf-8"))
        put("CORE_SOURCE.diff",b"")
        for row in plan["source_inventory"]:
            raw=SOURCES[row["source_relative"]];assert digest(raw)==row["sha256"]
            put(row["snapshot_relative"],raw)
        jout("SOURCE_SNAPSHOT_BINDING.json",{
            "all_actual_read_bytes_saved":True,"files":plan["source_inventory"],
            "note":"Exact bytes captured after root's explicit terminal message. "
                   "Root independently audits the mathematical content; hashes do not establish reading."})
        jout("COUNTS.json",{"whole_native_request_and_author_records":len(plan["files"]),
            "exact_log_excerpts":len(plan["excerpts"]),"private_raw_files":len(plan["private_raw_sources"]),
            "native_manifest_rows":26,"native_nested_manifest_count":0,
            "review_jsonl_source_files":len(plan["jsonl_selection"]),
            "review_record_counts_per_memory_set":plan["review_record_counts"],
            "all_memory_snapshots_match":True,"source_snapshots":len(plan["source_inventory"]),
            "first_extractor_extra_LF_bytes":1,"native_arithmetic_records":16,
            "preparer_solver_or_native_calls":0,"public_writes":0})
        put("README.md",make_readme(plan).encode("utf-8"))
        prep_diff="".join(difflib.unified_diff(
            (HERE/"export_m80_attempt1.py").read_text(encoding="utf-8").splitlines(True),
            (HERE/"export_m80.py").read_text(encoding="utf-8").splitlines(True),
            fromfile="preparer_attempt_1/export_m80.py",tofile="final_preparer/export_m80.py"))
        put("PREP_SCRIPT.diff",prep_diff.encode("utf-8"))
        payload,checked=metadata_payload(plan)
        for name,raw in payload.items():put("preview/"+name,raw)
        jout("PURE_BINDING_CHECK.json",{"check_scope":"Isolated byte map, not actual Git/publication",
            **checked})
        out=source_file(plan["destination_relative_to_relay"])
        jout("ALL_CHECKS.json",{"status":"PREPARED_ONLY_NOT_EXPORTED",
            "whole_original_request_and_prompt_bound":True,"all_native_manifest_rows_match":True,
            "all_18_sequential_and_9_foundational_records_match_jsonl":True,
            "all_live_memory_matches_finalizer_snapshots":True,
            "actual_first_code_equals_correct_code_plus_one_LF":True,
            "correct_code_matches_private_public_and_submitted":True,
            "all_16_saved_arithmetic_records_match":True,"no_original_record_modified":True,
            "core_byte_exact_no_changes":True,"all_safe_JSONL_copied_whole":True,
            "original_failures_and_hook_warning_preserved":True,
            "preview_file_count":len(payload),"preview_maximum_windows_path":max(
                len(str(safe(out,n))) for n in payload),
            "export_binding_sha256":digest(payload["EXPORT_BINDING.json"]),
            "export_checksum_sha256":digest(payload["EXPORT_CHECKSUMS.sha256"]),
            "plan_sha256":digest((HERE/"EXPORT_PLAN.json").read_bytes()),
            "native_or_solver_calls":0,"public_writes":0})
        inventory=sorted(p for p in HERE.rglob("*")
                         if p.is_file() and p.name!="PREPARATION_CHECKSUMS.sha256")
        put("PREPARATION_CHECKSUMS.sha256","".join(
            digest(p.read_bytes())+"  "+p.relative_to(HERE).as_posix()+"\n"
            for p in inventory).encode("utf-8"))
        verify_manifest(RELAY,HERE/"PREPARATION_CHECKSUMS.sha256",HERE)
        print(json.dumps({"prepared_only":True,"whole_records":len(plan["files"]),
            "excerpts":len(plan["excerpts"]),"public_payload_files":len(payload),
            "preparation_files_excluding_manifest":len(inventory),
            "plan_sha256":digest((HERE/"EXPORT_PLAN.json").read_bytes()),
            "preparation_manifest_sha256":digest((HERE/"PREPARATION_CHECKSUMS.sha256").read_bytes()),
            "export_binding_sha256":digest(payload["EXPORT_BINDING.json"]),
            "preview_maximum_windows_path":max(len(str(safe(out,n))) for n in payload),
            "public_writes":0,"native_or_solver_calls":0},indent=2))
        return
    assert plan==jr(HERE/"EXPORT_PLAN.json"),"Actual source or reviewed plan drift"
    prep_check=verify_manifest(RELAY,HERE/"PREPARATION_CHECKSUMS.sha256",HERE)
    expected_inventory={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
                        if p.is_file() and p.name!="PREPARATION_CHECKSUMS.sha256"}
    assert expected_inventory=={r["path"] for r in prep_check["rows"]}
    for row in plan["source_inventory"]:
        assert (HERE/row["snapshot_relative"]).read_bytes()==SOURCES[row["source_relative"]]
    payload,checked=metadata_payload(plan)
    assert set(payload)=={p.relative_to(HERE/"preview").as_posix()
                          for p in (HERE/"preview").rglob("*") if p.is_file()}
    assert all((HERE/"preview"/n).read_bytes()==raw for n,raw in payload.items())
    if args.check:
        print(json.dumps({"all_sources_preparation_and_preview_match":True,
            "public_payload_files":len(payload),"public_writes":0,"native_or_solver_calls":0,
            "pure_binding_check":checked},indent=2));return
    assert args.reviewed_plan_sha256==digest((HERE/"EXPORT_PLAN.json").read_bytes()),"Exact reviewed-plan SHA required"
    out=source_file(plan["destination_relative_to_relay"])
    assert not out.exists(),"Never overwrite an existing or partial native export"
    out.mkdir(parents=False)
    for name,raw in payload.items():
        p=safe(out,name);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f:f.write(raw)
        assert digest(p.read_bytes())==digest(raw)
    assert collect()==plan,"Source drift during root export; preserve output for review"
    verify_manifest(RELAY,out/"EXPORT_CHECKSUMS.sha256",out)
    print(json.dumps({"exported":True,"files":len(payload),"destination_relative":rel(out),
        "existing_native_and_request_files_modified":False,"native_or_solver_calls":0,
        "export_checksum_sha256":digest(payload["EXPORT_CHECKSUMS.sha256"])},indent=2))

if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"):sys.stdout.reconfigure(encoding="utf-8")
    main()
