from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
old=p.parent/'phase_018'/'P.md'
s=old.read_bytes().decode('utf-8').replace('\r\n','\n')
code=s.split('```python\n',1)[1].split('\n```',1)[0]
prefix=code.split('L=32;N=200;lim=N+18',1)[0]
ns={}
exec(compile(prefix,'carrying_radial_definitions','exec'),ns)
I=ns['I'];a=ns['a'];b=ns['b'];jy=ns['jy'];D=ns['D']
ja,ya=jy(a,6);jb,yb=jy(b,6)
vals={}
for l in [1,2,4,5,6]:
    z=jb[l]*ya[l]-yb[l]*ja[l]
    assert not z.lo<=0<=z.hi
    vals[str(l)]=z.out()
assert b.hi*b.hi<D(56)
out={'scope':'Exact outward interval certificate for all possible extra resonant radial degrees; l>=7 excluded analytically by l(l+1)>b^2. No finite nonlinear residual inference.', 'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'prefix_sha256':hashlib.sha256(prefix.encode()).hexdigest(),'phi_l_b':vals,'b_squared_upper':str(ns['UP'].multiply(b.hi,b.hi))}
(p/'CERT.json').write_bytes((json.dumps(out,indent=2)+'\n').encode())
(p/'rad.py').write_bytes(prefix.encode())
print(json.dumps(out))
