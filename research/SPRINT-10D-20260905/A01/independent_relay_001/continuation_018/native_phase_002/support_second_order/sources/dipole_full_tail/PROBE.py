"""Non-certifying high-precision finite sections of the exact tail recurrence.

Only Python standard library. No numerical result is promoted to a range proof.
"""
from decimal import Decimal as D, getcontext
from pathlib import Path
import json, importlib.util, time

spec=importlib.util.spec_from_file_location('base_probe',Path(__file__).resolve().parents[1]/'shape_all_mode_probe'/'PROBE.py')
base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)
getcontext().prec=180

class C:
    def __init__(self,re=0,im=0): self.re=D(re); self.im=D(im)
    def __add__(self,o):
        if not isinstance(o,C): o=C(o)
        return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self): return C(-self.re,-self.im)
    def __sub__(self,o): return self+-o if isinstance(o,C) else self+C(-o)
    def __rsub__(self,o): return -self+o
    def __mul__(self,o):
        if not isinstance(o,C): o=C(o)
        return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def __truediv__(self,o):
        if not isinstance(o,C): o=C(o)
        den=o.re*o.re+o.im*o.im
        return self*o.conj()*C(1/den)
    def conj(self): return C(self.re,-self.im)
    def abs(self): return (self.re*self.re+self.im*self.im).sqrt()
    def serial(self): return [format(self.re,'.14E'),format(self.im,'.14E')]

I=C(0,1)
def root(seed):
    x=D(seed)
    for _ in range(20):
        s,c=base.sincos(x); x-=(s-x*c)/(x*s)
    return x
A=root('4.49'); B=root('7.725')

def compute(n):
    ja,ya=base.jy(A,n+4); jb,yb=base.jy(B,n+4)
    t=[C(jb[l],yb[l])/C(ja[l],ya[l]) for l in range(n+5)]
    t[1]=C(yb[1]/ya[1]) # exact common j1 zero spheres
    cj=lambda j:D(j*(j-1))/D(2*j+1)
    fj=[(I/2)*[C(1),-I,C(-1),I][j%4]*t[j].im*C(ja[j],ya[j]) for j in range(n+5)]
    tails={j:C() for j in range(n+6)}; pivots=[]; high_ratio=[]
    for parity in (0,1):
        rows=list(range(parity,n,2)); cp=[]; yp=[]
        for ii,j in enumerate(rows):
            lo=-I*cj(j)*t[j].im
            diag=t[j+2]-t[j].conj()+I*cj(j)*t[j].im+I*cj(j+2)*t[j+2].im
            up=-I*(2+cj(j+2))*t[j+2].im
            rhs=fj[j]-fj[j+2]
            piv=diag if ii==0 else diag-lo*cp[-1]
            val=rhs if ii==0 else rhs-lo*yp[-1]
            cp.append(up/piv); yp.append(val/piv); pivots.append(piv.abs())
            if j>=12: high_ratio.append((lo.abs()+up.abs())/diag.abs())
        xx=C()
        for ii in range(len(rows)-1,-1,-1):
            xx=yp[ii]-cp[ii]*xx; tails[rows[ii]+2]=xx
    g={j:tails[j]-tails[j+2] for j in range(2,n+2)}
    f=[]
    for j in range(n+2):
        f.append((-j*(j-1)*g.get(j,C())+2*(2*j+1)*tails[j+2]).conj())
    residual=[]
    for j in range(n):
        val=sum(((t[l]-t[j].conj())*g[l] for l in range(j+2,n+2,2)),C())-I*cj(j)*t[j].im*g.get(j,C())-fj[j]
        residual.append(val.abs())
    g_bound=sum((v.abs()*D((l-1)*l*(l+1)*(l+2))/8 for l,v in g.items()),D(0))
    serial=lambda x:format(x,'.14E')
    return {'N':n,'a':serial(A),'b':serial(B),'H2_H3_H4_H5':[tails[j].serial() for j in (2,3,4,5)],
            'f_first_8':[z.serial() for z in f[:8]],'smallest_unscaled_pivot':serial(min(pivots)),
            'max_offdiag_to_diag_for_j_ge_12':serial(max(high_ratio)) if high_ratio else None,
            'max_original_row_residual':serial(max(residual)),
            'finite_g_sup_bound':serial(g_bound),
            'last_6_G_coefficients':[{str(j):g[j].serial()} for j in range(n-4,n+2)],
            'tail_is_artificially_zero':True,'original_gap_closed':False}

if __name__=='__main__':
    start=time.time(); results=[]
    for n in (12,20,32,48,64):
        item=compute(n); results.append(item); print(json.dumps(item),flush=True)
    out={'status':'HEURISTIC ONLY. A stable finite tail is not an infinite certificate.',
         'precision':getcontext().prec,'elapsed_seconds':time.time()-start,'sections':results}
    Path(__file__).with_name('OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
