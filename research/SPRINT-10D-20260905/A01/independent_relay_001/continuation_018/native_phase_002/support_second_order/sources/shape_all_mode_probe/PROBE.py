"""Non-certifying Decimal finite sections of the full REAL shape equation.

No packages, no model calls. Preserves exact Legendre multiplication coefficients.
The base is rescaled to U=phi_0+i*eps*phi_3*P_3; the new incident derivative
is the coefficient-one plane minus that base incidence. Its base-incidence
part cancels from f_inc exactly. Truncations do NOT establish range membership.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path
import json, time

getcontext().prec=200
PI=D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196')
T=(-15+(160*PI*PI-375).sqrt())/4
A=-PI+(PI*PI+T).sqrt(); B=A+2*PI

def sincos(x):
    s=st=x; c=ct=D(1)
    for m in range(1,700):
        st *= -x*x/D((2*m)*(2*m+1)); ct *= -x*x/D((2*m-1)*(2*m))
        s+=st; c+=ct
        if abs(st)+abs(ct)<D('1e-205'): break
    return s,c

def jy(x, nmax):
    sx,cx=sincos(x)
    ys=[-cx/x, -cx/(x*x)-sx/x]
    for n in range(1,nmax): ys.append(D(2*n+1)*ys[-1]/x-ys[-2])
    js=[]; pref=D(1)
    for n in range(nmax+1):
        if n: pref*=x/D(2*n+1)
        term=total=D(1)
        for m in range(1,700):
            term*= -x*x/D(2*m*(2*n+2*m+1)); total+=term
            if abs(term)<D('1e-205'): break
        js.append(pref*total)
    return js,ys

def xmul(p):
    q={}
    for n,v in p.items():
        q[n+1]=q.get(n+1,F(0))+v*F(n+1,2*n+1)
        if n: q[n-1]=q.get(n-1,F(0))+v*F(n,2*n+1)
    return q

def zmul_column(n):
    xp=xmul({n:F(1)}); x3=xmul(xmul(xp)); ans={}
    for r in set(xp)|set(x3):
        v=F(5,2)*x3.get(r,0)-F(3,2)*xp.get(r,0)
        if v: ans[r]=D(v.numerator)/D(v.denominator)
    return ans

def solve(mat,rhs):
    n=len(rhs); aug=[row[:]+[v] for row,v in zip(mat,rhs)]
    minpivot=None
    for col in range(n):
        pivot=max(range(col,n),key=lambda r:abs(aug[r][col]))
        if aug[pivot][col]==0: raise ArithmeticError('exact zero finite-section pivot')
        aug[col],aug[pivot]=aug[pivot],aug[col]
        piv=aug[col][col]
        minpivot=abs(piv) if minpivot is None else min(minpivot,abs(piv))
        for row in range(col+1,n):
            if not aug[row][col]: continue
            ratio=aug[row][col]/piv
            aug[row][col]=D(0)
            for c in range(col+1,n+1): aug[row][c]-=ratio*aug[col][c]
    ans=[D(0)]*n
    for row in range(n-1,-1,-1):
        ans[row]=(aug[row][n]-sum(aug[row][c]*ans[c] for c in range(row+1,n)))/aug[row][row]
    return ans,minpivot

def section(n,eps):
    lim=n+9; ja,ya=jy(A,lim); jb,yb=jy(B,lim)
    re=[]; im=[]
    for l in range(lim+1):
        den=ja[l]**2+ya[l]**2
        re.append((jb[l]*ja[l]+yb[l]*ya[l])/den)
        im.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
    # These two imaginary parts vanish by the separate exact polynomial proof.
    im[0]=im[3]=D(0)
    alpha=-1/(A*B); beta=-1/(B*B*re[3]); gamma=-1/(A*A)
    mc=[zmul_column(l) for l in range(lim+1)]
    def m(r,c): return mc[c].get(r,D(0))
    fr=[]; fi=[]
    for l in range(lim+1):
        u=jb[l]-re[l]*ja[l]; v=-im[l]*ja[l]
        if l in (0,3): u=v=D(0)
        u*=2*l+1; v*=2*l+1
        fr.append((u,-v,-u,v)[l%4]); fi.append((v,u,-v,-u)[l%4])
    def rhs(r):
        return (alpha*fi[r]-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),min(lim,r+3)+1)))/gamma
    def entry(r,c):
        val=alpha*im[r] if r==c else D(0)
        val+=eps*(alpha*re[r]-beta*re[c])*m(r,c)
        val+=eps*eps*beta*sum(m(r,z)*im[z]*m(z,c) for z in mc[c])
        return val
    # Row scaling only; no omitted phase, parity or intermediate angular mode.
    mat=[[entry(r,c)/re[r] for c in range(n+1)] for r in range(n+1)]
    rhsvec=[rhs(r)/re[r] for r in range(n+1)]
    h,pivot=solve(mat,rhsvec)
    l2=(sum(v*v*D(2)/D(2*l+1) for l,v in enumerate(h))).sqrt()
    residual=max(abs(sum(mat[r][c]*h[c] for c in range(n+1))-rhsvec[r]) for r in range(n+1))
    # First excluded row defects in the same rescaled all-mode equation.
    excluded=[]
    for r in range(n+1,n+7):
        excluded.append((sum(entry(r,c)*h[c] for c in range(max(0,r-6),n+1))-rhs(r))/re[r])
    fmt=lambda x:format(x,'.12E')
    return {'N':n,'epsilon':str(eps),'h_l2':fmt(l2),'h_abs_sum':fmt(sum(map(abs,h))),
            'low_8_coefficients':[fmt(x) for x in h[:8]],
            'tail_6_coefficients':[fmt(x) for x in h[-6:]],
            'scaled_projected_residual':fmt(residual),'smallest_pivot':fmt(pivot),
            'scaled_first_6_excluded_row_defects':[fmt(x) for x in excluded]}

if __name__=='__main__':
    start=time.time(); results=[]
    for eps in (D('0.01'),D('0.1'),D(1)):
        for n in (12,19,20,27,28,35,36,43,44,59,60):
            item=section(n,eps); results.append(item)
            print(json.dumps(item),flush=True)
    output={'scope':'HEURISTIC FINITE SECTIONS; NOT A CERTIFICATE OR EXISTENCE RESULT',
            'decimal_precision':getcontext().prec,'a':str(A),'b':str(B),
            'all_intermediate_P3_modes_kept':True,'plane_incoming_coefficient':1,
            'original_gap_closed':False,'elapsed_seconds':time.time()-start,'sections':results}
    Path(__file__).with_name('OUTPUT.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
