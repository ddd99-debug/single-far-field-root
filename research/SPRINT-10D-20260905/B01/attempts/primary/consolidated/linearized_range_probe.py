"""Exploratory finite sections only; no infinite-dimensional range certificate."""
import math, cmath, json
from pathlib import Path

def sph_j(l,x):
    term=x**l
    for i in range(l+1): term/=2*i+1
    ans=term
    for m in range(1,160):
        term*= -x*x/(2*m*(2*l+2*m+1))
        ans+=term
        if abs(term)<1e-18*max(abs(ans),1e-290): break
    return ans

def sph_ys(n,x):
    out=[-math.cos(x)/x]
    if n>1: out.append(-math.cos(x)/x**2-math.sin(x)/x)
    for l in range(1,n-1): out.append((2*l+1)*out[-1]/x-out[-2])
    return out

def matmul(a,b):
    bt=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]

def jacobi(a):
    n=len(a);a=[r[:] for r in a];v=[[float(i==j) for j in range(n)] for i in range(n)]
    for step in range(100*n*n):
        value,p,q=max((abs(a[i][j]),i,j) for i in range(n) for j in range(i+1,n))
        if value<1e-12:break
        tau=(a[q][q]-a[p][p])/(2*a[p][q])
        t=math.copysign(1.0,tau)/(abs(tau)+math.sqrt(1+tau*tau)) if tau else 1.0
        c=1/math.sqrt(1+t*t);s=t*c;apq=a[p][q]
        a[p][p]-=t*apq;a[q][q]+=t*apq;a[p][q]=a[q][p]=0.
        for i in range(n):
            if i!=p and i!=q:
                ip,iq=a[i][p],a[i][q]
                a[i][p]=a[p][i]=c*ip-s*iq
                a[i][q]=a[q][i]=s*ip+c*iq
            ip,iq=v[i][p],v[i][q]
            v[i][p]=c*ip-s*iq;v[i][q]=s*ip+c*iq
    order=sorted(range(n),key=lambda i:a[i][i])
    return [a[i][i] for i in order],[[v[j][i] for j in range(n)] for i in order],step

pi=math.pi
P=(-15+math.sqrt(160*pi*pi-375))/4
a=-pi+math.sqrt(pi*pi+P);b=a+2*pi;rho=a/b
R3=(complex(sph_j(3,b),sph_ys(4,b)[3])/complex(sph_j(3,a),sph_ys(4,a)[3])).real
kap=-rho/R3
results=[]
for M in (18,30,42):
    n=M+8;ja=[sph_j(l,a) for l in range(n)];jb=[sph_j(l,b) for l in range(n)]
    ya=sph_ys(n,a);yb=sph_ys(n,b)
    dr=[(jb[l]*ja[l]+yb[l]*ya[l])/(ja[l]**2+ya[l]**2) for l in range(n)]
    di=[(yb[l]*ja[l]-jb[l]*ya[l])/(ja[l]**2+ya[l]**2) for l in range(n)]
    di[0]=di[3]=0.;dr[0]=rho;dr[3]=R3
    X=[[0.]*n for _ in range(n)]
    for l in range(n-1):X[l][l+1]=X[l+1][l]=(l+1)/math.sqrt((2*l+1)*(2*l+3))
    X3=matmul(matmul(X,X),X)
    Y=[[(5*X3[i][j]-3*X[i][j])/2 for j in range(n)] for i in range(n)]
    YIY=matmul([[Y[i][j]*di[j] for j in range(n)] for i in range(n)],Y)
    L=[[(di[i] if i==j else 0.)-kap*YIY[i][j]+(dr[i]+kap*dr[j])*Y[i][j] for j in range(n)] for i in range(n)]
    tq=[math.sqrt(4*pi*(2*l+1))*(1j**l)*(-di[l]*ya[l]-1j*di[l]*ja[l]) for l in range(n)]
    rhs=[-a*a*(tq[i].imag+kap*sum(Y[i][j]*tq[j].real for j in range(n))) for i in range(n)]
    scale=[rho**(-l/2) for l in range(M+1)]
    A=[[L[i][j]*scale[i]*scale[j] for j in range(M+1)] for i in range(M+1)]
    rr=[rhs[i]*scale[i] for i in range(M+1)]
    eigen,vec,steps=jacobi(matmul(A,list(map(list,zip(*A)))))
    results.append({"degree_cutoff":M,"small_eigenvalues_of_AAt":eigen[:6],"forcing_projections":[sum(x*y for x,y in zip(z,rr)) for z in vec[:6]],"left_vectors_first_rows":[z[:8] for z in vec[:3]],"forcing_norm":math.sqrt(sum(t*t for t in rr)),"jacobi_steps":steps})
record={"status":"NUMERICAL_OBSERVATION_ONLY","a":a,"b":b,"rho":rho,"kappa":kap,"normalization":"L0=DI-kappa*Y*DI*Y+DR*Y+kappa*Y*DR; scale rho^(-ell/2) on both sides; Y=P3 aligned with incident direction.","results":results,"limits":"Finite sections and double arithmetic, not an interval certificate, not a range proof, and not an obstacle counterexample."}
out=Path(__file__).with_name("linearized_range_probe.json")
out.write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps(record,indent=2))

