"""Exact binding of the complete focus assembly to the reviewed live artifacts.
Read-only; stdout is the complete binding report. No certificate programs run.
"""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime, timezone
import hashlib
import json
import re

P = Path(__file__).resolve().parents[3]/"tasks"/"A1"/"focus_departure"
hashes = {}


def read(path):
    raw = path.read_bytes()
    hashes[str(path)] = hashlib.sha256(raw).hexdigest()
    return raw.decode("utf-8-sig").replace("\r\n", "\n")


def load(path):
    return json.loads(read(path))


assembled = read(P/"ASSEMBLED_FOCUS_REVIEW_PROOF.md")
checks = {}
for match in re.finditer(r"^# Complete executable source: ([^\n]+)\n\n```python\n(.*?)\n```", assembled, re.M|re.S):
    name,body=match.group(1),match.group(2)
    checks["source_"+name]=body.strip()==read(P/name).strip()
for match in re.finditer(r"^# Exact output: ([^\n]+)\n\n```json\n(.*?)\n```", assembled, re.M|re.S):
    name,body=match.group(1),match.group(2)
    checks["output_"+name]=json.loads(body)==load(P/name)

projection_text=assembled.split("# Exact input fixture projection\n",1)[1].split("# Exact output:",1)[0]
projection=json.loads(re.search(r"```json\n(.*?)\n```",projection_text,re.S).group(1))
checks["embedded_projection_matches_file"]=projection==load(P/"CARRYING_INPUT_FIXTURE.json")


def subset_equal(proj,full):
    if isinstance(proj,dict):return all(k in full and subset_equal(v,full[k]) for k,v in proj.items())
    if isinstance(proj,list):
        if len(proj)!=len(full):return False
        return all(subset_equal(x,y) for x,y in zip(proj,full))
    return proj==full


for name in ["REPAIR_RESPONSE.json","DEPARTURE_RESPONSE.json"]:
    # Compact rows retain only the used endpoint, not unused diagnostic samples.
    full=load(P/name);compact=projection[name]
    full_selected={**full,"rows":[full["rows"][-1]]}
    checks["exact_projection_"+name]=subset_equal(compact,full_selected)
old=load(P.parent/"CURRENT_WALL_CERTIFICATE.json")["records"][2:]
checks["base_wall_record_identity"]=projection["CURRENT_WALL_CERTIFICATE_beta3_records"]==old
proof=read(P/"PROOF.md");statement=read(P/"STATEMENT.md");addendum=read(P/"ADDENDUM_FOUNDATION_REPAIR.md")
foundations=read(P.parent/"CARRYING_FOUNDATIONS.md")
checks["complete_proof_embedded"]=proof.strip() in assembled
checks["complete_statement_embedded_twice"]=assembled.count(statement.strip())==2
checks["complete_foundation_repair_embedded"]=addendum.strip() in assembled
checks["complete_fixed_domain_foundations_embedded"]=foundations.strip() in assembled
statement_beta=[]
for side in ["+","−"]:
    token="beta3"+side+"=["
    values=statement.split(token,1)[1].split("]",1)[0]
    statement_beta.extend(F(v.strip().replace("−","-")) for v in values.split(","))
for name in ["REPAIR_RESPONSE.json","DEPARTURE_RESPONSE.json"]:
    checks["statement_beta_identity_"+name]=statement_beta==list(map(F,projection[name]["current_beta_strings"]))
expected_a=[F(0)]*18;expected_a[0]=F(1,2);expected_a[17]=F(-8,5)
expected_b=[F(0)]*18;expected_b[0]=F(7,10);expected_b[1]=F(2,5);expected_b[17]=F(-8,5)
checks["statement_direction_a_identity"]=expected_a==list(map(F,projection["DEPARTURE_RESPONSE.json"]["eta_rational"]))
checks["statement_direction_b_identity"]=expected_b==list(map(F,projection["REPAIR_RESPONSE.json"]["eta_rational"]))

S=2**256
interval=lambda r:(F(int(r["lo_num"]),S),F(int(r["hi_num"]),S))
actual=load(P/"ACTUAL_REPAIR_BOUNDS.json")
cur=interval(actual["actual"]["current_norm"])
end=interval(actual["actual"]["endpoint_norm"])
jp=interval(actual["actual"]["J_prime"])
jinc=interval(actual["actual"]["J_increase"])
inc=interval(actual["actual"]["norm_increase"])
rem=interval(actual["actual"]["nonlinear_remainder_norm"])
first=interval(actual["initial_failed_departure"]["actual_norm"])
firstinc=interval(actual["initial_failed_departure"]["actual_increase"])
checks.update({
    "statement_current_norm": F("14.95")<cur[0]<=cur[1]<F("14.98"),
    "statement_initial_endpoint": first[0]>F("15.1") and firstinc[0]>F(".1"),
    "statement_repair_derivative": F(-19)<jp[0]<=jp[1]<F("-18.5"),
    "statement_repair_endpoint": F("15.4")<end[0]<=end[1]<F("15.55"),
    "statement_repair_increases": inc[0]>F(".4") and jinc[0]>12,
    "statement_repair_remainder": F("4.1")<rem[0]<=rem[1]<F("4.25"),
    "norm_difference_contains_interval_subtraction": inc[0]<=end[0]-cur[1] and inc[1]>=end[1]-cur[0],
    "J_difference_contains_exact_squaring": jinc[0]<=end[0]**2-cur[1]**2 and jinc[1]>=end[1]**2-cur[0]**2,
    "initial_difference_contains_interval_subtraction": firstinc[0]<=first[0]-cur[1] and firstinc[1]>=first[1]-cur[0],
    "turnaround_numeric_hypotheses": jp[1]<F("-18.5") and jinc[0]>12,
})
manifest=[]
for line in read(P/"CHECKSUMS.sha256").splitlines():
    if not line.strip():continue
    expected,name=line.split(None,1);name=name.strip()
    raw=(P/name).read_bytes();got=hashlib.sha256(raw).hexdigest()
    manifest.append({"name":name,"match":expected.lower()==got,"sha256":got})
checks["all_author_manifest_hashes_match"]=all(x["match"] for x in manifest)
print(json.dumps({"timestamp_utc":datetime.now(timezone.utc).isoformat(),"scope":__doc__,"checks":checks,"manifest":manifest,"read_sha256":hashes},indent=2))
assert all(checks.values())
