"""Verify this extracted package using Python's standard library only.
These comparisons check data integrity and bindings. They do not check proofs.
Run without -O.
"""
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import zipfile

if not __debug__:
    sys.exit("Run without -O")
root = Path(__file__).resolve().parent
archive = "CB-HM-20261220.zip"
frozen = "f63a293f472ad1c4963507a25e6a9eba965708c6"
input_sha = "fe5046cc0a50ba052a7203e330322927d425e1690e90c75ebb30032a2ddbb863"
problem_sha = "7884878eb371c879995f9b147f085be054b6f66f1ab8394df5b1cf88bac4166d"

def h(b):
    return sha256(b).hexdigest()

def digest(name):
    return h((root/name).read_bytes())

def read(name):
    return (root/name).read_text("utf8")

def obj(name):
    return json.loads((root/name).read_bytes())

def table(name):
    with (root/name).open("r",encoding="utf8",newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))

def lines(name):
    return [json.loads(l) for l in (root/name).read_bytes().splitlines() if l.strip()]

def records(name):
    return [o["record"] for o in lines(name)]

files = {}
for line in read("SHA256SUMS.txt").splitlines():
    sha, name = line.split("  ",1)
    path = (root/name).resolve()
    assert root in path.parents and name not in files and digest(path)==sha, name
    files[name] = sha
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()
          and p not in (root/archive, root/"SHA256SUMS.txt") and "__pycache__" not in p.parts}
assert set(files)==actual, (set(files)-actual, actual-set(files))
assert len({s.casefold() for s in files})==len(files)
if (root/archive).is_file():
    hashes={**files,"SHA256SUMS.txt":digest("SHA256SUMS.txt")}
    with zipfile.ZipFile(root/archive) as z:
        prefix=archive[:-4]+"/"
        assert len(z.namelist())==len(hashes)
        assert set(z.namelist())=={prefix+n for n in hashes}
        for n,x in hashes.items():
            assert h(z.read(prefix+n))==x,n
print("Hashed files",len(files))

scope = obj("scope.json")
assert scope["baseline"]==frozen
assert digest("prompt.txt")==scope["prompt_sha256"]==input_sha
assert digest("problem.md")==problem_sha
assert scope["Horizon"]=="not run" and scope["Lean"]==scope["mathlib"]=="not used"
assert scope["verification_checkout"]=="887cc46427636bbdd235160a112f9a30ae81d040"
assert scope["generation"]==scope["upstream_rethlas"]=="e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7"
sources=table("sources.tsv")
assert len({r["alias"] for r in sources})==len(sources)
for r in sources:
    n="baseline/"+r["alias"]
    assert digest(n)==r["sha256"] and (root/n).stat().st_size==int(r["bytes"]),n
assert digest("supplement/hm-mirror/pressure-ball.md")=="3b89f4cb69efa100702234bff9112037897055b2c7e60393b594fed09e33e8fe"
assert digest("checks/hm-coverage/oblique_probe.py")==digest("checks/hm/oblique_probe.py")
for f in files:
    if f.startswith("native/") and f.endswith(".jsonl"):
        lines(f)
print("Frozen sources",len(sources),"+ 1 supplement")
status=obj("status.json")
from datetime import datetime
def utc(v):
    return datetime.fromisoformat(v.replace("Z","+00:00"))
start=utc(scope["start_utc"])
deadline=utc(scope["deadline_utc"])
assert (deadline-start).total_seconds()==480*60
assert (utc(scope["no_new_direction_utc"])-start).total_seconds()==400*60
assert status["baseline"]==frozen and status["branch"]==scope["ref"]
assert status["status"]=="INCOMPLETE — OPEN"
assert status["problems"]=={s:"OPEN" for s in ("CB","N","X","T","N2")}
assert not (status["restart_prior_goal"] or status["autorenew"] or status["terminal_verification"])
assert status["terminal_candidate"] is None
assert status["inputs"]["prompt"]==input_sha and status["inputs"]["problem"]==problem_sha
assert set(status["reviews"]).isdisjoint(status["pending"])
if status["paused"]:
    assert not status["pending"]
    assert set(status["reviews"])=={q.name for q in root.glob("review-*") if q.is_dir()}
    final=lines("native/hm/branch_states.jsonl")[-1]
    assert final["record"]["state"]["status"]=="paused_open"
    assert start<=utc(final["timestamp_utc"])<=deadline
    for folder in sorted((root/"native").iterdir()):
        if not folder.is_dir(): continue
        r={v["branch_id"]:v["state"] for v in records("native/"+folder.name+"/branch_states.jsonl")}
        assert all(v.get("status")!="active" for v in r.values()), folder.name
