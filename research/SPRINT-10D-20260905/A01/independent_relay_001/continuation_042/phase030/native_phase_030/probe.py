from pathlib import Path
import cmath,json,math
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def phases(x,n):
 h0=-1j*cmath.exp(1j*x)/x
 h1=-cmath.exp(1j*x)*(x+1j)/x**2
 a=[-h0.conjugate()/h0,-h1.conjugate()/h1]
 for l in range(1,n):
  h2=(2*l+1)*h1/x-h0;h0,h1=h1,h2
  a.append(-h2.conjugate()/h2)
 return a
out=[]
for a,b in [(1,2),(2,3),(5,6),(10,11)]:
 for k in [0.5,1,1.5,2,2.5,3,4,5]:
  s,t=phases(k*a,140),phases(k*b,140)
  z=sum((2*l+1)*(s[l]*t[l].conjugate()).imag for l in range(141))
  out.append({'a':a,'b':b,'k':k,'scaled_scalar_sum':z})
(p/'probe.json').write_bytes(json.dumps({'scope':'Floating exploratory actual ball formula, not a certificate','rows':out},indent=2).encode())
print(json.dumps(out))
