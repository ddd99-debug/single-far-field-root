"""Local W8 author checks only: no network, models, PDE solver or verification."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, datetime

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "results" / "W8"
SRC = ROOT / "input" / "sources"
assert (ROOT / "data" / "W8.md").is_file()
assert OUT.resolve().is_relative_to(ROOT.resolve())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def lines(path):
    return len(path.read_text(encoding="utf-8-sig").splitlines())
def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

coverage = {
 "W7_STATEMENT.md": "all",
 "W7_PROOF.md": [[1,1543]],
 "W7_DEPENDENCIES.md": "all",
 "W7_EXTERNAL_REFS.json": "all",
 "W7_REVIEW_RAW.json": "all",
 "W7_NATIVE.json": "all",
 "W7_SUBMISSION_BINDING.json": "all",
 "W7_RESULT.md": "all",
 "W7_ROUTES.md": "all",
 "W7_FORCED_AUDIT.md": "all",
 "W7_LITERATURE.md": "all",
 "W7_ARCHITECTURE.md": "all",
 "BE009.md": [[1,180],[374,1013],[1184,1254]],
 "AC6.md": [[1,273],[372,441],[576,832],[902,1107]],
 "AFFC.md": [[1,275],[763,1197]],
 "W4_SUBMITTED_STATEMENT.md": [[1,155]],
 "W4_SUBMITTED_PROOF.md": [[1,487]],
 "W6_PROOF.md": [[1,131],[283,536]],
 "W6_MATHEMATICAL_STATEMENT.md": "all",
 "W6_DEPENDENCIES.md": "all",
 "W6_SOURCE_BINDINGS.json": []
}
notes = {
 "W7_PROOF.md": "All new Parts G/M/R/A/H/E personally read. Truncation repairs separately reread 1026-1050, 1051-1300 and 1491-1543. Appended dependencies/references personally read as full separate immutable files; no whole appended-proof reading claim.",
 "BE009.md": "Complete used geometry/moments/complement/load/receiver/cell arguments read. Unread historical analytic-continuation foundations and approximation/zero-chart proof not adopted anew.",
 "AC6.md": "Fixed definitions, whole consumed outer weak/shape and selector arguments read. Earlier phase/profile-existence foundations remain inherited; no new selection.",
 "AFFC.md": "Whole fixed-housing source transfer, chart/cost range arguments read. Earlier quadrature and balancing construction not reaudited.",
 "W4_SUBMITTED_PROOF.md": "Entire mathematical proof read; appended submission metadata not personally read. Historical source-existence interface remains scoped.",
 "W4_SUBMITTED_STATEMENT.md": "Entire W4 mathematical statement read; appended original project task not consumed.",
 "W6_PROOF.md": "Frozen-witness audit and complete consumed Part II sections4-5 read. Other arguments not adopted.",
 "W6_SOURCE_BINDINGS.json": "Bound index metadata and hash check only; not a personal content read.",
}
index = json.loads((SRC / "BOUND_SOURCE_INDEX.json").read_text(encoding="utf-8-sig"))
entries = []
for item in index:
    name = item["local_alias"]
    path = SRC / name
    count = lines(path)
    cov = coverage[name]
    ranges = [[1,count]] if cov == "all" else cov
    for lo, hi in ranges:
        assert 1 <= lo <= hi <= count, (name, lo, hi, count)
    covered = {i for lo,hi in ranges for i in range(lo,hi+1)}
    unread = []
    start = None
    for i in range(1,count+2):
        if i <= count and i not in covered:
            if start is None: start=i
        elif start is not None:
            unread.append([start,i-1]); start=None
    actual=sha(path)
    entries.append({
        "local_path": "input/sources/"+name,
        "source_commit": item.get("ref"),
        "source_path": item.get("path"),
        "expected_sha256":item["sha256"],
        "actual_sha256":actual,
        "hash_match":actual == item["sha256"],
        "actual_bytes":path.stat().st_size,
        "line_count":count,
        "personal_read_status":"DIRECT_READ_USED_ARGUMENTS" if ranges else "HASH_ONLY_NOT_READ",
        "personal_read_ranges_1_based_inclusive":ranges,
        "unread_ranges_1_based_inclusive":unread,
        "inherited_reading_claim_as_personal":False,
        "notes":notes.get(name,"Personally read in full; historical status preserved."),
    })
assert all(e["hash_match"] for e in entries), "Source byte mismatch: do not repair automatically."

task = ROOT / "data" / "W8.md"
ledger = {
 "problem_id":"W8",
 "workspace_only":True,
 "task":{"path":"data/W8.md","sha256":sha(task),"personal_read":"entire before reasoning","line_count":lines(task)},
 "index":{"path":"input/sources/BOUND_SOURCE_INDEX.json","sha256":sha(SRC/"BOUND_SOURCE_INDEX.json"),"personal_read":"entire"},
 "reading_method":"Direct Get-Content output inspected in this author conversation; hashes computed separately. This script records declared observed coverage; it does not infer reading from file access.",
 "navigation_only":"Heading searches of bound predecessor proofs preceded selective full argument reads.",
 "inherited_ledger":"W7 dependency/reference and audit ledgers read as provenance; their historical personal-read assertions are not this author's personal reading.",
 "local_skills_read":[
  ".agents/skills/obtain-immediate-conclusions/SKILL.md",
  ".agents/skills/direct-proving/SKILL.md",
  ".agents/skills/construct-counterexamples/SKILL.md",
  ".agents/skills/identify-key-failures/SKILL.md"],
 "global_skill_status":"rh-workflow is requested by standing preference; its catalogued path is outside the authorized workspace and was not accessed. Native local Rethlas memory and the finite workspace contract were used.",
 "external_papers_read":[],
 "external_search_calls":0,
 "sources":entries
}
write_json(OUT/"SOURCE_READ_LEDGER.json",ledger)

arith = {
 "entry_lower": F(2,5)-F(33,128)-F(1,32)-F(1,192),
 "conditional_endpoint_upper": F(1,32)+F(1,48),
 "conditional_slack": F(203,3840)-F(5,96),
 "conditional_first_half_lower": F(203,3840)
}
assert arith["entry_lower"] == F(203,1920)
assert arith["conditional_endpoint_upper"] == F(5,96)
assert arith["conditional_slack"] == F(1,1280)

required = [
 "MATHEMATICAL_STATEMENT.md","PROOF.md","ACTUAL_FORCING_AND_MATCHING.md",
 "RANGE_AND_BUDGET.md","FIRST_UNPROVED_ARROW.md","DEPENDENCIES.md",
 "SOURCE_READ_LEDGER.json","RESULT.md","STATE_DELTA.json",
 "DEPENDENCY_GRAPH.mmd","AUTHOR_PREFLIGHT.md","REVIEW/README.md"
]
for name in required:
    assert (OUT/name).is_file() and (OUT/name).stat().st_size > 0, name
state=json.loads((OUT/"STATE_DELTA.json").read_text(encoding="utf-8"))
assert state["terminal_verdict"] == "CHECKPOINT"
assert state["classification"] == "D NO_NEW_CARRYING_ESTIMATE"
assert state["review_calls"] == state["model_backed_search_calls"] == state["spawned_models"] == 0
w7=json.loads((SRC/"W7_REVIEW_RAW.json").read_text(encoding="utf-8-sig"))
actual_w7=w7["structuredContent"]["result"]
assert actual_w7["verdict"]=="wrong" and actual_w7["accepted"] is False
assert not (OUT/"blueprint_verified.md").exists()

raw = {
 "script":"results/W8/scripts/check_package.py",
 "checks":"author arithmetic/source-byte/package checks only",
 "utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "exact_arithmetic":{k:str(v) for k,v in arith.items()},
 "bound_source_count":len(entries),
 "all_bound_hashes_match":True,
 "required_files_present":required,
 "W7_actual_return":{"verdict":actual_w7["verdict"],"accepted":actual_w7["accepted"]},
 "pde_numerics_performed":False,
 "independent_review_performed":False,
 "denials":[],
 "result":"local checks passed"
}
write_json(OUT/"SCRIPT_CHECK_RAW.json",raw)
files=[p for p in OUT.rglob("*") if p.is_file() and p.name not in {"CHECKSUMS.sha256","AUTHOR_FREEZE.json"}]
freeze={
 "problem_id":"W8","role":"sole_author","classification":"D NO_NEW_CARRYING_ESTIMATE",
 "terminal_verdict":"CHECKPOINT","accepted":False,"review_status":"not called; root owns sole full review",
 "utc":raw["utc"],"task_sha256":sha(task),
 "source_index_sha256":sha(SRC/"BOUND_SOURCE_INDEX.json"),
 "payload_files":[{"path":p.relative_to(ROOT).as_posix(),"bytes":p.stat().st_size,"sha256":sha(p)} for p in sorted(files)],
 "scope":"completed finite author packet, not independent acceptance or publication",
 "owned_background_research_jobs_started":0
}
write_json(OUT/"AUTHOR_FREEZE.json",freeze)
all_files=[p for p in OUT.rglob("*") if p.is_file() and p.name!="CHECKSUMS.sha256"]
mem=ROOT/"memory"/"W8"
if mem.exists():
    all_files += [p for p in mem.rglob("*") if p.is_file()]
manifest="".join(sha(p)+"  "+p.relative_to(ROOT).as_posix()+"\n" for p in sorted(all_files))
(OUT/"CHECKSUMS.sha256").write_text(manifest,encoding="utf-8")
print(json.dumps({"status":"local checks passed","source_hashes":len(entries),"arithmetic":{k:str(v) for k,v in arith.items()},"manifest_entries":len(all_files),"response_certified":False},ensure_ascii=False))

