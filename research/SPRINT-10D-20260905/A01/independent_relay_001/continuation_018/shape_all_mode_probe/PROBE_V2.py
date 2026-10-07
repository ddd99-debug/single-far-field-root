"""Repairs V1's exact redundant row; minimizes over its FREE parameter.

V1 used a roundoff-sized pivot at the identically zero l=0 row. Its reported
inverse and any uniqueness/divergence inference are invalid. This file keeps
that row exactly zero, parametrizes the finite affine solution space by h_3,
and selects the minimum Legendre L2 norm. Still diagnostic, never a certificate.
"""
import PROBE as p
from decimal import Decimal as D
from pathlib import Path
import json, time

def section(n,eps):
    a,b=p.A,p.B; lim=n+9
    ja,ya=p.jy(a,lim); jb,yb=p.jy(b,lim)
    re=[]; im=[]
    for l in range(lim+1):
        den=ja[l]**2+ya[l]**2
        re.append((jb[l]*ja[l]+yb[l]*ya[l])/den)
        im.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
    re[0]=a/b; im[0]=im[3]=D(0)
    alpha=-1/(a*b); beta=-1/(b*b*re[3]); gamma=-1/(a*a)
    mc=[p.zmul_column(l) for l in range(lim+1)]
    def m(r,c): return mc[c].get(r,D(0))
    fr=[]; fi=[]
    for l in range(lim+1):
        u=(jb[l]-re[l]*ja[l])*(2*l+1); v=-im[l]*ja[l]*(2*l+1)
        if l in (0,3): u=v=D(0)
        fr.append((u,-v,-u,v)[l%4]); fi.append((v,u,-v,-u)[l%4])
    def rhs(r):
        if r==0: return D(0)
        return (alpha*fi[r]-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),min(lim,r+3)+1)))/gamma
    def entry(r,c):
        # M_0,c vanishes except c=3, and alpha*Re(E_0)=beta*Re(E_3)=-1/b^2.
        # The M Im(E) M term has only intermediate degree 3, whose Im(E_3)=0.
        if r==0: return D(0)
        val=alpha*im[r] if r==c else D(0)
        val+=eps*(alpha*re[r]-beta*re[c])*m(r,c)
        val+=eps*eps*beta*sum(m(r,z)*im[z]*m(z,c) for z in mc[c])
        return val
    # Row 0 below is an explicit coordinate choice, NOT a physical equation.
    mat=[[D(c==3) for c in range(n+1)]]
    mat += [[entry(r,c)/re[r] for c in range(n+1)] for r in range(1,n+1)]
    rhsvec=[D(0)]+[rhs(r)/re[r] for r in range(1,n+1)]
    h0,pivot0=p.solve(mat,rhsvec)
    direction,pivot1=p.solve(mat,[D(1)]+[D(0)]*n)
    inner=lambda u,v:sum(x*y*D(2)/D(2*l+1) for l,(x,y) in enumerate(zip(u,v)))
    opt=-inner(h0,direction)/inner(direction,direction)
    h=[x+opt*y for x,y in zip(h0,direction)]
    norm=inner(h,h).sqrt()
    res=max(abs(sum(mat[r][c]*h[c] for c in range(n+1))-rhsvec[r]) for r in range(1,n+1))
    excluded=[(sum(entry(r,c)*h[c] for c in range(max(0,r-6),n+1))-rhs(r))/re[r] for r in range(n+1,n+7)]
    fmt=lambda x:format(x,'.12E')
    return {'N':n,'epsilon':str(eps),'free_h3_optimum':fmt(opt),'min_h_l2':fmt(norm),
            'gauge_h3_zero_l2':fmt(inner(h0,h0).sqrt()),'smallest_gauge_pivot':fmt(min(pivot0,pivot1)),
            'low_8_coefficients':[fmt(x) for x in h[:8]],'tail_6_coefficients':[fmt(x) for x in h[-6:]],
            'scaled_projected_residual':fmt(res),'scaled_first_6_excluded_row_defects':[fmt(x) for x in excluded]}

if __name__=='__main__':
    start=time.time(); results=[]
    for eps in (D('0.01'),D('0.1'),D(1)):
        for n in (12,19,20,27,28,35,36,43,44,59,60):
            item=section(n,eps); results.append(item); print(json.dumps(item),flush=True)
    output={'scope':'HEURISTIC finite affine solution spaces; NOT a range or non-range certificate',
            'v1_roundoff_inverse_rejected':True,'redundant_l0_row_exactly_removed':True,
            'h3_free_parameter_minimized_not_assumed_zero':True,'decimal_precision':p.getcontext().prec,
            'original_gap_closed':False,'elapsed_seconds':time.time()-start,'sections':results}
    Path(__file__).with_name('OUTPUT_V2.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
