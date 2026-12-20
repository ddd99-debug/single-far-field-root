"""Verify this extracted package using Python's standard library only.
These comparisons check data integrity and bindings. They do not check proofs.
Run without -O. Execute replay.py separately for the arithmetic checks.
"""
import csv
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import sys
import zipfile

if not __debug__:
    sys.exit("Run without -O")
root = Path(__file__).resolve().parent
archive = "CB-HT-20261220.zip"
frozen = "7321a5d2aca6ced62a99476d2f90f97a220bf9c5"
input_sha = "8dc8f15b0f0fed2799eda977741df2c3a7d4b5da8b29159d0f0fba7c3cfdc7fe"
proof_sha = "155487d6a9aa7c90f695932086dc7bf3763538fc93a3bacbf7f77bb5fbf6cc34"
run_id = "20261220T061929Z_c431fc620369"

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

scope=obj("scope.json")
assert frozen==scope["baseline"]
assert digest("prompt.txt")==scope["prompt_sha256"]==input_sha
assert digest("problem.md")=="7884878eb371c879995f9b147f085be054b6f66f1ab8394df5b1cf88bac4166d"
assert read("work-log.md").splitlines()[0].startswith("完整三维 CB 原题")
assert not any(scope[k] for k in ("old_goal_resumed","prior_queue_resumed"))
assert scope["Horizon"]=="not run" and scope["Lean"]==scope["mathlib"]=="not used"
assert scope["verification_checkout"]=="887cc46427636bbdd235160a112f9a30ae81d040"
assert scope["generation"]==scope["upstream_rethlas"]=="e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7"

sources=table("sources.tsv")
by_alias={r["local_name"]:r for r in sources}
assert len(by_alias)==len(sources)
omitted={"map.md","map-index.tsv","proof_steps.jsonl","failed_paths.jsonl","counterexamples.jsonl"}
assert omitted.issubset(by_alias)
for n,r in by_alias.items():
    assert r["commit"]==frozen and re.fullmatch("[0-9a-f]{64}",r["sha256"])
    if n not in omitted:
        assert digest("baseline/"+n)==r["sha256"],n
assert by_alias["P177.md"]["sha256"]==by_alias["P-all.md"]["sha256"]
archive_refs=set()
for l in read("archived-refs.tsv").splitlines():
    ident,path,blob,oldcommit,sha=l.split("\t")
    assert oldcommit=="35219379611d7b9d278a77239e939e99072511fc"
    f="baseline/"+ident+".md"
    raw=(root/f).read_bytes()
    assert h(raw)==sha
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob
    archive_refs.add(ident)
assert archive_refs=={"C097","C121"}
assert {name.split("/")[-1] for name in files if name.startswith("baseline/") and name.count("/")==1}==(
     set(by_alias)-omitted)|{k+".md" for k in archive_refs}
reviewkeys={"R69","R1421","R806","R147","R151","R252","R1299","R132"}
for k in sorted(reviewkeys):
    d="baseline/"+k
    binding=obj(d+"-binding.json")
    assert binding["proof_sha256"]==digest(d+".md")
    assert binding["service_sources_sha256"]["verification.json"]==digest(d+"-verification.json")
    assert binding["verdict"]==obj(d+"-verification.json")["verdict"]=="correct"
for s in ("verification.json","manuscript.md"):
    assert obj("baseline/fix-binding.json")["file_sha256"][s]==digest("baseline/fix-"+s)
assert obj("baseline/fix-verification.json")["verdict"]=="correct"
oldidx=table("baseline-index.tsv")
assert {r["key"] for r in oldidx if r["status"]=="wrong"}=={"R2285","R1005"}
for row in oldidx:
    n=row["local_name"]
    assert row["path"]==by_alias[n]["path"]
    if row["digest_of"]=="file":
        assert row["digest"]==by_alias[n]["sha256"]
    elif row["digest_of"]=="proof":
        k=n.split("-")[0]
        assert k in reviewkeys and row["digest"]==by_alias[k+".md"]["sha256"]
    else:
        assert row["digest_of"]=="line" and not row["digest"] and n in ("P-all.md","P177.md")
        assert int(row["line"])>0
