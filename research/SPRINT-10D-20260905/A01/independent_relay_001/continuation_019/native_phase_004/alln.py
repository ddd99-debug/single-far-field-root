"""Signed interval certificate for ALL logarithmic cutoff orders N>=1.
Finite orders 1..2047 are checked; N>=2048 has an analytic geometric bound.
The first-field harmonic tail l>=66 is enclosed analytically in every input.
"""
from pathlib import Path
import json
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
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
disc=bb*bb-4*beta
assert disc.im.lo>0
mag=absR(disc)
root=C(sqrtR((mag+disc.re)/2),sqrtR((mag-disc.re)/2))
u=(bb+root)/2;v=(bb-root)/2
assert absR(aa).lo>150 and absR(u).hi<60 and absR(v).hi<60
ratio=v/u;rho=D('.99')
assert absR(ratio).hi<rho
L=ap/aa;Tlim=bp/(u-v)
K=lambda z:(L*z-1)*(L*z-1)/((L*L-1)*(z*z-1))
Klim=K(Tlim)
assert Klim.im.lo>D('.001') and Klim.im.hi<D('.002')
assert absR(L).hi<13 and absR(L*L-1).lo>150 and absR(Tlim).hi<D('.075')
power=C(1);rows=[];min_gap=D(1);worst=None;positive=negative=0
for n in range(1,2048):
 power=power*ratio
 zn=Tlim*(1-power)/(1+power)
 kn=K(zn)
 if kn.im.lo>0:gap=kn.im.lo;positive+=1
 else:assert kn.im.hi<0;gap=-kn.im.hi;negative+=1
 assert gap>D('.000005')
 if gap<min_gap:min_gap=gap;worst=n
 rows.append({'N':n,'ImK':kn.im.ser()})
# Tail: |T_N-Tlim| <= 2*.075*rho^2048/(1-rho^2048).
rp=R(1)
for n in range(2048):rp=rp*R(rho)
ET=(2*R('.075')*rp/(1-rp)).hi
assert ET<D('1e-8')
# On this disk |K'| <=2*2.04*13.08/(150*(1-.08^2)^2)<1.
derivative_bound=rat(F(2)*F(204,100)*F(1308,100)/(F(150)*(1-F(8,100)**2)**2))
assert derivative_bound.hi<1
assert Klim.im.lo-ET>D('.0009')
out={'scope':'All-order highest-azimuth invariant for the ACTUAL finite-at-each-nonzero-parameter LOG walls with P3 quadratic outer controls; not original uniqueness.','first_field_l_tail_start':66,'tail_X':str(X),'tail_Hb_cap':str(Et),'tail_J_each_cap':str(EJ),'tail_velocity_each_component':str(Ev),'J':[z.ser() for z in J],'beta':beta.ser(),'values':{k:v.ser() for k,v in vals.items()},'u':u.ser(),'v':v.ser(),'root_ratio_modulus':absR(ratio).ser(),'Alog':L.ser(),'Tlimit':Tlim.ser(),'Klimit':Klim.ser(),'finite_orders':[1,2047],'finite_positive_count':positive,'finite_negative_count':negative,'finite_minimum_abs_imag_lower':str(min_gap),'worst_order':worst,'worst_enclosure':rows[worst-1],'tail_orders':'N>=2048','tail_T_error':str(ET),'tail_K_derivative_bound':derivative_bound.ser(),'tail_imag_lower':str(down(lambda:Klim.im.lo-ET)),'all_assertions_passed':True}
(p/'alln_rows.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
(p/'alln.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
