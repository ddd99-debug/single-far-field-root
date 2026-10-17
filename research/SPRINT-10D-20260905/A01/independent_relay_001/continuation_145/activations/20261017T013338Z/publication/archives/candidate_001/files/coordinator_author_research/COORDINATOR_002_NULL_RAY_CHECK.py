from pathlib import Path
import json, hashlib
import sympy as s
z,b,X,S,h=s.symbols('z b X S h')
x=z+h*X; y=b+h*(S-b); T=b*(1-h)
P=x**4+x**2+y**2-T**2+(y**4-6*y**2*T**2+T**4)/2-1
P0=z**4+z**2-2*b**4-1
d=(2*z+4*z**3)*X+(2*b-4*b**3)*S+8*b**4
A2=6*z**2*X**2+12*b**3*S-12*b**4
A3=4*z*X**3+2*b*S**3-12*b**3*S+8*b**4
A4=X**4+S**4/2-2*b*S**3+4*b**3*S-2*b**4
res=s.expand(P-P0-h*d-h**2*A2-h**3*A3-h**4*A4-h**2*(X**2+S**2-2*b*S))
out={'identity_residual':str(res),'zero':bool(res==0),'scope':'exact polynomial identity only, no continuation or uniqueness claim','new_model_request':False,'floating_scattering':False}
print(json.dumps(out))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')