e="baseline/ledger/"
extracts=table(e+"excerpts.tsv")
for file in ("proof_steps.jsonl","failed_paths.jsonl","counterexamples.jsonl"):
    expected=[r for r in extracts if r["file"]==file]
    raw=(root/e/file).read_bytes().splitlines(keepends=True)
    assert len(raw)==len(expected)>0
    for i,(r,b) in enumerate(zip(expected,raw),1):
        assert int(r["local_line"])==i and h(b)==r["sha256_including_lf"]
        t=json.loads(b)["record"]
        assert r["identifier"]==t.get("id","") and r["branch"]==t.get("branch_id","")
print("Baseline manifest",len(by_alias),"entries including five pointer-only originals")
print("Historical excerpts",len(extracts),"and Rethlas reference pairs",len(reviewkeys))

for name in files:
    if name.endswith(".json"):
        assert obj(name) is not None, name
    if name.endswith(".jsonl"):
        assert all(x is not None for x in lines(name)), name

# One service call, one copy of the result in the stage ledger and one in
# the theorem ledger. The two append timestamps differ.
review="review-tilt/"
target="native/tilt/"
assert {p.name for p in root.glob("review-*")}=={"review-tilt"}
b=obj(review+"binding.json")
s=obj(review+"scope.json")
q=obj(review+"request.json")
reply=obj(review+"return.json")
answer=obj(review+"verification.json")
for n,x in b["file_sha256"].items():
    assert digest(review+n)==x,n
assert set(b["file_sha256"])|{"binding.json"}=={p.name for p in (root/review).iterdir()}
assert b["run_id"]==run_id and b["scope"]==s["scope"]
assert b["response_matches_native"] and b["input_strings_in_prompt"]
assert q["proof"].encode("utf8")==(root/review/"manuscript.md").read_bytes()
assert digest("author/tilted-integrated.md")==s["proof_sha256"]==digest(review+"manuscript.md")==proof_sha
assert s["statement_sha256"]==digest(target+"statement.md")
assert s["problem_id"]==obj(target+"meta.json")["problem_id"]=="cb3d/ht-tilt-20261220"
assert q["statement"]==reply["statement"]==read(target+"statement.md")
assert q["proof"]==records(target+"proof_steps.jsonl")[0]["proof"]
assert all(v in read(review+"prompt.md") for v in (run_id,q["statement"],q["proof"]))
assert q["proof"].count(r"\tag{42}")==q["proof"].count(r"\tag{43}")==1
assert answer==obj(review+"response-body.json")
assert all(answer[k]==reply[k] for k in ("verdict","verification_report","repair_hints"))
assert answer["verdict"]==b["verdict"]=="correct" and reply["endpoint"]==scope["verifier"]
for k in ("critical_errors","gaps"):
    assert b[k]==answer["verification_report"][k]==[]
assert set(n for n in files if n.endswith("/verification_reports.jsonl"))=={
    "native/ht/verification_reports.jsonl",target+"verification_reports.jsonl"}
for d in ("native/ht/",target):
    assert [reply]==records(d+"verification_reports.jsonl")
assert records(target+"branch_states.jsonl")[-1]["state"]["status"]=="verified_localized_theorem_only"
print("Rethlas binding",run_id,b["verdict"],s["scope"])

checks=obj("replay-record.json")
assert len(checks)==9
assert checks[-1]["generated_sha256"]==checks[-1]["audited_sha256"]==proof_sha
assert checks[0]["previous_stdout_equal"] and checks[1]["previous_stdout_equal"]
for row in checks:
    tool="author/"+row["argv"][0]
    assert row["source_sha256"]==digest(tool)
    if row.get("previous_stdout_equal"):
        assert row["output"]==read(tool[:-3]+".txt")
