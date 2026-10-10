from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
workspace=root.parents[3]
ref=workspace/"data/c018_topology/T038.refs"
def rec(p):
 b=p.read_bytes()
 return {"path":p.relative_to(workspace).as_posix(),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
bindings=json.loads((ref/"INPUT_BINDING.json").read_text(encoding="utf-8"))
checks=[]
for row in bindings["refs"]:
 p=ref/row["reference_path"];r=rec(p)
 if r["sha256"]!=row["sha256"] or r["bytes"]!=row["bytes"]:raise RuntimeError("binding mismatch "+str(p))
 checks.append({**r,"match":True})
for src,dst in [(ref/"USER_TASK.md",root/"TASK_EXACT.md"),(ref/"INPUT_BINDING.json",root/"INPUT_BINDING_EXACT.json")]:
 if dst.exists():raise RuntimeError("append-only collision")
 dst.write_bytes(src.read_bytes())
freeze={"schema":"immutable-single-family-v1","logical_stage":"CB-DEGREE2-LAST-TRIAL-01","problem_id":"c018_topology/T038","at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"mathematical_baseline":"9d314eaa2a617f41d75278fb2b4f30fbf5445e2f","old_single_n":"NOT_PREVIOUSLY_INSTANTIATED","definition_kind":"exact unique integer expression; no sufficiently-large variable; no enumeration","n":"ceil(T)+1","T":"100000+8*M+2*(C+10)+128*L+(128*56)^2+128*132","C":"exp(6)*(6^4+21*6^3+135*6^2+258*6+90)/72","K":"C+2*(9+C)^2","L":"10*(K+1000)","M":"16*C2+448*R3+1792*R4+1024000*C_star","C2":"R2+9+3*exp(36)*((36*exp(36)+1)^2+72)+216*exp(36)","R_m":"2^(m-1)*48^m","C_star":"EXACT P2_COMPLETE_WALL section6 equation(6.2), all recursion/source sums in sections5-6, bound source below","a":"pi*(ceil(T)+1)","b":"a+pi","lambda":["0","pi/2","pi","3*pi/2"],"degrees":["0","floor(sqrt(1+4*n*pi^2)/2)","floor(sqrt(1+8*n*pi^2)/2)","floor(sqrt(1+12*n*pi^2)/2)"],"signs":["-1","(-1)^(floor(sqrt(1+4*n*pi^2)/2)+1)","(-1)^(floor(sqrt(1+8*n*pi^2)/2)+1)","(-1)^(floor(sqrt(1+12*n*pi^2)/2)+1)"],"tie_rule":"nearest integer, ties upward; no actual tie by irrationality of pi^2","real_parameter_budget":"sum_i abs(z_i)<=4/a","height":"sum_i signs_i*z_i*P_degrees_i(d dot omega)","inner":"r<(a+height)/k","outer":"r<b/k","k_d":"original fixed k>0 and d in S2, unchanged; no numerical k/d choice","incidence":"coefficient-one exp(i*k*d dot x)","normalization":"FF4: s=exp(ikr)F/(4pi*r)+O(r^-2); A_l=k*F_l/(4pi)","geometry":{"gap":"pi/(2*k)","support":"b/k","witness_center":"(a+pi/2)*d/k","witness_radius":"pi/(8*k)","reach":"old normal-chord formula with Z=4/a,G1=J*(J+1)*Z/2,G2=3*J*(J+1)*Z/2, divided by k; fixed positive","all_order":"fixed four Legendre degrees; compact real coefficient ball","topology":"both ball-like, complete material/boundary/own exterior connected"},"binding_proof":rec(root/"OLD_THRESHOLD_BINDING_PROOF.md"),"old_modules":[rec(ref/"baseline/review_packet001"/x) for x in ["STATEMENT.md","PROOF.md","P2_COMPLETE_WALL.md","P3_UNIFORM_ASYMPTOTIC.md","P4_HANKEL_AND_OUTGOING.md"]],"no_H2_used_to_select":True,"immutable_no_radius_degree_source_budget_change":True}
dest=root/"FAMILY_FREEZE.json"
if dest.exists():raise RuntimeError("FAMILY_FREEZE already exists; never overwrite")
dest.write_text(json.dumps(freeze,ensure_ascii=False,indent=2),encoding="utf-8")
receipt={"at":freeze["at"],"family":rec(dest),"source_checks":checks,"math_meaning":"binding only; proof in OLD_THRESHOLD_BINDING_PROOF; no degree2 result"}
(root/"FAMILY_FREEZE_RECEIPT.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"freeze":rec(dest),"old_inputs_all_equal":True,"n_definition":freeze["n"],"at":freeze["at"]},ensure_ascii=False))

