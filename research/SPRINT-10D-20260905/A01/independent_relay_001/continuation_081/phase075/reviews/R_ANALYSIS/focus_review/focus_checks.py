"""Bounded exact replay for the two already prescribed A1 beta3 departures.

Reads author fixtures without changing them. Replays all angular integrals,
exact geometry, available whole-wall majorants and three cells per surface,
then independently propagates every available physical error with Fraction.
Missing endpoint or derivative certificates are explicitly reported pending.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import types
import sys
from datetime import datetime, timezone

PHASE = Path(__file__).resolve().parents[3]
A1 = PHASE / "tasks" / "A1"
P = A1 / "focus_departure"
hashes = {}


def read(path):
    raw = path.read_bytes()
    hashes[str(path)] = hashlib.sha256(raw).hexdigest()
    return raw.decode("utf-8-sig").replace("\r\n", "\n")


def load(path):
    return json.loads(read(path))


def rationals(pairs):
    return [[F(str(x)) for x in pair] for pair in pairs]


previous = load(A1 / "CURRENT_RESPONSE.json")["rows"][-1]
base_wall = load(A1 / "CURRENT_WALL_CERTIFICATE.json")["records"][2:]
cases = {"initial": load(P / "DEPARTURE_RESPONSE.json"), "repair": load(P / "REPAIR_RESPONSE.json")}
geometry = {}
for key, data in cases.items():
    beta = list(map(F, data["current_beta_strings"]))
    eta = list(map(F, data["eta_rational"]))
    endpoint = [x+y for x,y in zip(beta,eta)]
    plus_width = 4 + endpoint[8] - endpoint[17]
    minus_width = 4 + endpoint[9] - endpoint[0]
    geometry[key] = {
        "current_exactly_previous_endpoint": beta == list(map(F, previous["beta_rational"])),
        "base_trials_exactly_previous": all(rationals(x["coeffs"]) == rationals(y["coeffs"]) for x,y in zip(data["base"],previous["shapes"])),
        "endpoint_exact_beta_plus_eta": endpoint == list(map(F,data["rows"][-1]["beta_rational"])),
        "whole_segment_in_box": all(F(-1,5) <= x <= F(9,5) for x in beta+endpoint),
        "positive_pole_width": str(plus_width), "negative_pole_width": str(minus_width),
        "both_widths_exceed_22_over_7": min(plus_width,minus_width) > F(22,7),
        "minus_north_speed_exact_8_over_5": abs(eta[17]) == F(8,5) == max(map(abs,eta)),
        "all_trial_vectors_have_73_modes": all(len(v)==73 for v in [data["base"][0]["coeffs"],data["base"][1]["coeffs"],*data["selected_derivative_coeffs"],data["rows"][-1]["shapes"][0]["coeffs"],data["rows"][-1]["shapes"][1]["coeffs"]]),
    }
shared = {
    "minus_endpoint_geometry": cases["initial"]["rows"][-1]["beta_rational"][9:] == cases["repair"]["rows"][-1]["beta_rational"][9:],
    "minus_endpoint_trial": cases["initial"]["rows"][-1]["shapes"][1]["coeffs"] == cases["repair"]["rows"][-1]["shapes"][1]["coeffs"],
    "minus_current_derivative_trial": cases["initial"]["selected_derivative_coeffs"][1] == cases["repair"]["selected_derivative_coeffs"][1],
    "minus_current_control": cases["initial"]["eta_rational"][9:] == cases["repair"]["eta_rational"][9:],
}

nm = types.ModuleType("focus_norm_support")
nm.__file__ = str(P / "norm_support.py")
exec(compile(read(P/"norm_support.py"),"focus_norm_support.py","exec"),nm.__dict__)
norm_results = {}; norm_records = {}
for key,data in cases.items():
    bp,bm = [nm.trialpoly(z) for z in data["base"]]
    wp,wm = [nm.trialpoly({"coeffs":z}) for z in data["selected_derivative_coeffs"]]
    ep,em = [nm.trialpoly(z) for z in data["rows"][-1]["shapes"]]
    b=nm.normpair(bp,bm);w=nm.normpair(wp,wm)
    lin=nm.normpair(nm.padd(bp,wp),nm.padd(bm,wm));end=nm.normpair(ep,em)
    rem=nm.normpair(nm.padd(ep,nm.pscale(nm.padd(bp,wp),-1)),nm.padd(em,nm.pscale(nm.padd(bm,wm),-1)))
    vals={"current_norm":b,"derivative_trial_norm":w,"linear_trial_norm":lin,
          "selected_half_J_slope_trial":(lin.sq()-b.sq()-w.sq())/2,
          "endpoint_trial_norm":end,"endpoint_linear_remainder_trial_norm":rem}
    name="INITIAL_NORM_CERTIFICATE.json" if key=="initial" else "REPAIR_NORM_CERTIFICATE.json"
    nr=load(P/name);norm_records[key]=nr
    norm_results[key]={"all_integer_endpoints_match":{k:v.record()==nr[k] for k,v in vals.items()},
                       "rerun_records":{k:v.record() for k,v in vals.items()}}

z=types.ModuleType("interval_support");z.__file__=str(P/"interval_support.py")
exec(compile(read(P/"interval_support.py"),"focus_interval_support.py","exec"),z.__dict__)
sys.modules["interval_support"]=z
wall=types.ModuleType("focus_wall");wall.__file__=str(P/"repair_wall_certificate.py")
wall_source=read(P/"repair_wall_certificate.py")
exec(compile(wall_source.split("records=[];start=time.time()")[0],"focus_wall_definitions.py","exec"),wall.__dict__)
repair_wall=load(P/"REPAIR_WALL_CERTIFICATE.json")["records"]
initial_endpoint=load(P/"INITIAL_ENDPOINT_PLUS_CERTIFICATE.json")["records"][0]
surface_inputs=[("repair",r) for r in repair_wall]+[("initial",initial_endpoint)]
extra=P/"INITIAL_DERIVATIVE_PLUS_CERTIFICATE.json"
if extra.exists():
    surface_inputs += [("initial",r) for r in load(extra)["records"]]
wall_results=[]
for key,record in surface_inputs:
    data=cases[key];side=0 if record["side"]=="plus" else 1
    if record["mode"]=="derivative":
        beta=[z.dec(v) for v in data["current_beta_strings"][9*side:9*(side+1)]]
        co=wall.decode(data["base"][side]["coeffs"]);wco=wall.decode(data["selected_derivative_coeffs"][side])
        eta=[z.dec(v) for v in data["eta_rational"][9*side:9*(side+1)]]
        H=max(abs(F(v)) for v in data["eta_rational"][9*side:9*(side+1)])
        K=z.cauchy_bound(wco,wall.hconstants(72))-2+z.dec(str(H))*z.I.rat(65**8,64**8)*wall.radial_derivative_majorant(co)
    else:
        row=data["rows"][-1];beta=[z.dec(v) for v in row["beta_rational"][9*side:9*(side+1)]]
        co=wall.decode(row["shapes"][side]["coeffs"]);wco=eta=None;K=z.cauchy_bound(co,wall.hconstants(72))
    ratio=z.I.rat(1,8);rem=K*z.power(ratio,21)/(1-ratio)
    drem=K*64*z.power(ratio,20)*(21-20*ratio)/(1-ratio).sq()
    cells=[]
    for cell in [0,255,511]:
        jet=wall.jets(beta,z.I.rat(2*cell+1-512,512),co,wco,eta);delta=z.I.rat(1,512)
        vb=sum((z.crabs(v)*z.power(delta,q) for q,v in enumerate(jet)),z.I())+rem
        db=sum((z.crabs(jet[q])*q*z.power(delta,q-1) for q in range(1,21)),z.I())+drem
        cells.append({"cell":cell,"value_below_record":vb.h<=int(record["sup_value"]["hi_num"]),"dmu_below_record":db.h<=int(record["sup_dmu"]["hi_num"])})
    wall_results.append({"case":key,"mode":record["mode"],"side":record["side"],"K_exact_match":K.record()==record["K"],"tail_exact_match":rem.record()==record["tail_value"],"dmu_tail_exact_match":drem.record()==record["tail_dmu"],"cells":cells})

S=2**256
interval=lambda r:(F(int(r["lo_num"]),S),F(int(r["hi_num"]),S))
upper=lambda r:F(int(r["hi_num"]),S)
E0=512*sum(F(40,29)*upper(r["sup_dmu"])+8*upper(r["sup_value"]) for r in base_wall)
EA=8192*sum(upper(repair_wall[s]["sup_value"])+max(abs(F(v)) for v in cases["repair"]["eta_rational"][9*s:9*(s+1)])*(F(45,29)*upper(base_wall[s]["sup_dmu"])+7*upper(base_wall[s]["sup_value"])) for s in range(2))
nr=norm_records["repair"];pe=E0*upper(nr["derivative_trial_norm"])+(upper(nr["current_norm"])+E0)*EA
sl,sh=interval(nr["selected_half_J_slope_trial"])
jlo,jhi=2*(sl-pe),2*(sh+pe)
checkpoint=load(P/"CURRENT_REPAIR_DERIVATIVE_BOUNDS.json")
stored_j=interval(checkpoint["actual_J_prime"])
propagation={"repair_derivative_checkpoint_contains_independent_interval":stored_j[0]<=jlo<=jhi<=stored_j[1],"repair_actual_current_Jprime_negative":jhi<0}
pending=[]
if len(repair_wall)<4:
    pending.append("Repair endpoint whole-wall records incomplete")
else:
    for key in ["initial","repair"]:
        endpoint_rows=[initial_endpoint,repair_wall[3]] if key=="initial" else repair_wall[2:]
        E1=512*sum(F(40,29)*upper(r["sup_dmu"])+8*upper(r["sup_value"]) for r in endpoint_rows)
        el,eh=interval(norm_records[key]["endpoint_trial_norm"]);bl,bh=interval(norm_records[key]["current_norm"])
        propagation[key+"_endpoint_increases_actual_norm"]=el-E1>bh+E0
        propagation[key+"_actual_norm_increase_lower_exact"]=str(el-E1-bh-E0)
limitations=[]
if not extra.exists():limitations.append("Actual negative initial derivative is certified only for repair b; initial a slope remains finite-trial diagnostic, as explicitly selected by the root at 02:59 UTC")
actual_path=P/"ACTUAL_REPAIR_BOUNDS.json"
if actual_path.exists():
    actual=load(actual_path)
    if len(repair_wall)==4:
        E1=512*sum(F(40,29)*upper(r["sup_dmu"])+8*upper(r["sup_value"]) for r in repair_wall[2:])
        propagation["stored_current_error_covers_exact"]=E0<=upper(actual["errors"]["current"])
        propagation["stored_derivative_error_covers_exact"]=EA<=upper(actual["errors"]["derivative"])
        propagation["stored_endpoint_error_covers_exact"]=E1<=upper(actual["errors"]["endpoint"])
        propagation["stored_half_pairing_error_covers_exact"]=pe<=upper(actual["errors"]["half_J_pairing"])
        final_j=interval(actual["actual"]["J_prime"])
        propagation["final_Jprime_contains_independent_interval"]=final_j[0]<=jlo<=jhi<=final_j[1]
        for key,nkey,err in [("current_norm","current_norm",E0),("derivative_norm","derivative_trial_norm",EA),("linear_norm","linear_trial_norm",E0+EA),("endpoint_norm","endpoint_trial_norm",E1),("nonlinear_remainder_norm","endpoint_linear_remainder_trial_norm",E0+EA+E1)]:
            lo,hi=interval(nr[nkey]);alo,ahi=interval(actual["actual"][key]);propagation["stored_repair_"+key+"_contains_exact_propagation"]=alo<=lo-err<=hi+err<=ahi
        Ei=512*sum(F(40,29)*upper(r["sup_dmu"])+8*upper(r["sup_value"]) for r in [initial_endpoint,repair_wall[3]])
        first=actual["initial_failed_departure"]
        propagation["stored_initial_endpoint_error_covers_exact"]=Ei<=upper(first["endpoint_error"])
        lo,hi=interval(norm_records["initial"]["endpoint_trial_norm"]);alo,ahi=interval(first["actual_norm"])
        propagation["stored_initial_endpoint_norm_contains_exact_propagation"]=alo<=lo-Ei<=hi+Ei<=ahi
else:pending.append("Final ACTUAL_REPAIR_BOUNDS.json not yet present")

for name in ["PROOF.md","RESULT.md","ADDENDUM_FOUNDATION_REPAIR.md","assemble_repair_bounds.py","current_derivative_checkpoint.py","geometry_audit.py","GEOMETRY_AUDIT.json","initial_endpoint_certificate.py","initial_norm_certificate.py","repair_norm_certificate.py"]:
    if (P/name).exists():read(P/name)
    else:pending.append(name+" not yet present")
if (P/"STATEMENT.md").exists():read(P/"STATEMENT.md")
result={"review_timestamp_utc":datetime.now(timezone.utc).isoformat(),"scope":__doc__,"geometry":geometry,"shared_minus_identities":shared,"all_angle_replay":norm_results,"available_wall_replay":wall_results,"independent_fraction_propagation":propagation,"pending":pending,"scope_limitations":limitations,"read_sha256":hashes}
print(json.dumps(result,indent=2))
assert all(all(v["all_integer_endpoints_match"].values()) for v in norm_results.values())
assert all(v for v in propagation.values() if isinstance(v,bool))
