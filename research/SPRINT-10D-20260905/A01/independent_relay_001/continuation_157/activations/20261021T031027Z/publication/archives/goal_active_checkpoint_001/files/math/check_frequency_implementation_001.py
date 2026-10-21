"""Independent floating graph sanity check, explicitly NOT a certificate."""
from pathlib import Path
import numpy as np,json,hashlib
import frequency_surface_evaluator_001 as ev
import explore_mfs as geom
O=Path(__file__).resolve().parent
src,weights=ev.load_input()
d=json.loads((O/'FREQUENCY_FIELD_EXACT_INPUT_005.json').read_text())
coef=np.array([[complex(*(float.fromhex(t) for t in a)) for a in row] for row in d['coefficient_components_hex']])
u=np.array([-.9,-.6,-.2,0.,.2,.6,.9]);v=np.array([.1,-.8,.6,0.,-.3,.7,-.1])
records=[]
for axis,sign in [(0,-1),(1,1),(2,-1)]:
    x,xu,xv=ev.face_chart(u,v,axis,sign)
    H=ev.field_coefficients(x,xu,xv,src,weights)
    for kap in [304/25,19737/1600,1001/80]:
        z=(kap-ev.KAP)/ev.HH
        cc=sum(coef[j]*z**j for j in range(6))
        g,grad=geom.evaluate(x,src,cc,kap)
        direct=[g,np.sum(grad*xu,axis=1),np.sum(grad*xv,axis=1)]
        calc=[np.polynomial.chebyshev.chebval(z,(H[2*j]+1j*H[2*j+1]).T) for j in range(3)]
        diff=[float(np.max(abs(a-b))) for a,b in zip(calc,direct)]
        assert diff[0]<1e-6 and max(diff[1:])<1e-4
        records.append(dict(axis=axis,sign=sign,kappa=kap,value_derivative_differences=diff))
rec=dict(status='FLOATING_IMPLEMENTATION_CROSSCHECK_ONLY',records=records,
         conclusion='Polynomial/direct finite-family evaluations agree within paid-tail scale; NOT a rigorous error bound',
         evaluator_sha256=hashlib.sha256((O/'frequency_surface_evaluator_001.py').read_bytes()).hexdigest(),
         script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(O/'FREQUENCY_IMPLEMENTATION_CHECK_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(rec))