for tag,meta in status["reviews"].items():
    pre=tag+"/"
    binding=obj(pre+"binding.json")
    req=obj(pre+"request.json")
    bind=obj(pre+"scope.json")
    for name,sha in binding["file_sha256"].items():
        assert digest(pre+name)==sha
    for key,name in [("statement","statement.md"),("proof","manuscript.md")]:
        assert req[key].encode()==(root/pre/name).read_bytes()
        assert digest(pre+name)==bind[key+"_sha256"]
        assert req[key] in read(pre+"prompt.md")
    assert binding["run_id"] in read(pre+"prompt.md")
    assert binding["run_id"]==meta["run_id"]
    assert meta["problem_id"]==bind["problem_id"]
    assert meta["proof_sha256"]==bind["proof_sha256"] and meta["statement_sha256"]==bind["statement_sha256"]
    assert meta["run_id"].split("_")[1]==bind["statement_sha256"][:12]
    assert meta["prepared_utc"]==bind["prepared_utc"]
    assert meta["started_utc"]==obj(pre+"started.json")["started"]
    assert meta["finished_utc"]==binding["finished"]
    assert start<=utc(meta["prepared_utc"])<=utc(meta["started_utc"])<=utc(meta["finished_utc"])<=deadline
    if status["paused"]:
        assert meta["run_id"] in read("audit.md") and meta["proof_sha256"] in read("audit.md")
        assert utc(meta["finished_utc"])<=utc(final["timestamp_utc"])
    verdict=binding["verdict"]
    assert verdict==meta["verdict"]
    body=obj(pre+"response-body.json")
    assert set(body)=={"verdict","repair_hints","verification_report"}
    for n in ["verification.json","return.json"]:
        data=obj(pre+n)
        assert verdict==data["verdict"]
        assert all(data[k]==v for k,v in body.items())
    bp="blueprint_verified.md" if verdict=="correct" else "blueprint.md"
    assert digest("native/"+tag+"/"+bp)==digest(pre+"manuscript.md")
    returned=obj(pre+"return.json")
    assert returned["statement"]==req["statement"]
    assert records("native/"+tag+"/verification_reports.jsonl")==[returned]
    assert returned in records("native/hm/verification_reports.jsonl")
    assert records("native/"+tag+"/proof_steps.jsonl")[0]["proof_sha256"]==digest(pre+"manuscript.md")
    assert binding["scope"]==bind["scope"] and binding["response_matches_native"] and binding["input_strings_in_prompt"]
    print("Bound review",tag,binding["run_id"],verdict)
# Source-to-request binding without the generation server.
from runpy import run_path

name="author/rooms-integration.md"
assert digest(name)=="8a3fdb1051d8c01ac3e32944f4c88781ff75b233ecf33e883cfbf9d19e5be9a6"
before,after=read(name).split("## Proof\n",1)
statement=before.split("## Statement\n",1)[1].strip()+"\n"
proof="# theorem thm:mirror-aperture\n\n## statement\n"+statement+"\n## proof\n"+after.strip()+"\n"
assert statement.encode()==(root/"review-rooms/statement.md").read_bytes()
assert proof.encode()==(root/"review-rooms/manuscript.md").read_bytes()
assembler="checks/hm/assemble_loops.py"
assert digest(assembler)=="352409e830f95e42ca7f056d6472d5500528c7f788452d3974faa8af7e197c4e"
s,t=run_path(str(root/assembler))["manuscript"]()
assert s.encode()==(root/"review-loops/statement.md").read_bytes()
assert t.encode()==(root/"review-loops/manuscript.md").read_bytes()
assembler="checks/hm/assemble_tree.py"
assert digest(assembler)=="b3346e1b25bf6e1014b6d1c9b974861cd549e026d5820962c24ca7872fbbb58a"
s,t=run_path(str(root/assembler))["manuscript"]()
assert s.encode()==(root/"review-tree/statement.md").read_bytes()
assert t.encode()==(root/"review-tree/manuscript.md").read_bytes()
assembler="checks/hm/assemble_w5.py"
assert digest(assembler)=="6224ac8a9bf3e5f5805cfbed87669c1fba1b45ef08136e575e591a215c164568"
s,t=run_path(str(root/assembler))["manuscript"]()
assert s.encode()==(root/"review-w5/statement.md").read_bytes()
assert t.encode()==(root/"review-w5/manuscript.md").read_bytes()
assembler="checks/hm/assemble_same.py"
assert digest(assembler)=="921083ec9e9754f08334a9a05c522782fa2edf352a602becb5b564853644d310"
s,t=run_path(str(root/assembler))["manuscript"]()
assert s.encode()==(root/"review-same/statement.md").read_bytes()
assert t.encode()==(root/"review-same/manuscript.md").read_bytes()
assembler="checks/hm/assemble_same_revision.py"
assert digest(assembler)=="9bb9d24e4f902ea47d302931b65111397991d20fc2a34f94e9fe76b4d0bfdb82"
s,t=run_path(str(root/assembler))["manuscript"]()
assert s.encode()==(root/"review-same-02/statement.md").read_bytes()
assert t.encode()==(root/"review-same-02/manuscript.md").read_bytes()
assert digest("review-same/statement.md")==digest("review-same-02/statement.md")
assert status["reviews"]["review-same"]["verdict"]=="wrong"
assert "review-same" in status["superseded"]
print("Five original manuscripts and the complete two-line revision reconstruct exactly")
import subprocess
assert digest("checks/constants.py")=="0ff1661c6fb45e2fa19d9a9e7d297a1d8f19b9556af183e2ba572cc203c85435"
check=subprocess.run([sys.executable,"-I","-B","-X","utf8",str(root/"checks/constants.py")],stdout=subprocess.PIPE,check=True)
assert check.stdout.replace(b"\r\n",b"\n")== (root/"checks/constants.log").read_bytes()
print("Replayed elementary constants")
assert digest("checks/wave-score-check.py")=="652b0b2c92350fbba40a96af6425d991345c13de609d5280e97b896669c5c272"
score=subprocess.run([sys.executable,"-I","-B","-X","utf8",str(root/"checks/wave-score-check.py")],stdout=subprocess.PIPE,check=True)
assert score.stdout.replace(b"\r\n",b"\n")== (root/"checks/wave-score-check.log").read_bytes()
paired=obj("checks/wave-derivative-check.json")
assert paired["input_lf_sha256"]==h((root/"checks/hm/wave_result.jsonl").read_bytes().replace(b"\r\n",b"\n"))
assert paired["floating_only"] and [r["grid"] for r in paired["rows"]]==[[24,18],[36,26],[46,33]]
for r in paired["rows"]:
    assert [v["s"] for v in r["checks"]]==[.5,.25,.125,.0625]
    assert len(r["columns"])==5 and r["columns"][2]=="fixed_condition_10"
    for step in r["checks"]:
        assert len(step["absolute_error"])==5 and step["min_source_fiber_margin"]>0
        assert abs(step["absolute_error"][2]-step["absolute_error"][4])<1e-12
