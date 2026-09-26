"""Exact interval crossing test at beta2; float bisection only selects a rational box."""
from fractions import Fraction as F
from math import sqrt,isqrt
from pathlib import Path
import json
P=Path(__file__).resolve().parent
row=json.loads((P.parents[2]/'phase_074/UPDATED_FINITE_RESPONSE.json.review_fixture.json').read_text())['rows'][1]
bp=list(map(F,row['plus_control']));bm=list(map(F,row['minus_control']))
class I:
 def __init__(self,a,b=None):self.a=F(a);self.b=F(a if b is None else b)
 def __add__(self,o):o=ii(o);return I(self.a+o.a,self.b+o.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);p=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return I(min(p),max(p))
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o);assert o.a*o.b>0;return self*I(1/o.b,1/o.a)
 def sqrt(self):
  assert self.a>=0;S=2**160
  lo=isqrt((self.a.numerator*S*S)//self.a.denominator)
  hi=isqrt((self.b.numerator*S*S)//self.b.denominator)+1
  return I(F(lo,S),F(hi,S))
 def record(self):return {'lo':str(self.a),'hi':str(self.b),'display':[float(self.a),float(self.b)]}
def ii(o):return o if isinstance(o,I) else I(o)
def bern(b,t):
 a=list(b)
 while len(a)>1:a=[(1-t)*x+t*y for x,y in zip(a,a[1:])]
 return a[0]
def calc(mu):
 t=(mu+1)/2;a=6+bern(bp,t);ap=4*bern([y-x for x,y in zip(bp,bp[1:])],t)
 b=(a*a+16+8*a*mu).sqrt();w=(4+a*mu)/b
 bprime=(a*ap+4*a+4*mu*ap)/b
 wprime=(a+mu*ap)/b-w*bprime/b
 rm=6+bern(bm,(w+1)/2);rp=4*bern([y-x for x,y in zip(bm,bm[1:])],(w+1)/2)
 return b-rm,bprime-rp*wprime,a,w,2+a*mu
lo=F(-1);hi=F(1)
for _ in range(42):
 mid=(lo+hi)/2;z=calc(I(mid))[0]
 if z.b<0:lo=mid
 elif z.a>0:hi=mid
 else:raise RuntimeError('selection precision exhausted')
f,fp,a,w,z=calc(I(lo,hi))
out={'scope':'Exact actual beta2 exposed transverse intersection circle; does not test PDE nodal values or claim far-field equality.', 'mu_plus':I(lo,hi).record(),'F_at_left':calc(I(lo))[0].record(),'F_at_right':calc(I(hi))[0].record(),'Fprime_on_bracket':fp.record(),'plus_radius':a.record(),'mu_minus':w.record(),'z':z.record(),'checks':{'left_negative':calc(I(lo))[0].b<0,'right_positive':calc(I(hi))[0].a>0,'transverse':fp.a>0}}
(P/'CONTACT_TEST.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:(v.get('display',v) if isinstance(v,dict) else v) for k,v in out.items()},indent=2))
