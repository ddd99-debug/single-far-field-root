from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={};exec(compile((p/'rad.py').read_bytes(),'radial_matrix_foundation','exec'),ns)
I=ns['I'];D=ns['D'];F=ns['F'];A=ns['A'];rhs=ns['rhs'];row=ns['row'];mm=ns['mm'];M=ns['M'];er=ns['er'];ei=ns['ei'];N=ns['N'];L=ns['L'];UP=ns['UP'];gamma=ns['gamma'];alpha=ns['alpha'];beta=ns['beta'];v=ns['v'];df=ns['df']
src=(p/'odd.py').read_bytes().decode()
exec(compile('def appsolve'+src.split('def appsolve',1)[1].split('um=I',1)[0],'polynomial_helpers','exec'))
um=I('.085');delta=I('.005');ui=I('.08','.09');degree=12
rows=[row(n,um)[0] for n in range(N+1)]
rrange=[1]+list(range(3,N+7))
cache={r:{c:(A(r,c,um),a1(r,c,um),a2(r,c)) for c in range(max(0,r-6),min(N,r+6)+1)} for r in rrange}
den0=[ns['D0'][n] if n<L else A(n+3,n,um) for n in range(N+1)]
hs=[appsolve(rows,[rhs(n+3,um,0)/den0[n] for n in range(N+1)])]
for m in range(1,degree+1):
    force=[]
    for n in range(N+1):
        r=n+3
        val=r1(r) if m==1 else I(0)
        val=val-sum((co[1]*I(hs[m-1][c]) for c,co in cache[r].items()),I(0))
        if m>=2:val=val-sum((co[2]*I(hs[m-2][c]) for c,co in cache[r].items()),I(0))
        force.append(val/den0[n])
    hs.append(appsolve(rows,force))
def polyfull(r):
    out=[]
    for m in range(degree+3):
        val=I(0)
        for c,co in cache[r].items():
            for j in range(3):
                if 0<=m-j<=degree:val=val+co[j]*I(hs[m-j][c])
        if m==0:val=val-rhs(r,um,0)
        if m==1:val=val-r1(r)
        out.append(val)
    return out
res=I(F(20000*70**(N+4),df(2*(N+4)-1))).hi;where=-1
for n in range(N+4):
    co=polyfull(n+3)
    den=ns['D0'][n] if n<L else A(n+3,n,ui)
    assert not den.lo<=0<=den.hi
    val=sum((I(x.mag())*delta**j for j,x in enumerate(co)),I(0))/I(min(abs(den.lo),abs(den.hi)))
    if val.hi>res:res=val.hi;where=n
cp=polyfull(1)
err=(I(8)*I(res)).hi
rowsum=sum((I(A(1,c,ui).mag()) for c in range(8)),I(0))
variation=sum((I(cp[j].mag())*delta**j for j in range(1,degree+3)),I(0))
extra=variation+rowsum*I(err)
bound=cp[0]+I(-extra.hi,extra.hi)
out={'scope':'Actual C00 for every u in [.08,.09], fixed angular N200, parameter-polynomial approximate solutions with FULL residual and infinite-tail error','degree_in_u':degree,'N':N,'parameter':['.08','.09'],'uniform_inverse_upper':'8','normalized_residual_upper':str(res),'max_row_n':where,'solution_error_upper':str(err),'center_C00':cp[0].out(),'C00_polynomial_variation_upper':str(variation.hi),'low_row_sum_upper':str(rowsum.hi),'C00_enclosure':bound.out(),'positive':bound.lo>0,'radial_matrix_source_sha256':hashlib.sha256((p/'rad.py').read_bytes()).hexdigest(),'prior_linear_enclosure':'ODD.json (inconclusive, preserved)'}
(p/'ODD2.json').write_bytes(json.dumps(out,indent=2).encode())
(p/'h2.json').write_bytes(json.dumps({'u':'.085','h':[[str(x) for x in h] for h in hs]}).encode())
print(json.dumps(out),flush=True)
