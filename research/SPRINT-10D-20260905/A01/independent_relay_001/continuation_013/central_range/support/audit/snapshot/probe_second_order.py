"""Full polynomial quadratic loads for truncation diagnostics, NOT an infinite proof.
Arb/Acb interval arithmetic protects finite calculations. Missing infinite
tails are not certified by this exploratory script. Writes only this namespace.
"""
from pathlib import Path
import argparse, json, math, time
from flint import arb, acb, acb_mat, acb_poly, fmpq, ctx

parser=argparse.ArgumentParser()
parser.add_argument('--degree',type=int,default=64)
parser.add_argument('--bits',type=int,default=1536)
parser.add_argument('--max-mode',type=int,default=80)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
ctx.prec=args.bits
N=args.degree
base=Path('data/relay001/continuation_013_second_order.refs/c006')
cert=json.loads((base/'complex_dipole_certificate.json').read_text())

def interval(l,r):
    return arb(arb((l+r)/2),arb((r-l)/2))
def root(key):
    l=fmpq(cert[key]['left']); r=fmpq(cert[key]['right'])
    gl=arb(l).sin()-arb(l)*arb(l).cos()
    sl=1 if gl>0 else -1
    for _ in range(args.bits//2):
        m=(l+r)/2; x=arb(m); g=x.sin()-x*x.cos()
        sm=1 if g>0 else -1 if g<0 else 0
        if not sm: break
        if sl==sm: l=m
        else: r=m
    return interval(l,r)
a,b=root('root_a'),root('root_b')

def radial(z):
    # Stable Bessel J; Y upward recurrence remains stable at positive fixed z.
    jy=[(arb.pi()/(2*z)).sqrt()*acb(z).bessel_j(arb(2*l+1)/2).real for l in range(N+2)]
    yy=[-z.cos()/z,-z.cos()/z**2-z.sin()/z]
    for l in range(1,N+1): yy.append((2*l+1)*yy[-1]/z-yy[-2])
    hh=[acb(jy[l],yy[l]) for l in range(N+2)]
    hd=[-hh[1]]+[hh[l-1]-(l+1)*hh[l]/z for l in range(1,N+2)]
    jd=[-jy[1]]+[jy[l-1]-(l+1)*jy[l]/z for l in range(1,N+2)]
    return jy,yy,hh,hd,jd
ja,ya,ha,hda,jda=radial(a)
jb,yb,hb,hdb,jdb=radial(b)
tau=[hb[l]/ha[l] for l in range(N+2)]
delta=[z-z.conjugate() for z in tau]
d=[fmpq(l*(l-1),2*(2*l+1)) for l in range(N+2)]
ii=acb(0,1)
R=[(-ii)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(N+2)]
S=[acb(0) for _ in range(N+4)]
for start in (2,3):
    inds=list(range(start,N+1,2)); n=len(inds)
    H=acb_mat(n,n); force=acb_mat(n,1)
    for i,j in enumerate(inds):
        e=tau[j]-tau[j-2].conjugate()
        H[i,i]=1+(arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/e
        if i: H[i,i-1]=-arb(d[j-2])*delta[j-2]/e
        if i+1<n: H[i,i+1]=-(1+arb(d[j]))*delta[j]/e
        force[i,0]=(R[j-2]-R[j])/e
    sol=H.solve(force)
    for i,j in enumerate(inds): S[j]=sol[i,0]
Y=[acb(0),acb(0)]+[S[j]-S[j+2] for j in range(2,N+1)]
BY=[-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2:N+1:2],acb(0)) for j in range(N+1)]
X=[BY[l].conjugate()-(2*l+1)*ii**l*ja[l] for l in range(N+1)]

x=acb_poly([0,1]); ss=acb_poly([1,0,-1]); zero=acb_poly([])
P=[acb_poly([1]),x]
for l in range(1,2*N+3): P.append(((2*l+1)*x*P[l]-l*P[l-1])*(acb(1)/(l+1)))
def conj(poly): return acb_poly([z.conjugate() for z in poly.coeffs()])
def imag(poly): return acb_poly([acb(z.imag) for z in poly.coeffs()])
def sum_poly(terms):
    z=acb_poly([])
    for t in terms: z+=t
    return z
def to_derivative_legendre(poly):
    rem=acb_poly(poly); deg=rem.degree(); cs=[acb(0)]*(deg+2)
    for l in range(deg+1,0,-1):
        basis=P[l].derivative(); c=rem[l-1]/basis[l-1]
        cs[l]=c
        rem-=c*basis
        # remove mathematically canceled leading coefficient exactly
        rem=acb_poly(rem.coeffs()[:l-1])
    return cs

loads=[]
for z,jv,hv,hd,jd in [(a,ja,ha,hda,jda),(b,jb,hb,hdb,jdb)]:
    T=[hv[l]/ha[l] for l in range(N+1)]
    K=sum_poly(T[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    L=sum_poly(hd[l]/ha[l]*Y[l]*P[l].derivative().derivative() for l in range(2,N+1))
    PR=sum_poly(((2*l+1)*ii**l*jd[l]+X[l]*hd[l]/ha[l])*P[l] for l in range(N+1))
    term1=K*PR; term2=ss*conj(K)*L
    central=imag((term1+term2)*(2/acb(jd[1])))
    cs=to_derivative_legendre(central)
    loads.append((cs,to_derivative_legendre(imag(term1*(2/acb(jd[1])))),to_derivative_legendre(imag(term2*(2/acb(jd[1]))))))

def brief(v):
    return str(v)
def logabs(v):
    try:
        return float(abs(v).log()/arb(10).log())
    except (ValueError,OverflowError): return None
rows=[]
for l in range(1,min(N,args.max_mode+1)):
    da,db=loads[0][0][l].real,loads[1][0][l].real
    if l==1:
        rows.append({'l':l,'resonant_defect':str(db- yb[l]/ya[l]*da),'d_a':str(da),'d_b':str(db)})
        continue
    # Im(c*h_l(R)) = d_R. c=u+i*v, so y_R*u+j_R*v=d_R.
    determinant=ya[l]*jb[l]-yb[l]*ja[l]
    ur=(da*jb[l]-db*ja[l])/determinant
    vi=(ya[l]*db-yb[l]*da)/determinant
    c=acb(ur,vi)
    rows.append({'l':l,'d_a':brief(da),'d_b':brief(db),
                 'full_defect_d_b_minus_y_ratio_d_a':brief(db-yb[l]/ya[l]*da),
                 'forced_inner_trace_abs_log10':logabs(c*ha[l]),
                 'forced_far_coefficient_abs_log10':logabs(c),
                 'term1_a':brief(loads[0][1][l]),'term2_a':brief(loads[0][2][l]),
                 'term1_b':brief(loads[1][1][l]),'term2_b':brief(loads[1][2][l])})
result={'scope':'Finite truncated first-order solution and complete polynomial quadratic loads, no infinite-tail certification',
        'N':N,'bits':ctx.prec,'a':str(a),'b':str(b),'rows':rows}
args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'N':N,'bits':ctx.prec,'rows':[{k:v for k,v in row.items() if k in ('l','resonant_defect','forced_inner_trace_abs_log10','forced_far_coefficient_abs_log10')} for row in rows if row['l'] in [1,2,3,4,5,10,15,20,30,40,50,60,70,79,80,100,120,140,160,180,200]]},indent=2))
