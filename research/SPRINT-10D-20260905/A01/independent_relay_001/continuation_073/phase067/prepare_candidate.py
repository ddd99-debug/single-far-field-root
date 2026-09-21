from pathlib import Path
import json,hashlib,datetime,urllib.request
p=Path(__file__).resolve().parent
root=p.parents[3]
for src,dst in [('S.md','S0_UNSUBMITTED.md'),('P_CORE.md','P_CORE0_UNSUBMITTED.md')]:
    if (p/dst).exists(): raise RuntimeError('Already prepared '+dst)
    (p/dst).write_bytes((p/src).read_bytes())
def repl(t,a,b):
    if t.count(a)!=1: raise RuntimeError('Replacement count '+str(t.count(a))+': '+a[:80])
    return t.replace(a,b)
s=(p/'S.md').read_text(encoding='utf-8')
s=repl(s,' v_e^phys(y):=u_e(O_e T_(D_e)y)/A_e\n       - sum_j c_(e,j) phi_j(y) ->0 in H1(B_T),',' ||u_e composed with O_e T_(D_e)/A_e\n       - sum_j c_(e,j) phi_j||_H1(B_T) ->0,')
s=repl(s,'In the rest of this statement write V_e=u_e composed with O_e T_(D_e), divided by A_e (so the preceding displayed convergence concerns V_e minus the sum).','Write V_e=u_e composed with O_e T_(D_e), divided by A_e.')
anchor='On each fixed patch away from passages there is also the actual full-field asymptotic, uniformly in angular variables,'
s=repl(s,anchor,'There is also a union conclusion without the disjointness assumption: for EVERY smooth radial K_(e,rho) with this C0 bound, if C_e^phys union K_(e,rho) is original-admissible, its complete far field differs from that of C_e^phys, even if the sets overlap or their closures touch. Here no trace of u_e inside C is asserted. This last conclusion combines the new disjoint-target result with the old complete exposed-component rigidity proof, supplied in full.\n\n'+anchor)
s=repl(s,'Collision with C is loss of this separated construction; it is NOT declared to exclude every admissible touching/overlapping original endpoint.','The nearby radial union endpoint is excluded by A even if contact/overlap is permitted; no claim about every touching/overlapping original endpoint follows.')
(p/'S.md').write_text(s,encoding='utf-8',newline='\n')
t=(p/'P_CORE.md').read_text(encoding='utf-8')
t=repl(t,'The appended phase040 proof A, foundations F and finite exact arithmetic text are complete dependencies. No old verdict is used as a premise. We use its actual three-mode field, full complement inverse, linked original-plane load and normalized H1 convergence. The old affine endpoint argument is not a proof of the new nonaffine conclusion. All new arguments are below.','The appended phase040 proof A, foundations F and finite exact arithmetic text, and the complete phase033 exposed-component proof, are the complete dependencies. No old verdict is used as a premise. We use the actual three-mode field, full complement inverse, linked original-plane load and normalized H1 convergence, and the precise old shared-component rigidity only for the union endpoint. The old affine endpoint argument is not a proof of the new nonaffine conclusion. All new arguments are below.')
extra='''For the additional union conclusion, first note that this particular C_e has connected interior and connected boundary. For a small positive number t, {a>t} is S2 with six disjoint near-round open disks removed: near each isolated zero a has positive quadratic leading part and strictly positive small radial derivative, and away from those six neighborhoods a has a positive minimum. Its boundary consists of six circles, and its closure is connected. The radial interval of C_e over omega is nonempty exactly when a(omega)>4e^2/(L-R)^2. The interval varies continuously; therefore the solid is connected. Its boundary is the two radial root sheets joined at their common middle-radius rim along those circles. Each sheet is connected and they meet, so the full smooth boundary is connected. The old diffeomorphism preserves these facts.

Let D1=C_e^phys and D2=C_e^phys union K, with D2 original-admissible, and suppose their far fields agree. An outer common-wall patch near S_L is untouched by K because K lies below a fixed radius strictly less than L. Its exterior radial collar reaches infinity, so it is an exposed shared patch. The complete phase033 exposed-component rigidity theorem (statement and full finite-order/contact proof appended) makes the ENTIRE connected boundary of C_e^phys a shared boundary component of D2. If C_e^phys intersects K, their open union is connected. A path in that union from a point of C_e^phys to the origin in K must cross boundary C_e^phys, which is now part of boundary D2 and cannot lie in the open D2. Contradiction. If the two open sets are disjoint but their closures meet, the union cannot have a one-sided smooth boundary: the connected local interior half-chart at a contact point would meet two different open components and join them. Hence admissibility in the disjoint-open case forces positive separation of the two compact closures. That case has already been excluded by (A1). This proves the whole union conclusion. It uses the old rigidity proof only at its exact exposed same-plane scope; no equality in inaccessible fluid, source deletion or smooth limit is assumed.

'''
t=repl(t,'## 5. Full six-passage tunneling: no radiation rank truncation',extra+'## 5. Full six-passage tunneling: no radiation rank truncation')
(p/'P_CORE.md').write_text(t,encoding='utf-8',newline='\n')
deps=[('phase040_complete_P',root/'results/c018_original/C018_NATIVE_LEAD_001/phase_040/P.md'),('phase033_complete_C',root/'results/c018_original/C018_NATIVE_LEAD_001/phase_033/C.md')]
proof=(p/'P_CORE.md').read_bytes()
db=[]
for label,path in deps:
    data=path.read_bytes()
    (p/(label+'.md')).write_bytes(data)
    proof+=('\n\n---\n# COMPLETE EXACT REUSED DEPENDENCY: '+label+'\n\n').encode()+data
    db.append({'label':label,'source':str(path.relative_to(root)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'CRLF':data.count(b'\r\n'),'LF':data.count(b'\n')})
sb=(p/'S.md').read_bytes()
for name,data in [('P.md',proof),('SUBMITTED_STATEMENT.md',sb),('SUBMITTED_PROOF.md',proof)]:
    if (p/name).exists(): raise RuntimeError('Refusing to overwrite '+name)
    (p/name).write_bytes(data)
req={'statement':sb.decode('utf-8'),'proof':proof.decode('utf-8')}
(p/'req1.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
binding={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','tool':'verify_proof_service','configured_timeout_seconds':3600,'scope':'S(A-D), including A union endpoint; original UNRESOLVED','dependencies':db,'files':{name:{'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'CRLF':data.count(b'\r\n'),'LF':data.count(b'\n')} for name,data in [('SUBMITTED_STATEMENT.md',sb),('SUBMITTED_PROOF.md',proof)]},'transport':'Exact UTF8 strings; preserved old dependency CRLF bytes in mixed-newline proof'}
(p/'REQUEST_BINDING_PRE.json').write_text(json.dumps(binding,indent=2),encoding='utf-8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=15) as r: h=r.read()
    (p/'HEALTH_RAW.json').write_bytes(h)
    binding['observed_health']=json.loads(h)
except Exception as e: binding['health_error']=repr(e)
print(json.dumps(binding,indent=2))