centres=obj("centres.json")
assert [x["file"] for x in centres]==["ms"+c+".npz" for c in "ABCDEFG"]
for r in centres:
    assert "author/"+r["file"] in files
    assert float(r["point_defect"])>1.171 and float(r["excess"])>.22
assert float(centres[0]["volume_bound"])>282
for tag in ("spectrum","roots","pressure"):
    assert digest("native/"+tag+"/statement.md")==digest("problem.md")
for key in ("edge-identity.py","edge.md"):
    assert digest("author/"+key)!=digest("author/superseded/"+key)

# Snapshot, scope and timing consistency.
from datetime import datetime
from collections import Counter
state=obj('status.json')
assert state['state']=='INCOMPLETE — OPEN' and not state['terminal']
assert state['decisions']==dict.fromkeys(['CB','N','X','axial_N2','T'],'OPEN')
assert not any(state[k] for k in ['exact_counterexample','general_uniqueness','old_goal_resumed',
                                'prior_queue_resumed','followup_started','automatic_extension'])
assert state['formalization']=='NOT_LEAN_FORMALIZED'
assert len(state['verification_inputs'])==8 and all(k in files for k in state['verification_inputs'].values())
assert state['native_rethlas_only'] and state['native_review_count']==1 and state['terminal_review_count']==0
assert set(state['reviews'])=={'review-tilt'} and state['superseded']==[]
assert state['generation']==scope['generation'] and state['verifier_checkout']==scope['verification_checkout']
assert state['baseline']==frozen and state['raw_prompt_sha256']==input_sha and state["archive"]==archive
item=state['reviews']['review-tilt']
assert item['run_id']==run_id and item['verdict']=='correct' and not item['terminal']
assert item['scope']==s['scope'] and item['proof_sha256']==proof_sha
assert item['statement_sha256']==s['statement_sha256'] and item['started_utc']==s['started_utc']
when=datetime.fromisoformat
assert item['receipt_recorded_utc']==lines(target+'verification_reports.jsonl')[0]['timestamp_utc']
assert (when(item['receipt_recorded_utc'])-when(item['started_utc'])).total_seconds()==item['seconds_to_ledger']
ck=state['clock']
begin=when(ck['start_utc'])
stop=when(ck['deadline_utc'])
assert (stop-begin).total_seconds()==ck['wall_limit_seconds']==28800
assert begin==when(scope['hk_start_conservatively']) and stop==when(scope['hk_final_deadline'])
assert when(scope['hk_exploration_deadline'])==when(ck['math_direction_cutoff_utc'])
assert when(item['receipt_recorded_utc'])<when(ck['math_direction_cutoff_utc'])
start=begin
markers=re.findall(r'^([0-9\-: ]+) UTC \(\+(\d+)s\)　实体　[^\n]+\n通过　[^\n]+\n待验　[^\n]+',read('work-log.md'),re.M)
assert len(markers)==len(ck['checkpoints'])
for row,(stamp,elapsed) in zip(ck['checkpoints'],markers):
    assert start==when(row['started_utc'])
    end=when(row['checkpoint_utc'])
    assert end==when(stamp+'+00:00')
    assert (end-start).total_seconds()==row['seconds']>0
    assert (end-begin).total_seconds()==row['cumulative_seconds']==int(elapsed)
    assert end<stop
    start=end
assert int(markers[-1][1])==ck['total_at_last_checkpoint']
if state['archive_phase']=='snapshot_before_push':
    assert state['paused'] and len(markers)==6
    current={}
    for step in records('native/ht/branch_states.jsonl'):
        current[step['branch_id']]=step['state']['status']
    assert current==dict.fromkeys('TABC','paused_open')
else:
    assert state['archive_phase']=='working_copy' and not state['paused']
    assert not (root/archive).is_file()
