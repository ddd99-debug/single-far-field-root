"""Exact rational algebra checks, not a numerical PDE or original counterpair."""
from fractions import Fraction as Q
from dataclasses import dataclass
from pathlib import Path
import json

@dataclass(frozen=True)
class G:
    r: Q = Q(0)
    i: Q = Q(0)
    def __add__(self, b):
        b=as_g(b); return G(self.r+b.r,self.i+b.i)
    __radd__=__add__
    def __neg__(self): return G(-self.r,-self.i)
    def __sub__(self,b): return self+-as_g(b)
    def __mul__(self,b):
        b=as_g(b); return G(self.r*b.r-self.i*b.i,self.r*b.i+self.i*b.r)
    __rmul__=__mul__
    def conj(self): return G(self.r,-self.i)
    def out(self): return {'real':str(self.r),'imag':str(self.i)}
def as_g(x): return x if isinstance(x,G) else G(Q(x))
I=G(Q(0),Q(1)); Z=G(); O=G(Q(1))
def dot(v,w): return sum((a*b.conj() for a,b in zip(v,w)),Z)
def mv(m,v): return [sum((a*b for a,b in zip(row,v)),Z) for row in m]
def adj(m): return [[m[j][i].conj() for j in range(len(m))] for i in range(len(m))]
def vsub(v,w): return [a-b for a,b in zip(v,w)]
def addpoly(a,b):
    o=dict(a)
    for p,z in b.items(): o[p]=o.get(p,Z)+z
    return {p:z for p,z in o.items() if z!=Z}
def mulpoly(a,b):
    o={}
    for p,z in a.items():
        for q,w in b.items(): o[p+q]=o.get(p+q,Z)+z*w
    return {p:z for p,z in o.items() if z!=Z}
def conjpoly(a): return {-p:z.conj() for p,z in a.items()}
def scale(a,z): return {p:z*w for p,w in a.items() if z*w!=Z}

# g!=h and noncommuting unitaries; c is an arbitrary positive normalization.
c=Q(2,7); k=Q(3)
S1=[[O,Z],[Z,I]]
S2=[[G(Q(3,5)),G(Q(4,5))],[G(Q(-4,5)),G(Q(3,5))]]
g=[G(Q(1),Q(2)),G(Q(3),Q(-1))]
h=[G(Q(-2),Q(1)),G(Q(4),Q(3))]
delta_g=[(-I)*(Q(1)/c)*v for v in vsub(mv(S2,g),mv(S1,g))]
K_g=mv(adj(S1),delta_g)
Kgh=dot(K_g,h)
flux_reduced=I*(Q(1)/c)*(dot(mv(S2,g),mv(S1,h))-dot(g,h))
assert flux_reduced==-Kgh
# Independent exact Laurent check of all outgoing/incoming mixed terms.
A2,A1=mv(S2,g),mv(S1,h)
B2,B1=g,h
flux={}
for a2,a1,b2,b1 in zip(A2,A1,B2,B1):
    u2={1:a2,-1:b2}; u1={1:a1,-1:b1}
    du2={1:I*k*a2,-1:-I*k*b2}
    du1={1:I*k*a1,-1:-I*k*b1}
    term=addpoly(mulpoly(du2,conjpoly(u1)),scale(mulpoly(u2,conjpoly(du1)),-O))
    flux=addpoly(flux,term)
assert set(flux).issubset({0})
assert flux.get(0,Z)==2*I*k*(dot(A2,A1)-dot(B2,B1))

# Real rational polynomials in T=1/pi, for j_l(n*pi), y_l(n*pi).
def pclean(p): return {n:c for n,c in p.items() if c}
def padd(p,q):
    o=dict(p)
    for n,c0 in q.items(): o[n]=o.get(n,Q(0))+c0
    return pclean(o)
def pscale(p,c0,shift=0): return pclean({n+shift:c0*v for n,v in p.items()})
def pmul(p,q):
    o={}
    for n,v in p.items():
        for m,w in q.items(): o[n+m]=o.get(n+m,Q(0))+v*w
    return pclean(o)
def psub(p,q): return padd(p,pscale(q,Q(-1)))
def pdata(p): return {str(n):str(c0) for n,c0 in sorted(p.items())}
def spherical(n,L):
    co=Q((-1)**n); j=[{}, {1:-co/n}]; y=[{1:-co/n},{2:-co/(n*n)}]
    for l in range(1,L):
        j.append(psub(pscale(j[l],Q(2*l+1,n),1),j[l-1]))
        y.append(psub(pscale(y[l],Q(2*l+1,n),1),y[l-1]))
    for l in range(1,L+1):
        dj=psub(j[l-1],pscale(j[l],Q(l+1,n),1))
        dy=psub(y[l-1],pscale(y[l],Q(l+1,n),1))
        assert psub(pmul(j[l],dy),pmul(dj,y[l]))=={2:Q(1,n*n)}
    return j,y
ja,ya=spherical(1,8); jb,yb=spherical(2,8)
# a=pi/k,b=2*pi/k, hence k*t_l=pi^2*(j_l(pi)y_l(2pi)-y_l(pi)j_l(2pi)).
kt=[pscale(psub(pmul(ja[l],yb[l]),pmul(ya[l],jb[l])),Q(1),-2) for l in range(9)]
assert kt[0]=={}
assert kt[1]=={1:Q(1,4)}
out={
 'arithmetic':'fractions.Fraction, exact Gaussian rational and Laurent/polynomial algebra',
 'mixed_input_distinct':g!=h,
 'K_g_h':Kgh.out(),
 'negative_outer_flux_reduced':(-flux_reduced).out(),
 'mixed_outgoing_incoming_coefficients_cancel':True,
 'wall_source_flat_chart':'H(z)*sin(k*z)/k has zero value jump and derivative jump +1; (d_z^2+k^2)W=+delta_0',
 'sphere_radii':'a=pi/k,b=2*pi/k',
 'sphere_transfer':'b_lm=t_l*a_lm; output polynomial is k*t_l in T=1/pi',
 'k_t_l_polynomials':[pdata(p) for p in kt],
 'exact_auxiliary_resonance_l0':True,
 'original_plane_l1_obstruction':'k*t_1=1/(4*pi) is nonzero; a coefficient-one plane has nonzero degree-1 angular projection',
 'scope':'Finite arithmetic checks support separately proved universal identities. No finite-mode equality is promoted to a full physical match.'
}
out_path=Path(__file__).with_name('EXACT_HOSTILE_OUTPUT.json')
out_path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
