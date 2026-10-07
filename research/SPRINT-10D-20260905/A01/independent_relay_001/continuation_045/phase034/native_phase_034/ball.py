import cmath,math,json
from pathlib import Path
p=Path(__file__).resolve().parent
def coeff(a,N=None):
    N=N or int(a+12*math.sqrt(a)+45)
    e=cmath.exp(1j*a)
    hs=[-1j*e/a,-e*(1+1j/a)/a]
    for l in range(1,N):hs.append((2*l+1)/a*hs[-1]-hs[-2])
    cs=[]; ds=[]
    for l,h in enumerate(hs):
        hp=(1j-1/a)*h if l==0 else hs[l-1]-(l+1)/a*h
        c=-1j*(1j**l)*(2*l+1)/(a*a*h)
        cs.append(c);ds.append(c*(-2/a-hp/h))
    return cs,ds
def ev(a,x):
    cs,ds=coeff(a)
    P=1.;D=0.;P0=0.;D0=0.
    v=0j;va=0j;vx=0j
    for l,(c,b) in enumerate(zip(cs,ds)):
        v+=c*P;va+=b*P;vx+=c*D
        P1=((2*l+1)*x*P-l*P0)/(l+1)
        D1=((2*l+1)*(P+x*D)-l*D0)/(l+1)
        P0,P=P,P1;D0,D=D,D1
    return v,va,vx
def root(a,x):
    for it in range(35):
        v,va,vx=ev(a,x)
        det=va.real*vx.imag-va.imag*vx.real
        if abs(det)<1e-15:return None
        da=(-v.real*vx.imag+v.imag*vx.real)/det
        dx=(-va.real*v.imag+va.imag*v.real)/det
        fac=1.
        while fac>1e-5:
            aa,xx=a+fac*da,x+fac*dx
            if .1<aa<80 and -.9999<xx<.9999 and abs(ev(aa,xx)[0])<abs(v):break
            fac*=.5
        else:return None
        a,x=aa,xx
        if abs(v)<1e-10 and abs(da)+abs(dx)<1e-6:
            return [a,x,abs(ev(a,x)[0]),det,it]
    return None
mins=[];roots=[];starts=0
for a in [i*.5 for i in range(1,121)]:
    cs,ds=coeff(a)
    row=[]
    for j in range(81):
        x=-1+2*j/80
        row.append((abs(ev(a,x)[0]),a,x))
    mins.append(min(row))
for a in range(1,61,2):
    for j in range(19):
        starts+=1
        r=root(a,-.9+j*.1)
        if r and all(abs(r[0]-s[0])+abs(r[1]-s[1])>1e-4 for s in roots):roots.append(r)
out={'status':'FLOAT_DIAGNOSTIC_NOT_CERTIFICATE','formula':'-i/a^2 sum i^l(2l+1)P_l(mu)/h_l(a)','radius_grid':[.5,60,.5],'mu_grid':[-1,1,81],'newton_starts':starts,'roots':roots,'smallest_grid':sorted(mins)[:15],'selected_values':{str(a):[[x,*[str(v) for v in ev(a,x)]]] for a,x in [(1,0),(4,0),(10,.5),(20,.5)]}}
(p/'ball.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))

