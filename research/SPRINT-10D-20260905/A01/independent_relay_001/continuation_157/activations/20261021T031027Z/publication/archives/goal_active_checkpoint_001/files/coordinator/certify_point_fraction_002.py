"""Exact-rational centre observation check for one frozen outgoing finite field.
All arithmetic bearing on enclosure uses fractions/integers. Floating conversion
only selects a phase-reduction integer; its suitability is checked exactly.
This certifies the finite approximant, not the actual PDE error.
"""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,math,time,os,datetime
ROOT=Path(__file__).resolve().parents[1]
O=ROOT/'native/generation/results/c157'
inp=O/'FINITE_FIELD_EXACT_INPUT_001.json'; data=json.loads(inp.read_text())
start=time.time(); BITS=72; scale=1<<BITS

def down(x): return F((x.numerator*scale)//x.denominator,scale)
def up(x): return -down(-x)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[1],x[1]-y[0])
def mul(x,y):
    z=[a*b for a in x for b in y]; return (min(z),max(z))
def div(x,y):
    assert y[0]>0; return mul(x,(1/y[1],1/y[0]))
def square(x):
    if x[0]<=0<=x[1]: return (F(0),max(x[0]**2,x[1]**2))
    return (min(x[0]**2,x[1]**2),max(x[0]**2,x[1]**2))
def sqrt_i(x):
    assert x[0]>=0
    m=math.isqrt((x[0].numerator*scale*scale)//x[0].denominator)
    n=math.isqrt((x[1].numerator*scale*scale)//x[1].denominator)
    return F(m,scale),F(n+1,scale)
def atan_i(q,n):
    s=sum(((-1)**j)*q**(2*j+1)/F(2*j+1) for j in range(n))
    term=((-1)**n)*q**(2*n+1)/F(2*n+1)
    return min(s,s+term),max(s,s+term)
# Machin: pi/4=4 atan(1/5)-atan(1/239). The correct quadrant follows
# 0<4atan(1/5)-atan(1/239)<pi/2 and tan of that angle equals 1.
pi=mul((F(4),F(4)),sub(mul((F(4),F(4)),atan_i(F(1,5),100)),atan_i(F(1,239),40)))
pi=(down(pi[0]),up(pi[1])); assert F(314159,100000)<pi[0]<pi[1]<F(314160,100000)
root5=sqrt_i((F(5),F(5))); ast=sqrt_i(mul((F(1,2),F(1,2)),sub(root5,(F(1),F(1)))))
rho=F(153,200); kap=F(98685,8000)
x=(F(0),ast[0]/rho,F(0)),(F(0),ast[1]/rho,F(0))
lo=scale; hi=scale; worst_phase=F(0)
for index,(zz,cc) in enumerate(zip(data['sources_hex'],data['coefficients_hex'])):
    z=[F.from_float(float.fromhex(v)) for v in zz]
    c=[F.from_float(float.fromhex(v)) for v in cc]
    dif=[(x[0][j]-z[j],x[1][j]-z[j]) for j in range(3)]
    squares=[square(v) for v in dif]
    r=sqrt_i((sum(v[0] for v in squares),sum(v[1] for v in squares)))
    assert r[0]>F(1,5)
    phase=mul((kap,kap),r)
    n=round(float((phase[0]+phase[1])/(2*(pi[0]+pi[1]))))
    red=sub(phase,mul((F(2*n),F(2*n)),pi))
    t=(red[0]+red[1])/2; err=(red[1]-red[0])/2
    assert abs(t)+err<F(16,5)
    worst_phase=max(worst_phase,abs(t)+err)
    co=sum((-1)**j*t**(2*j)/math.factorial(2*j) for j in range(17))
    si=sum((-1)**j*t**(2*j+1)/math.factorial(2*j+1) for j in range(17))
    ce=err+abs(t)**34/math.factorial(34); se=err+abs(t)**35/math.factorial(35)
    num=sub(mul((c[0],c[0]),(co-ce,co+ce)),mul((c[1],c[1]),(si-se,si+se)))
    den=mul((F(4),F(4)),mul(pi,r)); term=div(num,den)
    lo+=(term[0].numerator*scale)//term[0].denominator
    hi+=-((-term[1].numerator*scale)//term[1].denominator)
    if (index+1)%500==0: print('terms',index+1,'elapsed',round(time.time()-start,2),flush=True)
result={'status':'EXACT_RATIONAL_FINITE_APPROXIMANT_POINT_ENCLOSURE_ONLY','input_sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),
        'observation':'Re u_h((r_*/rho)e2; kappa), r_*^2=(sqrt(5)-1)/2',
        'rho':[153,200],'k':[129,8],'kappa':[98685,8000],'terms':data['count'],'bits':BITS,
        'real_lower':[lo,scale],'real_upper':[hi,scale],'real_lower_decimal_diagnostic':float(F(lo,scale)),
        'real_upper_decimal_diagnostic':float(F(hi,scale)),
        'real_greater_than_9_over_10':F(lo,scale)>F(9,10),
        'max_reduced_phase_less_than_16_over_5':worst_phase<F(16,5),
        'pi_interval':[[v.numerator,v.denominator] for v in pi],
        'r_star_interval':[[v.numerator,v.denominator] for v in ast],
        'source_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'elapsed_seconds':time.time()-start,'pid':os.getpid(),'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'not_proved':['continuous whole-boundary error','actual physical response lower bound','parameter box']}
out=O/'FINITE_POINT_CERTIFICATE_002.json'; out.write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result),flush=True)
