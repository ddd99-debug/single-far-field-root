"""Test the explicit y-radial comparison and sharp radiation remainder.
Rounded arithmetic, no nonlinear infinite-tail certificate.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json
import hashlib
import quadratic_base as q
D,C=q.D,q.C
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
q.getcontext().prec=600
a,b=q.root('4.5'),q.root('7.7')
ja,ya,ha,_,_=q.bessel(a,N+3)
jb,yb,hb,_,_=q.bessel(b,N+3)
Q=[yb[l]/ya[l] for l in range(N+4)]
G=[q.phase(l).conj()*(jb[l]-Q[l]*ja[l])/2 for l in range(N+4)]
f=[(G[l]-G[l+2])/(Q[l+2]-Q[l]) for l in range(N+2)]
x0=[C(),C()]+[f[l-2]-f[l] for l in range(2,N+1)]
e,c,x=q.first(N,a,b)
alpha=a/b; beta=b*b/a
constant=(b/a)/(2*(1-alpha*alpha))
def df(n):
    ans=D(1)
    for j in range(n,0,-2): ans*=j
    return ans
data=[]
for l in range(10,N+1):
    j=l-2
    kap=D(j*(j-1))/(2*(2*j+1))
    theta=ja[j]/ya[j]-jb[j]/yb[j]
    # First-order actual asymptotic; local asymptotic retaining radial factors.
    lead=-C(0,2)*kap*theta*x0[j]/(1-alpha*alpha)
    rem=x[l]-x0[l]
    ratio=rem/lead
    expanded_amp=2*kap*constant/(1-alpha*alpha)*beta**(l-4)*b**(2*l-3)/(df(2*l-7)*df(2*l-5)*df(2*l-3))
    # Imaginary part after removal of (-i)^l is stable even when real-part
    # cancellation falls below the configured finite arithmetic precision.
    normalized=x[l]*q.phase(l)
    data.append({'l':l,'remainder_over_local_lead':ratio.out(),
        'imaginary_over_expanded_lead':str(normalized.i/expanded_amp),
        'local_lead':lead.out(),'radiation_remainder':rem.out()})
result={'status':'ROUNDED_DIAGNOSTIC_ONLY','N':N,'decimal_precision':600,
    'elementary_series_relative_stopping':'1e-225 (in inherited base); root tolerance 1e-210',
    'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'predicted_angular_remainder_order':'1/3',
    'predicted_type_inner':str(3*(b**4/(4*a))**(D(1)/3)),
    'predicted_type_outer':str(3*(b**3/4)**(D(1)/3)),
    'data':data,'scope':'Actual M02 radiative remainder approximation; not quadratic QTAIL.'}
dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_tail_attack/radiation_split_N{N}.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
for z in data:
    if z['l'] in (20,40,60,80,100,120,160,200,240):
        print(z['l'],z['remainder_over_local_lead'],format(D(z['imaginary_over_expanded_lead']),'.12E'))
print(dest)
