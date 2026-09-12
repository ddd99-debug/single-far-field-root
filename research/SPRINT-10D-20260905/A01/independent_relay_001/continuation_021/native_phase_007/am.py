from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s=(p/'cross.py').read_text(encoding='utf-8').split('Aa=C(a)*aa;Ab=C(b)*bb;gap=Ab-Aa')[0]
s+='''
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
'''
(p/'angle.py').write_bytes(s.encode('utf-8'))
