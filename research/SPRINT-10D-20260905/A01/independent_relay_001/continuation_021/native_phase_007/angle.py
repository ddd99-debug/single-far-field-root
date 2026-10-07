"""Signed interval certificate for ALL logarithmic cutoff orders N>=1.
Finite orders 1..2047 are checked; N>=2048 has an analytic geometric bound.
The first-field harmonic tail l>=66 is enclosed analytically in every input.
"""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_alln'}
exec(compile((p/'core.py').read_text(),str(p/'core.py'),'exec'),ns)
R,C,F,rat,D=map(ns.get,['R','C','F','rat','D'])
fact=ns['factorial'];a,b=ns['a'],ns['b'];X=ns['xtail'];T=ns['t'];up=ns['up'];down=ns['down']
def sqrtR(x):
 x=R(x);assert x.lo>=0
 lo=x.lo.sqrt().next_minus();hi=x.hi.sqrt().next_plus()
 if x.lo==0:lo=D(0)
 assert lo>=0 and R(lo).sq().hi<=x.lo and R(hi).sq().lo>=x.hi
 return R(lo,hi)
def absR(z):return sqrtR(z.re.sq()+z.im.sq())
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(X)*rat(F(16**l,fact(l)))).hi;H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
w66=rat(F(16**66,fact(66)))
# The tail of sum_(j>=66) t_j G_j in either parity has L1 bound 9 X w66.
Et=(9*R(X)*w66).hi
gr={l:T[l]*G[l] for l in G}
Hb={}
for l in range(2,68):
 z=sum((gr[j] for j in range(l,66,2)),C())
 Hb[l]=C(z.re+R(-Et,Et),z.im+R(-Et,Et))
fa=[(-l*(l-1)*G.get(l,C())+2*(2*l+1)*H[l+2]).conj() for l in range(66)]
fb=[(-l*(l-1)*gr.get(l,C())+2*(2*l+1)*Hb[l+2]).conj() for l in range(66)]
ha=[C(ns['ja'][l],ns['ya'][l]) for l in range(70)]
hb=[C(ns['jb'][l],ns['yb'][l]) for l in range(70)]
J=[]
# For l>=66, |f_R,l|_1<=12 X(l+1)^2 w_l and |A'_R,l|_1<=100 X(l+1)^3 w_l.
# Each J_R tail is bounded by 110000 X^2*67^5*w66^2.
assert F(16,67)**2*F(68,67)**5<F(1,4)
assert F(133,4**66)<F(1,10**30)
assert D('1e-12')<X<D('2e-12')
EJ=(110000*R(X)*R(X)*67**5*w66*w66).hi
for r,hs,ff in [(a,ha,fa),(b,hb,fb)]:
 hp=[-hs[1]]+[hs[l-1]-C((l+1)/r)*hs[l] for l in range(1,66)]
 ap=[(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(hp[l].re)+(fa[l]-(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(ha[l].re))*hp[l]/ha[l] for l in range(66)]
 jj=sum((C(rat(F(2,2*l+1)))*(C(r*r)*ff[l]*ap[l]+C(r)*ff[l]*ff[l]) for l in range(66)),C())
 J.append(C(jj.re+R(-EJ,EJ),jj.im+R(-EJ,EJ)))
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
beta=(C(15/(16*b*b*b*cb*cb))*(J[1]-J[0])).conj()
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
assert F(16,67)*F(70,69)**6<F(1,3)
Ev=(20*R(X)*rat(F(16**66*69**6,fact(66)))).hi
vals={}
for label,den,tt in [('a',a*ca,[C(1)]*70),('b',b*cb,T)]:
 assert den.sq().lo>D('.81')
 for m in [2,3]:
  z=-sum((tt[l]*G[l]*C(rat(deriv(l,m))) for l in G),C())/C(den)
  vals[label+str(m)]=C(z.re+R(-Ev,Ev),z.im+R(-Ev,Ev))
aa,ap,bb,bp=[vals[k] for k in ['a2','a3','b2','b3']]


Aa=C(a)*aa;Ab=C(b)*bb;Aap=C(a)*ap;Abp=C(b)*bp
d=C(b-a);gap=Ab-Aa;D2=C(b)*beta
disc=gap*gap-4*d*D2
assert disc.im.lo>0
mag=absR(disc)
root=C(sqrtR((mag+disc.re)/2),sqrtR((mag-disc.re)/2))
rows=[]
for sign in [1,-1]:
 w=(-gap+sign*root)/(2*D2);r=C(a)+Aa*w
 assert absR(w).lo>0 and absR(r).lo>0
 ax=Aap*w;ay=Aa*w;bx=Abp*w;by=Ab*w+2*D2*w*w
 A=1+(ax*ax-ay*ay)/(r*r)
 B=1+(ax*bx-ay*by)/(r*r)
 Cn=1+(bx*bx-by*by)/(r*r)
 det=A*Cn-B*B;K=B*B/(A*Cn)
 assert absR(det).lo>0
 assert K.im.lo>0 or K.im.hi<0
 rows.append({'sign':sign,'w':w.ser(),'r':r.ser(),'A':A.ser(),'B':B.ser(),'C':Cn.ser(),'det':det.ser(),'K':K.ser()})
out={'scope':'Actual affine six-control complex latitude crossing limits, including complete signed second-control moment and infinite harmonic tails. These points are not proved to lie in the physical outgoing continuation domain.', 'D2':D2.ser(),'gap':gap.ser(),'disc':disc.ser(),'rows':rows,'all_assertions_passed':True}
(p/'angle.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))
