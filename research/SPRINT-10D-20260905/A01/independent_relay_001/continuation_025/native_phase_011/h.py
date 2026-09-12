from pathlib import Path
import contextlib,io,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'angle.py'),'__name__':'angle_for_actual_jet'}
log=io.StringIO()
with contextlib.redirect_stdout(log):exec(compile((p/'angle.py').read_bytes(),str(p/'angle.py'),'exec'),ns)
C,R,F=ns['C'],ns['R'],ns['F'];a=ns['a'];G=ns['G'];ha=ns['ha'];A=ns['Aa'];ca=ns['ca'];X=ns['X'];rat=ns['rat'];fact=ns['fact']
hp=[-ha[1]]+[ha[l-1]-C((l+1)/a)*ha[l] for l in range(1,66)]
K1=sum((G[l]*hp[l]/ha[l]*C(rat(ns['deriv'](l,2))) for l in G),C())
assert F(16,67)*F(70,69)**7<F(1,3)
err=(10*R(X)*rat(F(16**66*69**7,fact(66)))).hi
K1=C(K1.re+R(-err,err),K1.im+R(-err,err))
coeff=-C(ca/a)*A*A+A*K1
assert ns['absR'](coeff).lo>1
out={'scope':'Author diagnostic on the ACTUAL full first field only. Cubic coefficient of t[u0+tW] on its scaled exact inner wall. It is not the residual of the full nonlinear eigenfield.','K1':K1.ser(),'tail_component_bound':str(err),'cubic_coefficient':coeff.ser(),'abs_cubic':ns['absR'](coeff).ser(),'all_assertions_passed':True}
(p/'h.json').write_bytes(json.dumps(out,indent=2).encode())
(p/'h.log').write_bytes(log.getvalue().encode())
print(json.dumps(out,indent=2))
