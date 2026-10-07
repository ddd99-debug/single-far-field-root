"""Author-only finite hostile test of the eta=0 surviving germ.
Does not alter the submitted ninth-jet certificate or prove an all-order result.
"""
import importlib.util,json
from pathlib import Path
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location('ninth',Path(__file__).with_name('exact_ninth_jet_test.py'))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
P,S,hp,calc,powp=mod.P,mod.S,mod.hp,mod.calc,mod.powp
def run(m):
    n=6*m+2;fields={n:[powp(S,m)*h for h in hp(n)]};fields[n+1],_=calc(n+1,fields,0)
    rows=[]
    for j in range(n+2,n+13,2):
        q,res=calc(j,fields,0)
        assert not res,('previous condition',m,j,res.text())
        fields[j]=q;fields[j+1],_=calc(j+1,fields,0)
        _,res=calc(j+2,fields,0)
        source=res*(-F(j+1,j))*((-1)**((j+2)//2));lam=F(j-2,6)
        obs=P({a:v for a,v in source.d.items() if F(a[0])==lam})
        rows.append({'j':j,'lambda':str(lam),'resonant_forcing':obs.text()})
        if obs:return {'m':m,'n':n,'rows':rows,'stopped_at_nonzero':j}
        amp=P({a:v/(a[0]-lam) for a,v in source.d.items() if F(a[0])!=lam})
        fields[j]=[v+amp*w for v,w in zip(q,hp(j))]
        fields[j+1],_=calc(j+1,fields,0)
    return {'m':m,'n':n,'rows':rows,'stopped_at_nonzero':None}
if __name__=='__main__':
    out={'scope':'m0,1 only; newly free resonant coefficients set0, with parity check needed before any physical interpretation','rows':[run(0),run(1)]}
    t=json.dumps(out,indent=2);Path(__file__).with_name('EXACT_LATER_RESONANCE_OUTPUT.json').write_text(t,encoding='utf-8');print(t)
