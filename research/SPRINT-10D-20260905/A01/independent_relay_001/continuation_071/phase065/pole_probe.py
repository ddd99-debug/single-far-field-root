from pathlib import Path
import json,mpmath as m
P=Path(__file__).resolve().parent
m.mp.dps=90
k=m.findroot(lambda x:(1+2*x*x)*m.sin(x)-x*m.cos(x),(m.mpf('3.28'),m.mpf('3.29')))
def j(l,x):return m.sqrt(m.pi/(2*x))*m.besselj(l+m.mpf('.5'),x)
def y(l,x):return m.sqrt(m.pi/(2*x))*m.bessely(l+m.mpf('.5'),x)
def h(l,x):return j(l,x)+1j*y(l,x)
def jd(l,x):return l*j(l,x)/x-j(l+1,x)
def hd(l,x):return l*h(l,x)/x-h(l+1,x)
rows=[]
for N in (20,40,60):
    row={'N':N}
    for mu in (1,-1):
        T=m.mpc(0);D=m.mpc(0)
        for l in range(N+1):
            a=(2*l+1)*(1j**l)*(mu**l)
            T+=a*(j(l,2*k)-j(l,k)*h(l,2*k)/h(l,k))
            D+=a*k*(jd(l,2*k)-j(l,k)*hd(l,2*k)/h(l,k))
        q=m.re(m.conj(T)*(D+T/2))
        row[str(mu)]={'T_re':str(m.re(T)),'T_im':str(m.im(T)),'D_re':str(m.re(D)),'D_im':str(m.im(D)),'q':str(q)}
    row['q_difference']=str(m.mpf(row['1']['q'])-m.mpf(row['-1']['q']))
    rows.append(row)
out={'status':'AUTHOR_DIAGNOSTIC finite modal sums, not tail/interval proof','kappa':str(k),'equation_residual':str((1+2*k*k)*m.sin(k)-k*m.cos(k)),'fixed_geometry':'inner radius1, target radius2, coefficient-one exp(i kappa z), outgoing exact sphere modes before truncation','rows':rows}
(P/'pole_probe.json').write_bytes(json.dumps(out,indent=2).encode('utf8'))
print(json.dumps(out))
