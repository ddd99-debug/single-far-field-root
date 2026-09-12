from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'angle.py'),'__name__':'angle_for_characteristics'}
exec(compile((p/'angle.py').read_bytes(),str(p/'angle.py'),'exec'),ns)
C,R,D=ns['C'],ns['R'],ns['D'];a,b=ns['a'],ns['b']
A,B=ns['Aa'],ns['Aap'];absR=ns['absR'];sqrtR=ns['sqrtR']
disc=A*A-B*B
mag=absR(disc)
assert disc.im.lo>0 or disc.im.hi<0
sgn=1 if disc.im.lo>0 else -1
sq=C(sqrtR((mag+disc.re)/2),sgn*sqrtR((mag-disc.re)/2))
rows=[]
for sgn in [1,-1]:
 w=C(a)*(-A+sgn*sq)/(B*B)
 r=C(a)+A*w
 gap=C(b-a)+ns['gap']*w+ns['D2']*w*w
 rows.append({'sign':sgn,'w':w.ser(),'abs_w':absR(w).ser(),'r':r.ser(),'abs_r':absR(r).ser(),'affine_gap':gap.ser(),'abs_affine_gap':absR(gap).ser(),'simple_derivative_abs':absR(2*B*B*w+2*C(a)*A).ser()})
 assert absR(w).lo>0 and absR(w).hi<D('.001')
 assert absR(r).lo>1 and absR(gap).lo>1
 assert absR(2*B*B*w+2*C(a)*A).lo>0
for row in ns['rows']:
 wr=row['w'];w=C(R(*wr['re']),R(*wr['im']))
 assert absR(w).lo>D('.004')
out={'scope':'Full canonical inner characteristic limits and strict separation from both affine crossing limits; no field singularity assertion.','A':A.ser(),'B':B.ser(),'disc':disc.ser(),'rows':rows,'all_assertions_passed':True}
(p/'c.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))
