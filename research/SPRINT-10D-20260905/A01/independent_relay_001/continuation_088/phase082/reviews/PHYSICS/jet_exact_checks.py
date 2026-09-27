"""Independent exact finite algebra calibration for the bound jet review."""
from fractions import Fraction as F
from pathlib import Path
import json

def rank(rows):
    a=[list(map(F,r)) for r in rows]
    if not a: return 0
    r=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][col]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        z=a[r][col]; a[r]=[v/z for v in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][col]:
                z=a[i][col]; a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r

# Coordinates: u,g1,g2,g3,H11,H22,H33,H12,H13,H23.
k=F(3,2)
axes=[(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))]
directions=axes+[(F(3,5),F(4,5),F(0)),(F(3,5),F(0),F(4,5)),(F(0),F(3,5),F(4,5))]
jets=[]
for w in axes: jets.append([0]+[k*t for t in w]+[0]*6)
for w in directions:
    x,y,z=w
    jets.append([1,0,0,0,-k*k*x*x,-k*k*y*y,-k*k*z*z,-k*k*x*y,-k*k*x*z,-k*k*y*z])
assert len(jets)==9 and rank(jets)==9
assert all(j[4]+j[5]+j[6]+k*k*j[0]==0 for j in jets)

# Coefficients of 3*x^T B*x - trace(B)*|x|^2, B symmetric.
singular_rows=[]
for x,y,z in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]:
    r2=x*x+y*y+z*z
    singular_rows.append([3*x*x-r2,3*y*y-r2,3*z*z-r2,6*x*y,6*x*z,6*y*z])
assert rank(singular_rows)==5
assert all(sum(a*b for a,b in zip(row,[1,1,1,0,0,0]))==0 for row in singular_rows)

# Radial differential operators represented by formal coefficient symbols.
# D(chi*f') - chi*(Df)' has coefficients f''':0, f'':2chi',
# f':chi''+2chi'/r+2chi/r^2. Exact sample catches the rejected sign.
r=F(7,3); chi=F(5,4); chi1=F(2,9); chi2=F(-4,7)
f1=F(9,8); f2=F(-5,6); f3=F(13,11)
expanded=chi2*f1+2*chi1*f2+chi*f3+2/r*(chi1*f1+chi*f2)-chi*(f3+2/r*f2-2/r**2*f1)
formula=2*chi1*f2+(chi2+2*chi1/r+2*chi/r**2)*f1
rejected=2*chi1*f2+(chi2+2*chi1/r-2*chi/r**2)*f1
assert expanded==formula and formula!=rejected

out={
  'arithmetic':'exact fractions.Fraction only',
  'local_helmholtz_jet_rank':rank(jets),
  'ambient_jet_coordinates':10,
  'only_trace_relation_checked':True,
  'hessian_singularity_constraint_rank':rank(singular_rows),
  'trace_hessian_is_only_free_singular_direction':True,
  'radial_commutator_expanded':str(expanded),
  'radial_commutator_repaired':str(formula),
  'radial_commutator_rejected_sign':str(rejected),
  'scope':'Finite exact algebra checks. Actual distorted-jet surjectivity is established by the independent full-background reciprocity/Rellich argument in JET_REVIEW.md, not by these free-space samples.'
}
Path(__file__).with_name('JET_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
