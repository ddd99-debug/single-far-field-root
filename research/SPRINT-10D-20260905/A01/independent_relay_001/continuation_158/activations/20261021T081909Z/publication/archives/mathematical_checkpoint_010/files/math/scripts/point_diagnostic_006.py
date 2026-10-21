"""Cheap observation diagnostics; not a physical or continuous certificate."""
from pathlib import Path
import json,hashlib,numpy as np
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_006'
raw=(O/'INPUT.json').read_bytes();d=json.loads(raw)
src=np.array([[float.fromhex(t) for t in row] for row in d['sources_hex']])
coef=np.array([[complex(*(float.fromhex(t) for t in a)) for a in row] for row in d['coefficient_components_hex']])
rs=np.sqrt((np.sqrt(5)-1)/2);out=[]
for kap in np.linspace(16.25,16.75,17):
    rho=np.linspace(.75,5/6,41);x=np.zeros((len(rho),3));x[:,1]=rs/rho
    r=np.linalg.norm(x[:,None,:]-src[None,:,:],axis=-1)
    c=np.polynomial.polynomial.polyval((kap-16.5)*4,coef)
    val=1+np.sum(np.exp(1j*kap*r)/(4*np.pi*r)*c,axis=1)
    out.append(dict(kappa=float(kap),real_min=float(val.real.min()),modulus_min=float(abs(val).min()),modulus_max=float(abs(val).max())))
rec=dict(status='FLOATING_DIAGNOSTIC_ONLY',input_sha256=hashlib.sha256(raw).hexdigest(),rows=out)
p=O/'POINT_DIAGNOSTIC.json';assert not p.exists();p.write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(dict(real_min=min(a['real_min'] for a in out),modulus_min=min(a['modulus_min'] for a in out),modulus_max=max(a['modulus_max'] for a in out))))
