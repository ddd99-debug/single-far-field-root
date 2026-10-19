"""Exact follow-up at the SAME certified geometric calibration, no parameter search."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
P=Path(__file__).parent; source=P/'SYMMETRIC_ENDPOINT_CERTIFICATE_001.json'; j=json.loads(source.read_bytes())
z=lambda x=0,y=0:(F(x),F(y))
add=lambda a,b:(a[0]+b[0],a[1]+b[1])
sub=lambda a,b:(a[0]-b[0],a[1]-b[1])
mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
sc=lambda a,t:(a[0]*t,a[1]*t)
n1=lambda a:abs(a[0])+abs(a[1])
low=lambda a:max(abs(a[0]),abs(a[1]))
def div(a,b):return sc(mul(a,(b[0],-b[1])),1/(b[0]**2+b[1]**2))
v=tuple(map(F,j['v_center']));x=tuple(map(F,j['x_center']));rv=F(j['v_radius']);rx=F(j['x_radius'])
L=F(141421356237,10**11);H=F(141421356238,10**11);assert L*L<2<H*H
y=sc(mul(z(0,-1),mul(v,x)),1/L)
ey=(n1(v)*rx+(n1(x)+rx)*rv)/L+n1(v)*n1(x)*(H-L)/(L*L)
pb=add(sc(mul(mul(x,x),x),4),sc(x,2))
epb=(12*(n1(x)+rx)**2+2)*rx;lpb=low(pb)-epb;assert lpb>0
pss=add(sc(mul(y,y),12),z(2));epss=12*(2*n1(y)+ey)*ey
paa=sc(sub(mul(x,x),mul(y,y)),3);epaa=3*((2*n1(x)+rx)*rx+(2*n1(y)+ey)*ey)
assert low(paa)-epaa>0
assert low(pss)-epss>0
alo=2*F(j['Re_h_enclosure'][0]);ahi=2*F(j['Re_h_enclosure'][1]);ac=(alo+ahi)/2;ea=(ahi-alo)/2
gamma=div(sc(pss,ac),pb)
egamma=((abs(ac)+ea)*epss+ea*n1(pss))/lpb+abs(ac)*n1(pss)*epb/(lpb*low(pb))
rho=sub(z(1),gamma);lrho=low(rho)-egamma;urho=n1(rho)+egamma
assert lrho>1
rat=lambda x:str(x.numerator)+'/'+str(x.denominator)
def dec(q,lower=True):
 n=(q.numerator*10**9)//q.denominator
 if not lower and F(n,10**9)<q:n+=1
 return rat(F(n,10**9))
out={'status':'EXACT_RATIONAL_SAME_POINT_CHECK','scope':'Geometry/calibration only; original symmetric C0=0 test, not a same-data field or source-extension theorem','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'P_b_abs_lower':rat(lpb),'P_aa_abs_lower':rat(low(paa)-epaa),'P_ss_abs_lower':rat(low(pss)-epss),'A_Re_a0_interval':[rat(alo),rat(ahi)],'gamma_center':[rat(t)for t in gamma],'gamma_error_upper':rat(egamma),'abs_1_minus_gamma_lower':rat(lrho),'abs_1_minus_gamma_upper':rat(urho),'abs_1_minus_gamma_decimal_enclosure':[dec(lrho),dec(urho,False)],'strict_greater_than_one':True,'fixed_point_no_search':True,'native_acceptance':'NOT_SUBMITTED'}
(P/'ALIGNED_CURVATURE_CERTIFICATE_002.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:out[k]for k in ['status','scope','abs_1_minus_gamma_decimal_enclosure','strict_greater_than_one']}))
