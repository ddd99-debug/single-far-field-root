from fractions import Fraction as Q
from pathlib import Path
import json, hashlib, math

root=Path(__file__).resolve().parent
checks={}

# Exact auxiliary nonlinear-map test: A columns (1,0,1),(0,1,-1), b=(0,0,1).
# r=|t1|+|t2|+a; ||J||>=r/3, ||R||<=r^2 imply ||J+R||>=r/6 for r<=1/6.
tested=0
for i in range(-12,13):
    for j in range(-12,13):
        for h in range(13):
            t1,t2,a=Q(i,144),Q(j,144),Q(h,144)
            r=abs(t1)+abs(t2)+a
            if r>Q(1,6): continue
            y=(t1+(t1+a)**2,t2,t1-t2+a)
            assert sum(v*v for v in y)>=r*r/Q(36)
            if a>0: assert any(v!=0 for v in y)
            tested+=1
checks['injective_finite_chart_exact_grid']={'tested':tested,'bound':'norm(F)>=r/6','arithmetic':'rational exact','scope':'auxiliary algebra, not obstacle simulation'}

# Kernel breaks the all-rate conclusion while leaving no-O(a) conclusion intact.
rows=[]
for n in [2,3,5,10,100]:
    t,a=Q(1,n),Q(1,n*n)
    assert t*t-a==0
    rows.append({'n':n,'t':str(t),'a':str(a),'t_over_a':str(t/a),'F_exact':0})
checks['noninjective_chart_hostile_test']={'A':'zero','b':'(-1,0), outside range(A)','F':'(t^2-a,0)','exact_repairs':rows,'effect':'Cannot infer all-nearby nonrepair from first-order outside-range alone'}

# Real rather than complex shape controls: b=i is transverse to real A(t)=t.
for t in [Q(-2),Q(-1,7),Q(0),Q(3,11)]:
    for a in [Q(1,10),Q(1,100)]:
        assert t*t+a*a>0
checks['real_control_scope']={'A':'t in R -> t in C','b':'i','exact_norm_squared':'t^2+a^2','complex_cancellation':'t=-i*a is illegal real shape control'}

# An exact finite observation projection can hide a whole response component.
full=[Q(0),Q(0),Q(0),Q(1)]
assert full[:3]==[0,0,0] and sum(v*v for v in full)==1
checks['finite_observation_hostile_test']={'projection_first_3':'zero','full_norm_squared':1,'effect':'No finite observation truncation used in theorem'}

# A nonzero incident factor is essential in a finite-exception center count.
# Auxiliary U(x,y,z)=x+i*y has its whole z-axis zero.
for z in [-100,-1,0,1,100]:
    U=complex(0,0)
    b=U*complex(1,z)
    assert b==0
checks['common_control_count_nodal_exception']={'auxiliary_U':'x+i*y','zero_locus':'entire z-axis','effect':'A count of repairable centers must explicitly restrict to U(z)!=0; this auxiliary function is not a physical plane response'}

(root/'CHECK.json').write_text(json.dumps(checks,indent=2),encoding='utf8')
print(json.dumps(checks,indent=2))