for k,v in state['withdrawn_author_only'].items():
    assert digest(k)!=digest(v)
for x in ['guide','proof_chain','gap','candidate_inputs','reproducibility','historical_inputs','drafts']:
    assert state[x] in files,x
assert all(len(line.split('\t'))==12 for line in read('baseline-index.tsv').splitlines())
assert len(oldidx)==666

# Match frozen outputs against the reviewed source. Arithmetic replay is
# optional and separate. This integrity checker never executes other scripts.
scales=obj('scale-check.json')
from fractions import Fraction
assert scales['manuscript_sha256']==proof_sha
assert len(scales['strict_inequalities'])==48
for e in scales['strict_inequalities']:
    assert Fraction(e['large'])-Fraction(e['small'])==Fraction(e['gap'])>0
assert scales['upper_conormal_multiplier_product']==-1
ident=obj('pressure-identities.json')
assert ident['manuscript_sha256']==proof_sha and len(ident['checks'])==16
assert all(e['residual']=='0' for e in ident['checks'])
# Bind the saved search data to local reproducibility comparisons. Extract
# numerical byte strings directly from the npy members, never loading Python
# objects from an external archive. These are floating-point diagnostics.
import ast
import math
def npy_hashes(k):
    with zipfile.ZipFile(root/'author'/(k+'.npz')) as data:
        assert sorted(data.namelist())==['c.npy','p.npy','params.npy']
        for key in ('params','p','c'):
            raw=data.read(key+'.npy')
            assert raw[:8]==b'\x93NUMPY\x01\x00'
            cut=10+int.from_bytes(raw[8:10],'little')
            header=ast.literal_eval(raw[10:cut].decode('latin1'))
            dtype=header['descr']
            assert dtype in ('<c16','<f8') and not header['fortran_order']
            assert len(raw)-cut==int(dtype[2:])*math.prod(header['shape'])
            yield key,h(raw[cut:])
opt=obj('search-replay.json')
assert opt['plan']==digest('author/fit-inputs.txt')
for k,v in opt['scripts'].items():
    assert v==digest('author/'+k)
assert [i["prefix"] for i in opt["runs"]]==['fit'+j for j in 'ABCDE']+['ms'+j for j in 'ABCDEFG']
for x in opt["runs"]:
    k=x["prefix"]
    assert x['archive_sha256']==digest('author/'+k+'.npz')
    assert x['same_log'] and x['warning_lines']==0 and x['all_arrays_same_bytes']
    txt=read('author/'+k+'.txt').lstrip('\ufeff').strip().encode('utf8')
    assert x['frozen_log']==x['replayed_log']==h(txt)
    for key,sha in npy_hashes(k):
        row=x['arrays'][key]
        assert row['same_bytes'] and row['frozen']==row['replayed']==sha
pilot=obj('pilot-replay.json')
assert pilot['frozen_sha256']==digest('author/fit1.npz')
for key,sha in npy_hashes('fit1'):
    item0=pilot['arrays'][key]
    assert item0['same_bytes'] and item0['frozen']==item0['replayed']==sha
print('Bound twelve stored numerical searches and one earlier pilot to all 39 arrays')
# Cross-check the numbers actually printed for the seven centres.
from fractions import Fraction as Rat
reported=[[v.strip() for v in row.split('|')[1:-1]] for row in read('computations.md').splitlines()
          if row.startswith('| [ms') and '.npz]' in row]
