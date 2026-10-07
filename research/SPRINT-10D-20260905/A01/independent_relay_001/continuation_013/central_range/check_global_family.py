"""Auxiliary nonlinear family: certified phase roots, not plane-wave data."""
from pathlib import Path
from flint import arb, acb, fmpq, ctx
import argparse, json
ctx.prec=384
out=Path(__file__).resolve().parent
p=argparse.ArgumentParser(); p.add_argument('--output',default='GLOBAL_FAMILY.json'); args=p.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Simple fresh filename required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
records=[]
for eta_int in [-3,-1,0,1,3]:
    eta=arb(eta_int); radii=[]; root_records=[]
    for n in [1,2]:
        def phase(r): return r-r.atan()-n*arb.pi()+eta.atan()
        lo,hi=fmpq(1),fmpq(12)
        assert phase(arb(lo))<0 and phase(arb(hi))>0
        for _ in range(240):
            mid=(lo+hi)/2; value=phase(arb(mid))
            if value<0: lo=mid
            elif value>0: hi=mid
            else: raise ArithmeticError('Insufficient precision for strict bracket')
        flo,fhi=phase(arb(lo)),phase(arb(hi))
        assert flo<0 and fhi>0
        R=arb(arb((lo+hi)/2),arb((hi-lo)/2))
        assert R>0 and R*R/(1+R*R)>0
        j=R.sin()/R**2-R.cos()/R
        y=-R.cos()/R**2-R.sin()/R
        assert (j-eta*y).contains(0)
        c=-acb(eta)/(acb(eta)+acb(0,1))
        assert (acb(j)+c*acb(j,y)).contains(0)
        radii.append(R)
        root_records.append({'n':n,'left':str(lo),'right':str(hi),
            'left_phase':flo.str(35),'right_phase':fhi.str(35),
            'radius':R.str(65),'boundary_load':(j-eta*y).str(35)})
    assert radii[1]-radii[0]>arb.pi()
    records.append({'eta':eta_int,'roots':root_records,'gap':(radii[1]-radii[0]).str(55)})
report={'arithmetic':'384-bit Arb/Acb, 240 exact-rational bisections per root',
    'root_count':10,'records':records,'passed':True,
    'scope':'Ten rigorous auxiliary root brackets. The all-real-eta proof is the exact monotone phase identity in CORE_PROOF Section 5. The incident is fixed U0, not a plane wave.',
    'native_verifier_invoked':False}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
