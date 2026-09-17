import json, math
from pathlib import Path
root=Path('/mnt/data/goal20_work15/parent14/WEB_B01_RELAY_20260913/WEB-B01-R026/v027_goal20_eventual_high_block')
p=json.loads((root/'inputs/same_phase_certificate_original.json').read_text()); ept=json.loads((root/'inputs/true_endpoint_original.json').read_text())
def f(d):return int(d['hi_integer'])/2**d['binary_scale']
a=f(p['source']['a']);b=f(p['source']['b']);d0=f(p['normal_correction']['d0']);h=f(ept['endpoint_actual_root_norm']);A=1.0003
for name,R,dr,M in [('inner',a,d0,.706),('outer',b,h,7)]:
 eps=dr/R; Aj=A*R/a; rmin=Aj*(1-eps); t=1/rmin**2
 varg=(2*eps+eps**2)/((1-eps)**2*(Aj**2-1));nu=1/(1-eps)/math.sqrt(1-varg)-1
 inv0=(R/a)*math.sqrt(math.pi)*math.sqrt(1+1/Aj**2)/(1-nu)
 print(name,'R',R,'dr',dr,'rmin',rmin,'varg',varg,'nu',nu,'inv0',inv0)
 for N in [64,128,256,1024,4096,16384,32768,65536,131072,262144]:
  J=N//2
  EL1=math.exp(1/(4*(N+1)))/(math.sqrt(math.pi)*(N+1))*(t/(2*(1-t)**1.5)+1/(4*math.sqrt(1-t)))
  EL2=(1/math.sqrt(2)+1/math.sqrt(math.pi))*t**(J+1)/(1-t)
  ER=(1/math.sqrt(2)/(1-t))*M*M/((2*N-1)*(1-M*M/(2*N)))
  total=a/(R-dr)*(EL1+EL2+ER)
  theta=inv0*total
  print(N,EL1,EL2,ER,total,theta, inv0/(1-theta) if theta<1 else None)
