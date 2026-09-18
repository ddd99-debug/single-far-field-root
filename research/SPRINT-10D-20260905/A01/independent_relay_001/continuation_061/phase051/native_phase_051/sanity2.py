"""Binary64 checks of NEW stress and remote-phase signs; NOT a proof or tail certificate."""
import cmath,json,math,pathlib
p=pathlib.Path(__file__).resolve().parent
a=.7;c=.5
def hs(r,N):
    z=cmath.exp(1j*r);h=[-1j*z/r,-z*(1+1j/r)/r]
    for l in range(1,N):h.append((2*l+1)*h[-1]/r-h[-2])
    return h[:N+1]
def js_small(x,N):
    out=[];df=1
    for l in range(N+1):
        if l:df*=2*l+1
        term=x**l/df;s=term
        for m in range(1,100):
            term*=-x*x/(2*m*(2*l+2*m+1));s+=term
        out.append(s)
    return out
def leg(mu,N):
    v=[1,mu]
    for l in range(1,N):v.append(((2*l+1)*mu*v[-1]-l*v[-2])/(l+1))
    return v[:N+1]
def run(N):
    ha=hs(a,N+2);ja=js_small(a,N+2)
    f=[1j*(2*l+1)*ja[l]/ha[l] for l in range(N+2)]
    normal=[(2*l+1)*1j**(l-1)/(a*a*ha[l]) for l in range(N+2)]
    total=4*math.pi*sum(abs(f[l])**2/(2*l+1) for l in range(N+1))
    moment=8*math.pi*sum(((l+1)*f[l]*f[l+1].conjugate()/((2*l+1)*(2*l+3))).real for l in range(N))
    T=total-moment
    pressure=-4*math.pi*a*a*sum(((l+1)*normal[l]*normal[l+1].conjugate()/((2*l+1)*(2*l+3))).real for l in range(N))
    gamma=[]
    for l in range(N+1):
        x=f[l].conjugate()-(l+1)/(2*l+3)*f[l+1].conjugate()
        if l:x-=l/(2*l-1)*f[l-1].conjugate()
        gamma.append(x)
    pc=leg(c,N);pm=leg(-c,N)
    gp=sum(gamma[l]*pc[l] for l in range(N+1));gm=sum(gamma[l]*pm[l] for l in range(N+1))
    Fg=4*math.pi*1j*sum(gamma[l]*(-1)**l*ja[l]/ha[l]*pc[l] for l in range(N+1))
    A=2*math.pi*1j*gp;B=-2*math.pi*1j*gm+Fg
    records=[]
    for R in [40,41,42,43,80,81,82,83,160,161,162,163]:
        hr=hs(R,N);jr=[x.real for x in hr]
        U=cmath.exp(1j*R*c)-sum((2*l+1)*1j**l*ja[l]/ha[l]*hr[l]*pc[l] for l in range(N+1))
        V=4*math.pi*sum(gamma[l]*(-1j)**l*(jr[l]-ja[l]/ha[l]*hr[l])*pc[l] for l in range(N+1))
        K=(U*V).real
        h=(A*cmath.exp(1j*R*(c-1))+B*cmath.exp(1j*R*(c+1))).real
        records.append({'R':R,'R_K':R*K,'leading_h':h,'R_times_asymptotic_difference':R*(R*K-h)})
    return {'cutoff':N,'transport':T,'normal_pressure':pressure,'difference':T-pressure,'optical_difference':total-4*math.pi*sum(f[:N+1]).imag,'A':[A.real,A.imag],'B':[B.real,B.imag],'ray_checks':records}
out={'scope':'Floating normalization/asymptotic sanity only. No interval/tail/physical finite-radius certificate. Analytic proof carries theorem.','k':1,'radius':a,'theta_dot_d':c,'runs':[run(N) for N in [12,18,24]]}
(p/'sanity2.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out))
