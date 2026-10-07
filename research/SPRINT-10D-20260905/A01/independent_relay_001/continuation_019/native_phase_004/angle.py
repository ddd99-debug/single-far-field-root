"""New directed interval invariant, with a COMPLETE analytic infinite-tail cap."""
from pathlib import Path
import json
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_angle'}
exec(compile((p/'core.py').read_text(encoding='utf-8'),str(p/'core.py'),'exec'),ns)
R,C,F,rat=ns['R'],ns['C'],ns['F'],ns['rat']
fact=ns['factorial'];a,b=ns['a'],ns['b'];xtail=ns['xtail']
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(xtail)*rat(F(16**l,fact(l)))).hi
 H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
assert (a*ca).norm()>0 and (b*cb).norm()>0
assert (a*ca).sq().lo>ns['D']('.81') and (b*cb).sq().lo>ns['D']('.81')
# For l>=66: |G_l|_1 <= xtail (w_l+w_(l+2)) <= 2 xtail w_l.
# |t_l|_1<3, |P_l^(m)(0)|<=(l+3)^6 (m=2,3), |R kappa_R|>.9.
# Consecutive w_l(l+3)^6 ratio <=16/67*(70/69)^6<1/3.
assert F(16,67)*F(70,69)**6<F(1,3)
E=(20*R(xtail)*rat(F(16**66*69**6,fact(66)))).hi
vals={}
for label,den,T in [('a',a*ca,[C(1)]*70),('b',b*cb,ns['t'])]:
 for m in [2,3]:
  z=-sum((T[l]*G[l]*C(rat(deriv(l,m))) for l in range(2,66)),C())/C(den)
  z=C(z.re+R(-E,E),z.im+R(-E,E))
  vals[label+str(m)]=z
aa,ap,bb,bp=[vals[k] for k in ['a2','a3','b2','b3']]
A=ap*ap-aa*aa;B=ap*bp-aa*bb;C0=bp*bp-bb*bb
K=B*B/(A*C0)
assert K.im.hi<ns['D']('-.0006')
assert K.im.lo>ns['D']('-.0007')
diff=bb-aa;diff.inv()
out={'scope':'New all-tail directed interval certificate for the actual canonical first-velocity logarithmic walls at mu=0. Not a full original counterpair.','precision':ns['getcontext']().prec,'tail_start':66,'tail_absolute_error_each_component':str(E),'values':{k:v.ser() for k,v in vals.items()},'leading_A':A.ser(),'leading_B':B.ser(),'leading_C':C0.ser(),'angle_ratio_limit':K.ser(),'relative_velocity_leading_coefficient':diff.ser(),'assertion':'-0.0007 < Im(angle_ratio_limit) < -0.0006','all_assertions_passed':True}
(p/'angle.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
