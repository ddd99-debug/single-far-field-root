import json,sys,importlib.util
from pathlib import Path
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
web=Path('/mnt/data/goal20b_work/research/WEB_B01_RELAY_20260913')
P=web/'WEB-B01-R026/v024_goal20_same_phase_fredholm/inputs'
spec=importlib.util.spec_from_file_location('ar',P/'interval_helpers_original.py');ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,C=ar.I,ar.C
read=lambda f:json.loads((P/f).read_text())
same=read('same_phase_certificate_original.json') if (P/'same_phase_certificate_original.json').exists() else json.loads((web/'WEB-B01-R026/v025_goal20_matched_head_assembly/inputs/same_phase_certificate_original.json').read_text())
iv=lambda d:I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
src=same['source'];u=iv(src['u']);z=C(iv(src['z_real']),iv(src['z_imag']));c=C(u,I('1/10'))
a=iv(src['a']);b=iv(src['b']);A=I('1.0003');si=I('1.0006');d0=iv(same['normal_correction']['d0']);rlo=a-d0
ca=read('current_a_source_original.json')['source_a_corrections'];ss=read('current_sources_original.json');cb=ss['source_b_corrections'];cp=ss['source_p_corrections'];jj=read('joint_fields_original.json');vg=jj['outgoing_first_geometry'];qg=jj['outgoing_second_joint']
def cc(xs,n):return C(*xs[n]) if n<len(xs) else C()
def uabs(c):return c.r.ab()+c.i.ab()
p=web/'WEB-B01-R026/v031_goal20_schur_feedback/inputs/head128_source_outgoing.txt'
s=p.read_text().split();m,n=map(int,s[:2]);v=s[2:];sc=[[C(v[2*(i*n+j)],v[2*(i*n+j)+1]) for j in range(n)] for i in range(m)]
sums=[I(0) for _ in range(4)];arr=[]
for n in range(512):
 fac=(I(n)+I('1/2')).sqrt()/A**n
 s0,s1,s2=sc[n] if n<m else [C(),C(),C()]
 dA=cc(ca,n)+cc(vg,n)+cc(qg,n)-s0*fac;dB=cc(cb,n)-s1*fac;dP=cc(cp,n)-s2*fac
 d=dA+c*dB+z*dP;v=uabs(d)
 w=ar.expi(a+2*d0)*(a/rlo)**(n+1)*si**n
 val=v*w;der=val*(2+I(n+1)/rlo)
 sums[0]+=v;sums[1]+=val;sums[2]+=der
 arr.append((n,float(v.hi/2**512),float(val.hi/2**512),float(der.hi/2**512)))
print('sum coef, inner E1.0006 field, inner radial',*[float(x.hi/2**512) for x in sums[:3]])
print('top derivative',sorted(arr,key=lambda x:-x[3])[:15])
print('v0',arr[:3])
