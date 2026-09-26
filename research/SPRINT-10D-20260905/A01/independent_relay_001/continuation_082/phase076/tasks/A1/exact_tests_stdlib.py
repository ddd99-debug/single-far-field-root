"""Exact hostile tests, Python stdlib only; no floating arithmetic.

Ring Q[z,z^-1,sin(z),cos(z),i], reduced by i^2=-1 and cos^2=1-sin^2.
Differentiation uses exact trig rules. Special-angle substitutions use
sin(pi)=0, cos(pi)=-1, sin(pi/2)=1, cos(pi/2)=0,
sin(3pi/2)=-1, cos(3pi/2)=0.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

class Poly:
    # Monomial = (power_z, power_sin, power_cos, power_i).
    def __init__(self, terms=None):
        self.t={}
        for (z,s,c,i),v in (terms or {}).items():
            v=F(v)*((-1)**(i//2)); i=i%2
            n,c0=divmod(c,2)
            for j in range(n+1):
                key=(z,s+2*j,c0,i)
                self.t[key]=self.t.get(key,F(0))+v*comb(n,j)*((-1)**j)
        self.t={m:v for m,v in self.t.items() if v}
    @staticmethod
    def value(v): return v if isinstance(v,Poly) else Poly({(0,0,0,0):F(v)})
    def __add__(self,other):
        other=self.value(other); d=dict(self.t)
        for m,v in other.t.items(): d[m]=d.get(m,F(0))+v
        return Poly(d)
    __radd__=__add__
    def __neg__(self): return Poly({m:-v for m,v in self.t.items()})
    def __sub__(self,other): return self+-self.value(other)
    def __rsub__(self,other): return self.value(other)+-self
    def __mul__(self,other):
        other=self.value(other); d={}
        for m,v in self.t.items():
            for n,w in other.t.items():
                q=tuple(a+b for a,b in zip(m,n))
                d[q]=d.get(q,F(0))+v*w
        return Poly(d)
    __rmul__=__mul__
    def derivative(self):
        d={}
        for (z,s,c,i),v in self.t.items():
            for m,w in [((z-1,s,c,i),v*z),((z,s-1,c+1,i),v*s),((z,s+1,c-1,i),-v*c)]:
                if w: d[m]=d.get(m,F(0))+w
        return Poly(d)
    def angle(self,sine,cosine,scale=1):
        # z=scale*P, with P an exact symbolic base angle.
        d={}
        for (z,s,c,i),v in self.t.items():
            w=v*F(sine)**s*F(cosine)**c*F(scale)**z
            m=(z,0,0,i); d[m]=d.get(m,F(0))+w
        return Poly(d)
    def dump(self):
        return [{'monomial':list(m),'coefficient':str(v)} for m,v in sorted(self.t.items())]

def mono(z=0,s=0,c=0,i=0): return Poly({(z,s,c,i):1})
Z, invZ, invZ2, S, C, I=mono(z=1),mono(z=-1),mono(z=-2),mono(s=1),mono(c=1),mono(i=1)
j0=S*invZ; y0=-C*invZ
j1=S*invZ2-C*invZ; y1=-C*invZ2-S*invZ
h0=j0+I*y0; h1=j1+I*y1
checks={}
def check(name,expression):
    assert not expression.t,(name,expression.dump())
    checks[name]='exact zero polynomial'
for n,j,h in [(0,j0,h0),(1,j1,h1)]:
    check('wronskian_l'+str(n),j*h.derivative()-j.derivative()*h-I*invZ2)
check('j0_radial_PDE',j0.derivative().derivative()+2*invZ*j0.derivative()+j0)
check('j1_radial_PDE',j1.derivative().derivative()+2*invZ*j1.derivative()+(1-2*invZ2)*j1)
check('h0_exact_exponential_form',h0-(-I)*(C+I*S)*invZ)
check('physical_mean_normal_identity_crossmultiplied',Z*Z*h0*((C-I*S)*invZ)+I)
check('mean_normal_phase_modulus_one',(C-I*S)*(C+I*S)-1)
check('resonant_ball_trace',j0.angle(0,-1))
q=j0.derivative().angle(0,-1)
check('resonant_ball_normal',Z*q+1)
check('resonant_ball_layer_inside_factor',(-Z)*q-1)
check('resonant_ball_all_angle_layer_moment',j0.angle(0,-1))
# f(x)=alpha*(-cos(x)/x), alpha=pi/2, x=kr.
g=-C*invZ
check('annulus_PDE',g.derivative().derivative()+2*invZ*g.derivative()+g)
check('annulus_inner_zero',g.angle(1,0))
check('annulus_outer_zero',g.angle(-1,0,3))
q_inner=Z*g.derivative().angle(1,0)
q_outer=Z*g.derivative().angle(-1,0,3)
check('annulus_inner_normal_divided_by_k',q_inner-1)
check('annulus_outer_normal_divided_by_k',q_outer+F(1,3))
# Source moments divided by 4*pi*a: rho*density*sin(rho*alpha).
moment_inner=F(1)*F(1)*F(1)
moment_outer=F(3)*F(1,3)*F(-1)
assert moment_inner==1 and moment_outer==-1 and moment_inner+moment_outer==0
checks['complete_annulus_all_angle_source']='1 + (-1) = 0 exactly; neither term zero'
denominator=(Z*Z*h1).angle(1,0)
check('physical_l1_denominator',denominator-(1-I*Z))
assert denominator.t.get((0,0,0,0))==1
checks['physical_l1_nonzero']='3k/(1-i*pi/2), k>0; denominator real part is 1'
payload={
 'arithmetic':'Python stdlib Fraction polynomial ring; no floating arithmetic',
 'checks':checks,
 'resonant_ball_density':'-k/pi',
 'annulus_inner_source_moment':'4*pi*a',
 'annulus_outer_source_moment':'-4*pi*a',
 'actual_unit_plane_ball_l1_normal_coefficient':'3k/(1-i*pi/2)',
 'terminal_effect':'No original counterpair. Full annular source cancels exactly but cannot match actual unit-plane inner-wall normal data.',
}
out=Path(__file__).resolve().parent
(out/'exact_tests_output.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
print(json.dumps(payload,indent=2))