print("Replayed floating score consistency and checked paired-step records")
author_rows=table("author-files.tsv")
assert {r["file"] for r in author_rows}=={f for f in files if f.startswith("author/")}
assert len({r["native_source"] for r in author_rows})==len(author_rows)
for r in author_rows:
    assert r["sha256_reading"]==digest(r["file"])
    assert r["sha256_original"]==digest(r["original_bytes_at"])
    assert "]("+r["file"]+")" in read("author-index.md")
for name in files:
    if name.startswith("versions/"): assert Path(name).stem.endswith("-"+digest(name)[:12]),name
for r in table("link-adjustments.tsv"):
    assert digest(r["reading_path"])==r["reading_sha256"]
    assert digest(r["original_path"])==r["original_sha256"]
    a,b=[re.sub(r"\]\(([^)\s]+)\)","]()",read(r[k])) for k in ("reading_path","original_path")]
    assert a==b
for mode,cases,outputs in (("bounds",4,4),("explore",15,18)):
    summary=obj("checks/replay-"+mode+".json")
    assert summary["mode"]==mode and len(summary["checks"])==cases
    seen=set()
    for test in summary["checks"]:
        assert test["returncode"]==0
        for out in test["outputs"]:
            target="checks/"+test["group"]+"/"+out["file"]
            assert target in files and target not in seen
            seen.add(target)
            raw=(root/target).read_bytes().replace(b"\r\n",b"\n")
            assert h(raw)==out["reference_lf_sha256"]==out["lf_sha256"] and out["same"] is True
            if "body" in out: assert raw==out["body"].encode()
            if "lines" in out: assert len(raw.splitlines())==out["lines"]
    assert len(seen)==outputs
    print("Bound replay", mode, cases, "runs", outputs,"outputs")
trial=obj("checks/offline-replay.json")
assert trial["unchanged"] and trial["commit"]=="draft"
for each in trial["runs"]:
    assert each["success"]
    original=obj("checks/replay-"+each["case"]+".json")
    assert each["outputs"]==[[run["group"],o["file"],o["lf_sha256"],True]
        for run in original["checks"] for o in run["outputs"]]
# Only current, readable files. Historical evidence has paths into frozen source trees.
# Check spelling with case sensitivity even on a case-insensitive host.
from urllib.parse import unquote
import posixpath
from collections import Counter
links=Counter()
all_names=set(files)|{archive,"SHA256SUMS.txt"}
for name in files:
    if not name.endswith(".md"): continue
    parent=Path(name).parent.as_posix()
    if not (parent in (".","author") or parent.startswith("review-")): continue
    if name.endswith("prompt.md"): continue
    for link in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)",read(name)):
        if link.startswith(("#","https://","http://")): continue
        rel=unquote(link.split("#")[0])
        if not rel.endswith(("/","md","tsv","txt","py","log","json","jsonl","zip")): continue
        value=posixpath.normpath(posixpath.join(parent,rel))
        if rel.endswith("/"): assert any(n.startswith(value+"/") for n in files), (name,link)
        else: assert value in all_names,(name,link)
        links[parent]+=1
print("Resolved local document links",sum(links.values()))
print("OK. Byte integrity and bindings only.")
