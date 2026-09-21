"""Bounded exact sanity check of actual wall-induced resonant forcing.
Uses only installed Python standard library. This finite check is not the all-m proof.
"""
from fractions import Fraction as F
import importlib.util, math, json
from pathlib import Path
spec=importlib.util.spec_from_file_location('localpoly',Path(__file__).with_name('exact_helical_resonance.py'))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
P=mod.P; lift=mod.lift; J=mod.J
S=P({(1,0,0,0):1}); K=P({(0,1,0,0):1})
def ds(p):
    return P({(a[0]-1,)+a[1:]:v*a[0] for a,v in p.d.items() if a[0]})
def D(c): return [ds(v)-S*w for v,w in zip(c,J(c))]
def force(c):return [-v-K*w for v,w in zip(D(D(c)),c)]
def hp(j):
    return [lift(math.comb(j,l)*(-1)**((l-1)//2)) if l%2 else P() for l in range(j+1)]
def powp(p,n):
    out=lift(1)
    for _ in range(n):out=out*p
    return out
def calc(j,fields,eta):
    f=force(fields[j-2]) if j-2 in fields else [P() for _ in range(j-1)]
    c=[P() for _ in range(j+1)]
    for l in range(j-1):c[l+2]=(f[l]-(j-l)*(j-l-1)*c[l])/((l+2)*(l+1))
    by=P()
    for degree,row in fields.items():
        if degree>=j:continue
        for l,v in enumerate(row):
            a=degree-l; rem=j-3*a-l
            if rem>=0 and rem%6==0 and rem//6<=a:
                b=rem//6
                by-=v*math.comb(a,b)*F(1,6)**(a-b)*powp(eta*S,b)
    residual=by-c[j]
    if j%2:
        h=hp(j);factor=residual*((-1)**((j-1)//2))
        return [v+factor*w for v,w in zip(c,h)],P()
    return c,residual
def run(m,eta):
    n=6*m+2; fields={n:[powp(S,m)*h for h in hp(n)]}
    fields[n+1],_=calc(n+1,fields,eta)
    for j in [n+2,n+4,n+6]:
        q,res=calc(j,fields,eta)
        assert not res, ('previous resonance not solved',m,j,res.text())
        fields[j]=q;fields[j+1],_=calc(j+1,fields,eta)
        _,res=calc(j+2,fields,eta)
        source=res*(-F(j+1,j))*((-1)**((j+2)//2))
        lam=F(j-2,6)
        if j==n+6:
            obstruction=P({a:v for a,v in source.d.items() if a[0]==m+1})
            return obstruction
        assert lam.denominator!=1
        amp=P({a:v/(a[0]-lam) for a,v in source.d.items()})
        fields[j]=[v+amp*w for v,w in zip(q,hp(j))]
        fields[j+1],_=calc(j+1,fields,eta)
if __name__=='__main__':
    rows=[]
    for m in range(3):
        n=6*m+2;b=run(m,0);v=run(m,1);delta=v-b
        expected=P({(m+1,0,0,0):-F(n*(n+7),n+6)})
        assert delta.d==expected.d
        rows.append({'m':m,'n':n,'base_forcing':b.text(),'eta_unit_change':delta.text(),'expected':expected.text(),'exact_match':True})
    out={'variables':'printed L=s,T=k^2; other symbolic variables absent','scope':'finite m=0,1,2 arithmetic only; proof covers all m independently','rows':rows}
    text=json.dumps(out,indent=2);Path(__file__).with_name('EXACT_NINTH_JET_OUTPUT.json').write_text(text,encoding='utf-8');print(text)
