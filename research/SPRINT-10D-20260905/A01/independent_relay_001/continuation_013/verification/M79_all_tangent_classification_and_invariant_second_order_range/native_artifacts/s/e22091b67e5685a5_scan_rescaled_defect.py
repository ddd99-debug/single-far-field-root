"""One bounded full-tail scan of the *two-radius* defect, not an asymptotic theorem.

The finite polynomial engine is the SHA-bound author probe up to its output
section, with only its input path and dense solver replaced. The replacement
is a pivot-certified Thomas solve of precisely the same tridiagonal system.
No author output path is executed. Infinite-load errors use the all-index
estimates of CORE_PROOF Sections 6.1-6.3, re-evaluated at the larger N.
"""
from pathlib import Path
from hashlib import sha256
from math import prod
import json, sys, time
from flint import arb, acb, fmpq, ctx

sys.stdout.reconfigure(encoding="utf-8")
root = Path(__file__).resolve().parent
target = root / "RESCALED_DEFECT_SCAN.json"
if target.exists():
    raise FileExistsError("The bounded scan already exists; retain its actual result.")
N = 1024
bits = 12288
last = 700
started = time.time()
source = (root / "snapshot/probe_second_order.py").read_text(encoding="utf-8")
engine = source.split("def brief(v):", 1)[0]
engine = engine.replace("base=Path('data/relay001/continuation_013_second_order.refs/c006')", "base=Path(" + repr(str(root / "snapshot/c006")) + ")")
lo = engine.index("for start in (2,3):")
hi = engine.index("Y=[acb(0),acb(0)]", lo)
band = '''for start in (2,3):
    inds=list(range(start,N+1,2)); n=len(inds)
    lower=[]; diag=[]; upper=[]; force=[]
    for i,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        assert not e.contains(0)
        lower.append(-arb(d[j-2])*delta[j-2]/e if i else acb(0))
        diag.append(1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e)
        upper.append(-(1+arb(d[j]))*delta[j]/e if i+1<n else acb(0))
        force.append((R[j-2]-R[j])/e)
    dd=diag.copy(); ff=force.copy()
    for i in range(1,n):
        assert not dd[i-1].contains(0)
        multiplier=lower[i]/dd[i-1]
        dd[i]-=multiplier*upper[i-1]
        ff[i]-=multiplier*ff[i-1]
    answer=[acb(0)]*n
    for i in range(n-1,-1,-1):
        assert not dd[i].contains(0)
        answer[i]=(ff[i]-(upper[i]*answer[i+1] if i+1<n else 0))/dd[i]
    for i,j in enumerate(inds):
        residual=diag[i]*answer[i]-force[i]
        if i: residual+=lower[i]*answer[i-1]
        if i+1<n: residual+=upper[i]*answer[i+1]
        assert residual.contains(0)
        S[j]=answer[i]
'''
engine = engine[:lo] + band + engine[hi:]
(root / "DERIVED_FINITE_ENGINE.py").write_text(engine, encoding="utf-8")
sys.argv = [str(root / "DERIVED_FINITE_ENGINE.py"), "--degree", str(N), "--bits", str(bits), "--max-mode", str(last), "--output", str(root / "UNUSED_OUTPUT.json")]
ns = {"__name__": "__main__"}
print(json.dumps({"stage": "start", "N": N, "bits": bits, "last_mode": last}), flush=True)
exec(compile(engine, str(root / "DERIVED_FINITE_ENGINE.py"), "exec"), ns)
print(json.dumps({"stage": "finite_engine_complete", "elapsed_seconds": time.time()-started}), flush=True)
a, b, S, Y, X = (ns[k] for k in ("a", "b", "S", "Y", "X"))
assert all(abs(v) < 10**6 for v in S)
assert a/b > arb(1)/2
def D(l): return prod(range(1, 2*l, 2))
def E(l): return D(l)*(2*l+1)
def A(j): return fmpq(16**j, D(j-1))
def H(l): return fmpq(8**(2*l+1), D(l)*E(l))
def erow(j): return 30*j*H(j-2)
J=N+1
eta=2000*(A(J)+erow(J)*10**6)
assert eta < 1
B=10**6+1
for p in range(6):
    assert fmpq((J+1)**p,J**p)*fmpq(16,2*J-1)<fmpq(1,2)
    assert fmpq((J+1)**(p+1),J**(p+1))*fmpq(64,(2*J-3)*(2*J-1))<fmpq(1,2)
