from pathlib import Path
import math, json
out=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2')
b=.25
def rho(s):
    return math.exp(-1/s) if s>0 else 0.0
def eta(t):
    return rho(t+b)/(rho(t+b)+rho(b-t))
def simp(f,a,b,n=20000):
    h=(b-a)/n
    return h/3*(f(a)+f(b)+4*sum(f(a+(2*j-1)*h) for j in range(1,n//2+1))+2*sum(f(a+2*j*h) for j in range(1,n//2)))
def hh(t):
    return math.exp(4+1/(t+b)) if t < -b else 0.0
R=math.pi
a=R/10
delta=.1
samples=[]
for t in [-1,-.6,-.5,-.4,-.25,0,.25,.4,.5,.6,1]:
    intervals=[]
    for sign in [1,-1]:
        hval=hh(sign*t)
        lam=1+sign*delta*t
        if hval<1:
            intervals.append([R+a*lam*(1-math.sqrt(1-hval)),R+a*lam*(1+math.sqrt(1-hval))])
        else:
            intervals.append(None)
    samples.append({'t':t,'Dplus':intervals[0],'Dminus':intervals[1]})
J=simp(lambda t:(2*eta(t)-1)*math.sin(math.pi*t),0,1)
Ire=simp(lambda t:eta(t)*math.cos(math.pi*t),-1,1)
Iim=-simp(lambda t:eta(t)*math.sin(math.pi*t),-1,1)
M=simp(lambda t:eta(t)*t,-1,1)
# Diagnostic checks use independently integrated sphere angular coordinate formula.
def full_layer_numeric(r):
    if r==0:
        return complex(-R,0)
    return complex(R/(2*r)*simp(lambda s:math.cos(s),abs(R-r),R+r), R/(2*r)*simp(lambda s:math.sin(s),abs(R-r),R+r))
radial=[]
for ratio in [0,.2,.5,.9,1,1.1,2]:
    r=ratio*R
    num=(-1/R)*full_layer_numeric(r)
    exact=(math.sin(r)/r if r else 1.0) if ratio<1 else 0.0
    radial.append({'r_over_R':ratio,'layer_real':num.real,'layer_imag':num.imag,'exact':exact,'absolute_error':abs(num-exact)})
record={'status':'diagnostic_float_only','normalization':{'k':1,'R':R,'a':a,'b':b,'delta':delta},'J':J,'exact_J_lower':(1+1/math.sqrt(2))/math.pi,'exact_J_upper':2/math.pi,'I_real':Ire,'I_imag':Iim,'farfield_at_d_real':-R*Ire/2,'farfield_at_d_imag':-R*Iim/2,'M':M,'source_center_values':{'Aplus':.5,'Aminus':-.5,'Tplus':1.5,'Tminus':.5},'exact_common_equator_total_trace':1,'source_full_sphere_checks':radial,'geometry_samples':samples,'integrator':'composite Simpson n=20000; no assertion of validated numerical bounds'}
(out/'COMPUTATION.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
