"""Current-run assembly coverage and every-JSON-field provenance classification."""
from pathlib import Path, PureWindowsPath, PurePosixPath
from datetime import datetime
import hashlib
import json
import re

root = Path(__file__).resolve().parent
raw = (root / "prompt.md").read_bytes()
lf = raw.replace(b"\r\n", b"\n")
base_audit = json.loads((root / "source_binding_audit.json").read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
snapdir = root / "source_binding_recovered_lf"
bindings = json.loads((snapdir / "SOURCE_BINDINGS.json").read_bytes())
by_id = {r["id"]:r for r in bindings["files"]}
checks = []
def check(name, passed, detail=None):
    checks.append({"name":name, "passed":bool(passed), "detail":detail})

# Whole source texts remain indivisible. Every intervening assembly line is
# separately classified, including partial Run_id/Statement prefix and fences.
intervals = [(r["literal_packet_span"][0],r["literal_packet_span"][1],r["id"]) for r in base_audit["source_rows"]]
h = re.search(rb"(?m)^# Complete accompanying file: SOURCE_BINDINGS\.json\r\n\r\n```text\r\n",raw)
assert h is not None
bend = raw.index(b"\r\n```\r\n",h.end())
intervals.append((h.end(),bend,"SOURCE_BINDINGS.json"))
sstart = raw.index(b". Statement: ")+len(b". Statement: ")
statement = (snapdir/"S11_STATEMENT.md").read_bytes().replace(b"\n",b"\r\n")
assert raw[sstart:sstart+len(statement)] == statement
intervals.append((sstart,sstart+len(statement),"opening_statement_duplicate_S11"))
corollary = (snapdir/"S25_PROOF.md").read_bytes().replace(b"\n",b"\r\n")
cstart = raw.index(corollary)
intervals.append((cstart,cstart+len(corollary),"statement_side_corollary_duplicate_S25"))
intervals.sort()
parts = []
def segment(a,b,kind,label=None):
    rb = raw[a:b]
    nb = rb.replace(b"\r\n",b"\n")
    na = len(raw[:a].replace(b"\r\n",b"\n"))
    rec = {"kind":kind,"raw_span":[a,b],"raw_bytes":len(rb),"raw_sha256":sha(rb),
           "normalized_span":[na,na+len(nb)],"normalized_bytes":len(nb),"normalized_sha256":sha(nb)}
    if label is not None:
        rec["label"] = label
    if kind != "complete_supplied_source":
        rec["text"] = nb.decode("utf8")
    parts.append(rec)
def framing(a,b):
    p = a
    for line in raw[a:b].splitlines(keepends=True):
        q = p+len(line)
        clean = line.strip()
        if not clean:
            kind = "blank_separator"
        elif clean.startswith(b"Run_id:"):
            kind = "run_and_statement_prefix"
        elif clean == b"Use AGENTS.md to verify the above proof for the statement.":
            kind = "trailing_verification_instruction"
        elif clean == b". Proof:":
            kind = "statement_to_proof_delimiter"
        elif clean.startswith(b"```"):
            kind = "code_fence"
        elif clean.startswith(b"# Complete accompanying file:"):
            kind = "attachment_heading"
        elif clean.startswith(b"#"):
            kind = "scope_or_section_heading"
        else:
            kind = "scope_or_assembly_text"
        segment(p,q,kind)
        p=q
    assert p == b
cursor=0
for a,b,label in intervals:
    assert cursor <= a <= b <= len(raw)
    framing(cursor,a)
    segment(a,b,"complete_supplied_source",label)
    cursor=b
framing(cursor,len(raw))
assert b"".join(raw[p["raw_span"][0]:p["raw_span"][1]] for p in parts)==raw
assert b"".join(lf[p["normalized_span"][0]:p["normalized_span"][1]] for p in parts)==lf
assert all(parts[i]["raw_span"][1]==parts[i+1]["raw_span"][0] and parts[i]["normalized_span"][1]==parts[i+1]["normalized_span"][0] for i in range(len(parts)-1))
check("raw and normalized partition covers every byte with no overlap or gap",True)
scope_title=b"# M103 complete finite-single-center multipole verification scope\n"
positions=[m.start() for m in re.finditer(re.escape(scope_title),lf)]
assert len(positions)==2
first_scope=lf[positions[0]:lf.index(b". Proof:\n")].rstrip(b"\n")
last_scope_with_request=lf[positions[1]:].rstrip(b"\n")
trailing_request=b"Use AGENTS.md to verify the above proof for the statement."
assert last_scope_with_request.endswith(trailing_request)
last_scope=last_scope_with_request[:-len(trailing_request)].rstrip(b"\n")
check("trailing user verification instruction explicitly separated from scope body",True)
check("complete initial and final scope bodies equal after LF recovery",first_scope==last_scope)

# Compare Windows/Posix path strings without ever opening the historical paths.
relay=PureWindowsPath("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001")
author_dir=relay/".runtime"/"c016_finite_multipole_attack_001"
independent_dir=relay/".runtime"/"c016_finite_multipole_independent_001"
for r in bindings["files"]:
    logical=PurePosixPath(r["logical_path"])
    suffix=PurePosixPath(*logical.parts[1:])
    if logical.parts[0]=="author":
        expected_rel=PurePosixPath(".runtime/c016_finite_multipole_attack_001")/suffix
    elif logical.parts[0]=="independent":
        expected_rel=PurePosixPath(".runtime/c016_finite_multipole_independent_001")/suffix
    else:
        expected_rel=PurePosixPath("continuation_016/finite_multipole_far_field_corollary")/suffix
    check(r["id"]+" source-relative path mapping",PurePosixPath(r["source_relative_to_relay"])==expected_rel)
    check(r["id"]+" snapshot-relative path mapping",PurePosixPath(r["snapshot_relative"])==PurePosixPath("source")/(r["id"]+"_"+logical.name))
    check(r["id"]+" path traversal absent",not any(p==".." for p in PurePosixPath(r["source_relative_to_relay"]).parts) and not any(p==".." for p in PurePosixPath(r["snapshot_relative"]).parts))
json_docs={}
for sid in ("S04","S07","S14","S17","S19","S21"):
    json_docs[sid]=json.loads((snapdir/PurePosixPath(by_id[sid]["snapshot_relative"]).name).read_bytes())
json_docs["SOURCE_BINDINGS.json"]=bindings
logical_to_id={r["logical_path"]:r["id"] for r in bindings["files"]}
for r in json_docs["S04"]["files"]:
    check("S04 manifest path "+r["path"],"author/"+r["path"] in logical_to_id)
check("S04 antecedent original_problem_source string",PureWindowsPath(json_docs["S04"]["original_problem_source"])==relay/"continuation_016"/"inputs"/"ORIGINAL_PROBLEM.md",
      "This antecedent is distinct from the supplied copied source and was not opened.")
for r in json_docs["S07"]["files"]:
    check("S07 file path "+r["path"],"author/"+r["path"] in logical_to_id)
for r in json_docs["S14"]["files"]:
    sid=logical_to_id["independent/"+r["relative_path"]]
    expected=relay/PureWindowsPath(by_id[sid]["source_relative_to_relay"])
    check("S14 absolute path "+sid,PureWindowsPath(r["path"])==expected)
for r in json_docs["S17"]["math_files"]:
    basename=PureWindowsPath(r["path"]).name
    sid=logical_to_id["independent/"+basename]
    expected=relay/PureWindowsPath(by_id[sid]["source_relative_to_relay"])
    check("S17 absolute path "+sid,PureWindowsPath(r["path"])==expected)
receipt=json_docs["S21"]
check("S21 source_root string",PureWindowsPath(receipt["source_root"])==author_dir)
for r in receipt["sources"]:
    check("S21 original path "+r["name"],PureWindowsPath(r["path"])==author_dir/r["name"])
    check("S21 snapshot path "+r["name"],PureWindowsPath(r["snapshot"])==independent_dir/"sources"/r["name"])
for sid,d in json_docs.items():
    for key in ("created_utc","utc","at_utc"):
        if key in d:
            datetime.fromisoformat(d[key])
            check(sid+" "+key+" timestamp syntax",True,"Syntax is checked; historical execution time is not authenticated.")

# Every JSON field occurrence (including containers and each array element) is
# classified. Internal consistency never authenticates historical actions.
field_records=[]
historical_keys={"created_utc","utc","at_utc","mathematical_status","original_goal","code_experiments","native_or_verifier_calls","mechanical_status","mathematical_verdict","original_problem_exact_match","status","numerical_experiments","native_model_verifier_calls","mathematical_counterexample_or_gap_found","author_verdict_used_as_premise","fresh_verifier_PASS_claim","original_global_uniqueness_claim","failures_or_revisions_in_this_lane","fresh_verification","complete_read_receipt","read_scope","additional_math_sources_read","external_page_or_API_calls","source_edits","POST"}
path_keys={"path","relative_path","snapshot","snapshot_relative","source_relative_to_relay","source_root","original_problem_source","logical_path","source_id","id","name"}
count_keys={"checksummed_files","complete_source_count","manifest_file_count"}
def classify(doc,path,key,value):
    if key in historical_keys:
        return "historical_self_attestation","The supplied value is read and structurally checked where applicable; the described earlier action, outcome, time, or opinion is not authenticated."
    if key in ("transport_text","transport_normalization"):
        return "fresh_internal_or_structural","Compared with actual raw prompt: CRLF serialization qualifies literal-LF preservation. Explicit LF recovery matches all advertised source bytes; this is not a mathematical gap."
    if key=="source_snapshots_byte_equal":
        return "fresh_internal_or_structural","The three supplied author/independent source pairs are byte equal after LF recovery. No historical files were opened, so the prior external comparison remains unauthenticated."
    if key=="mechanical_sealing_code_ast_parsed":
        return "fresh_internal_or_structural","Both supplied seal.py texts independently parse via ast.parse. This verifies syntax, not the historical parsing action."
    if key=="bytes" or key=="sha256" or key.endswith("_sha256"):
        return "fresh_internal_or_structural","Freshly recomputed from complete recovered supplied sources or checksum text; see per-source binding and 81-check audit."
    if key in path_keys:
        return "fresh_internal_or_structural","Path/ID/name string compared with supplied logical/source/snapshot mapping without opening the referenced historical path."
    if key in count_keys:
        return "fresh_internal_or_structural","Count compared with supplied files/source arrays."
    if "complete_attachment_source_order" in path:
        return "fresh_internal_or_structural","Exact sequence compared with actual attachment headings in the complete packet."
    return "fresh_internal_or_structural","Read as supplied metadata/container/value and checked for JSON structure and declared packet scope; labels do not establish historical actions or mathematical correctness."
def walk(doc,value,path="$",key="<root>"):
    category,basis=classify(doc,path,key,value)
    rec={"document":doc,"json_path":path,"field_key":key,"classification":category,"basis":basis}
    if isinstance(value,dict):
        rec.update({"node_type":"object","keys":list(value)})
    elif isinstance(value,list):
        rec.update({"node_type":"array","length":len(value)})
    else:
        rec.update({"node_type":type(value).__name__,"value":value})
    field_records.append(rec)
    if isinstance(value,dict):
        for k,v in value.items():
            walk(doc,v,path+"."+k,k)
    elif isinstance(value,list):
        for i,v in enumerate(value):
            # Inherit a declaration's historical character for its array leaves.
            walk(doc,v,path+"["+str(i)+"]",key)
for doc,value in json_docs.items():
    walk(doc,value)

report={
    "run_id":"20260910T203748Z_2c3a9f90eb0a","RH_MODE":"AUDIT_RH",
    "scope":"Current supplied input only; mechanical assembly/path/JSON-field audit, no mathematical verdict.",
    "input":{"raw_bytes":len(raw),"raw_sha256":sha(raw),"normalized_bytes":len(lf),"normalized_sha256":sha(lf),"normalization":"CRLF to LF only"},
    "assembly_spans":parts,
    "raw_and_normalized_spans_disjoint_and_cover_all_bytes":True,
    "raw_and_normalized_reassembly_exact":True,
    "scope_boundary_body_equality":first_scope==last_scope,
    "trailing_user_instruction":trailing_request.decode(),
    "audit_code":"source_assembly_audit_v2.py",
    "preserved_preliminary_audit":"source_assembly_audit.py: its final equality assertion initially included the appended verification request; no report was written on that failed run.",
    "scope_boundary_body_sha256_excluding_terminal_newlines":sha(first_scope),
    "path_and_structural_checks":checks,
    "all_path_and_structural_checks_pass":all(x["passed"] for x in checks),
    "json_field_classifications":field_records,
    "json_field_occurrence_count":len(field_records),
    "every_parsed_json_field_and_array_item_classified":True,
    "files_read":["prompt.md","source_binding_audit.json","source_binding_recovered_lf/SOURCE_BINDINGS.json","source_binding_recovered_lf/S11_STATEMENT.md","source_binding_recovered_lf/S25_PROOF.md"]+["source_binding_recovered_lf/"+PurePosixPath(by_id[s]["snapshot_relative"]).name for s in ("S04","S07","S14","S17","S19","S21")],
    "limitations":["Fresh hashes bind the current input. No independent external assembly digest was supplied.","Historical path strings were checked lexically only; no external original file was opened.","CRLF serialization is a transport qualification and not a mathematical gap.","Both existing audit files and recovered source snapshots remain unchanged. No embedded source code is executed."]
}
assert report["all_path_and_structural_checks_pass"]
with (root/"source_assembly_audit.json").open("x",encoding="utf8",newline="\n") as f:
    json.dump(report,f,ensure_ascii=False,indent=2)
    f.write("\n")
print(json.dumps({"assembly_spans":len(parts),"complete_raw_and_normalized_coverage":True,"path_and_structural_checks":len(checks),"all_checks_pass":report["all_path_and_structural_checks_pass"],"json_field_occurrences":len(field_records),"scope_boundary_body_equal":first_scope==last_scope},indent=2))