def M(p):
    return 2*eta*sum(j**p for j in range(2,N+1))+4*J**p*(A(J)+erow(J)*B)
eK=arb(M(4)); eL=arb(3*M(5))
incident=fmpq(24*J**2*8**J,D(J))
assert fmpq((J+1)**2,J**2)*fmpq(8,2*J+1)<fmpq(1,2)
eP=arb(20*M(3)+incident)
errors=[]
for rad,jv,hv,hd,jd in [(a,ns['ja'],ns['ha'],ns['hda'],ns['jda']), (b,ns['jb'],ns['hb'],ns['hdb'],ns['jdb'])]:
    KN=sum((l**4*abs(Y[l]) for l in range(2,N+1)),arb(0))
    LN=sum((3*l**5*abs(Y[l]) for l in range(2,N+1)),arb(0))
    PN=sum((abs((2*l+1)*acb(0,1)**l*jd[l]+X[l]*hd[l]/ns['ha'][l]) for l in range(N+1)),arb(0))
    errors.append(2/abs(jd[1])*(eK*(PN+LN)+KN*(eP+eL)+eK*(eP+eL)))

def brief(v): return v.str(24)
def log10abs(v):
    return brief(abs(v).log()/arb(10).log()) if not v.contains(0) else None
ja,jb,ya,yb,ha=(ns[k] for k in ('ja','jb','ya','yb','ha'))
coeff={}
rows=[]
for l in range(2,last+1):
    da=ns['loads'][0][0][l].real+arb(0,(2*l+1)*errors[0]/2)
    db=ns['loads'][1][0][l].real+arb(0,(2*l+1)*errors[1]/2)
    yr=yb[l]/ya[l]
    defect=db-yr*da
    den=jb[l]-yr*ja[l]
    assert not den.contains(0)
    vi=defect/den
    ur=(da-ja[l]*vi)/ya[l]
    z=acb(ur,vi)*ha[l]
    coeff[l]=(defect,vi,z,da,db)
    rows.append({"l":l,"d_a":brief(da),"d_b":brief(db),"defect":brief(defect),
                 "regular_coefficient_v":brief(vi),"inner_z_log10abs":log10abs(z),
                 "defect_log10abs":log10abs(defect),
                 "inner_z_real":brief(z.real),"inner_z_imag":brief(z.imag),
                 "defect_excludes_zero":not defect.contains(0)})

ratios=[]
for l in range(100,last-1):
    dl=coeff[l][0]; dn=coeff[l+2][0]
    if dl.contains(0):
        ratios.append({"l":l,"available":False})
        continue
    q=-(2*l+3)*(2*l+5)*dn/dl
    zr=abs(coeff[l+2][2])/abs(coeff[l][2])
    ratios.append({"l":l,"available":True,"Q_signed_factorial_ratio":brief(q),
                   "Q_gt_1":q>1,"Q_gt_10":q>10,"Q_gt_100":q>100,
                   "z_two_step_growth":brief(zr),"z_two_step_growth_gt_1":zr>1})
output={"scope":"One finite-index window of full infinite-load enclosures and rescaled two-radius residuals; no claim for l>700 and no no-go theorem.",
        "N":N,"precision_bits":bits,"last_mode":last,
        "author_probe_source_sha256":sha256(source.encode('utf-8')).hexdigest(),
        "derived_finite_engine_sha256":sha256(engine.encode('utf-8')).hexdigest(),
        "finite_solver":"Pivot-certified interval Thomas elimination for each original parity tridiagonal block; residual enclosures checked.",
        "tail_error_eta":brief(arb(eta)),"central_sup_errors":[brief(e) for e in errors],
        "defect_definition":"Delta_l=d_b,l-[y_l(b)/y_l(a)]d_a,l",
        "Q_definition":"Q_l=-(2l+3)(2l+5) Delta_(l+2)/Delta_l",
        "rows":rows,"ratios":ratios,"elapsed_seconds":time.time()-started,
        "assertions_passed":True,"all_degree_asymptotic_proved":False}
target.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
chosen=[r for r in rows if r['l'] in (100,101,200,201,300,301,400,401,500,501,600,601,698,699,700)]
print(json.dumps({"stage":"complete","path":str(target),"eta":output['tail_error_eta'],"errors":output['central_sup_errors'],"chosen_rows":chosen,"chosen_ratios":[r for r in ratios if r['l'] in (100,101,200,201,300,301,400,401,500,501,600,601,698)],"elapsed_seconds":output['elapsed_seconds']},indent=2),flush=True)