rows=obj("centres.json")
assert len(rows)==len(reported)==7
for actual,row,search in zip(rows,reported,opt['runs'][5:]):
    name=actual["file"]
    assert name==search["prefix"]+'.npz'
    assert row[0]=='['+name+'](author/'+name+')'
    assert list(map(Rat,row[1].split(', ')))==list(map(Rat,search['inputs'][:2]))
    assert int(row[2])==actual["shape_degree"]==int(search['inputs'][3])
    assert int(row[3])==actual["source_orbits"]==search["arrays"]["c"]["shape"][0]
    assert row[4:]==[actual[k] for k in ("volume_bound","excess","point_defect")]
    assert Rat(actual["excess"])>Rat(22,100) and Rat(actual["point_defect"])>1
    assert Rat(actual["horizontal_margin"])>0 and Rat(actual["clearance"])>0
# Index of the proof itself, by original line numbers. Preserve the source
# delimiters, including the placement of two tags in a split environment.
manuscript=read('review-tilt/manuscript.md').splitlines()
jump=[(int(a),int(b)) for a,b in re.findall(r'^\| (\d+)–(\d+) \|',read("theorem-check.md"),re.M)]
assert len(jump)==10 and jump[0][0]==1 and jump[-1][1]==len(manuscript)==856
assert all(y+1==u for (x,y),(u,v) in zip(jump,jump[1:]))
assert all(manuscript[x-1].startswith('#') for x,y in jump)
tags=[int(num) for num in re.findall(r'\\tag\{(\d+)\}',"\n".join(manuscript))]
assert tags==list(range(1,44))
numbers=[(1,3),(4,6),(7,10),(11,18),(19,22),(23,26),(27,31),(32,36),(37,41),(42,43)]
for (x,y),(l,r) in zip(jump,numbers):
    block="\n".join(manuscript[x-1:y])
    assert [int(num) for num in re.findall(r'\\tag\{(\d+)\}',block)]==list(range(l,r+1))
jet=obj('root-jet.json')
assert jet['source_sha256']==digest('author/roots.md')
assert jet['imaginary_t4']=='16384*sigma' and jet['helmholtz_through_order_two']=='0'
assert Fraction(jet['outer_above'])>Fraction(2,3)
assert Fraction(jet['contour_min_over_rho_squared_at_least'])>=Fraction(1,2)
assert [jet['forward_optical_at_multiples_of_pi'][z]['sign'] for z in ['3','5']]==[-1,1]
versions=obj('versions.json')
kinds=Counter(r['kind'] for r in versions)
assert kinds=={'file':9,'prior_reproducible':3,'prior_digest_only':6,'excerpt':1}
assert len({r['quoted_sha256'] for r in versions if r['kind']=='prior_digest_only'})==state['historical_internal_drafts_with_digest_only']
for row in versions:
    assert digest('author/'+row['subject'])==row['package_sha256']
    assert row['quoted_sha256'] in read('author/'+row['quoted_by'])
    assert (row['kind']=='file')==(row['quoted_sha256']==row['package_sha256'])
print("Wall-clock checkpoints",len(markers),"snapshot",state["archive_phase"])

# Only links in this round. Frozen source files retain their original relative
# paths. Filter algebra products of the form [f](x) in source mathematics.
count=0
links=set()
for name in files:
    if not name.endswith('.md') or name.startswith(('native/','baseline/','review-tilt/')):
        continue
    page=root/name
    for url in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)',read(name)):
        if url.startswith(('http://','https://','mailto:')):
            continue
        path,_,anchor=url.partition('#')
        if path and not re.search(r'\.(?:md|py|tsv|jsonl?|txt|npz|zip)$',path):
            continue
        dest=(page.parent/path).resolve() if path else page
        assert root in dest.parents,(name,url)
        key=dest.relative_to(root).as_posix()
        assert key in files or key in (archive,'SHA256SUMS.txt'),(name,url)
        if anchor and not path:
            assert 'id="'+anchor+'"' in read(name),(name,url)
        if name=='author-index.md':
            links.add(key)
        count+=1
auth={k for k in files if k.startswith(('author/','native/'))}
assert auth<=links,auth-links
assert len(list((root/'author').glob('*.md')))==174
print("Checked relative file links and local anchors",count,"author and ledger targets",len(auth))
