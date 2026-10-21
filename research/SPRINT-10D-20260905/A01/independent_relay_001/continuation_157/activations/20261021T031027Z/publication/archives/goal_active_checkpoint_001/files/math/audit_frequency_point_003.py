"""Exact uniform node and DCT error audit for the J5 point rectangle."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
from audit_ieee_002 import B,u,ETA
O=Path(__file__).resolve().parent;N=2564
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hx(x):return [hex(x.numerator),hex(x.denominator)]
d=json.loads((O/'FREQUENCY_FIELD_EXACT_INPUT_005.json').read_text())
rows=[[tuple(F(float.fromhex(t)) for t in a) for a in row] for row in d['coefficient_components_hex']]
Sr=[sum((abs(a) for a,b in row),F(0)) for row in rows]
Si=[sum((abs(b) for a,b in row),F(0)) for row in rows]
rho=B(F(19,25),F(77,100),F(1,2**44))
kap=B(F(304,25),F(1001,80),F(1,2**44))
rs=((B(5).sqrt()-1)/2).sqrt();yy=rs/rho
source=B(-F(67,100),F(67,100))
dx=-source;dy=yy-source;dz=-source
rr2=(dx*dx+dy*dy+dz*dz).clip(F(2,5)**2,F(1704,1000)**2)
rr=rr2.sqrt();trig=B(-1,1,(kap*rr).e+F(1,2**40))
pi=B(F(3141592653589793,10**15),F(3141592653589794,10**15),F(1,2**51))
vr=trig/(4*pi*rr);vi=vr
z=((kap-B(F(19737,1600),e=13*u))/B(F(177,1000),e=u)).clip(-1,1)
def horner(S):
    M=S[5];E=F(0)
    for j in range(4,-1,-1):
        E=E+(M+E)*z.e
        E+=u*(M+E)+N*ETA
        M+=S[j]
        E+=u*(M+E)+N*ETA
    return M,E
Mr,Er=horner(Sr);Mi,Ei=horner(Si)
M=vr.mag()*Mr+vi.mag()*Mi
E=vr.mag()*Er+Mr*vr.e+vr.e*Er+vi.mag()*Ei+Mi*vi.e+vi.e*Ei
gamma=(2*N+3)*u/(1-(2*N+3)*u)
E+=gamma*(M+E)+(4*N+10)*ETA/(1-(2*N+3)*u)
E+=u*(1+M+E)+ETA
assert E<F(1,10**7)
# Exact DCT applied to the computed nodes, whose modulus is checked <=2.
delta=F(1,2**41);gam=32*u/(1-32*u)
e_first=16*2*delta+gam*16*(F(1,8)+delta)*2+32*ETA/(1-32*u)
e_second=16*((F(1,8)+delta)*e_first+4*delta)+gam*16*(F(1,8)+delta)*(4+e_first)+32*ETA/(1-32*u)
gamma256=256*u/(1-256*u)
final=256*e_second+gamma256*(2048+256*e_second)+4*u*(4096+256*e_second)+10000*ETA
assert final<F(1,10**7)
rec=dict(status='EXACT_J5_POINT_IEEE_AUDIT',node_error_hex=hx(E),node_error_diagnostic=float(E),
         adopted_node_error=[1,10**7],dct_total_error_hex=hx(final),dct_error_diagnostic=float(final),
         adopted_dct_error=[1,10**7],node_to_coefficient_l1_factor=961,computed_node_modulus_required=2,
         script_sha256=sha(Path(__file__)),evaluator_sha256=sha(O/'frequency_point_evaluator_001.py'),
         input_sha256=sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json'),
         arithmetic='IEEE basic binary64/sqrt; Horner2N absolute operations/stage; weighted sum4N+10 absolute operations; relative path gamma_(2N+3)' ,
         physical_claim='NONE')
(O/'FREQUENCY_POINT_AUDIT_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(node_error=float(E),dct_error=float(final))))
