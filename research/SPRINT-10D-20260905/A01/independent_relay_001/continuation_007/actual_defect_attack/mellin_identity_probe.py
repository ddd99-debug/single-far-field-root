"""Direct interval transcription check for the exact integer Mellin identity.

The complete all-order proof is in the accompanying manuscript.
"""
from pathlib import Path
from math import factorial, comb
import json,hashlib,datetime
from flint import arb,acb,ctx
ctx.prec=256
out=Path(__file__).resolve().parent
rows=[]
for rval in ('2','4.5','7.75'):
    R=arb(rval)
    for l in (0,1,2,8,32):
        D=1
        for k in range(2*l-1,0,-2): D*=k
        u=-(R**(l+1)/D)*(arb.pi()/(2*R)).sqrt()*R.bessel_y(arb(l)+arb(1)/2)
        pos=sum((arb(comb(l,k)*factorial(2*l-2*k))*R**(2*k)/factorial(2*l) for k in range(l+1)),arb(0))
        seg=acb.integral(lambda v,_:(R*v).sin()*(1-v*v)**l,0,1)
        rhs=acb(pos)-R**(2*l+1)*seg/factorial(2*l)
        err=acb(u)-rhs
        assert err.contains(0)
        rows.append({'R':rval,'l':l,'u_direct':str(u),'integral_identity_rhs':str(rhs),'difference_contains_zero':True})
result={'status':'FINITE_TRANSCRIPTION_CHECK_ONLY','rows':rows,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'precision_bits':ctx.prec,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'All-order identity and Mellin nonrepresentation are proved analytically; these finite checks do not substitute for that proof.'}
(out/'mellin_identity_probe.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':result['status'],'checks':len(rows)}))
