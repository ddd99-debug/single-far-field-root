"""Generate one exact decimal-rational candidate from floating exploration.
The certified mathematical object is the written decimal list; its method
of discovery is not used as an accuracy premise.
"""
import json
from two_sphere_probe_v1 import Pair
p=Pair(3,8,50)
data={'a':'3','c':'8','n':50,'coefficient_semantics':'each written decimal is an exact rational',
      'coefficients':[[repr(z.real),repr(z.imag)] for z in p.cs],
      'center':['1.75466366726817','-4.81897640609269'], 'box_radius':'0.00001'}
h=1e-5;rho,z=map(float,data['center'])
dr=(p.field(rho+h,z)-p.field(rho-h,z))/(2*h)
dz=(p.field(rho,z+h)-p.field(rho,z-h))/(2*h)
det=dr.real*dz.imag-dr.imag*dz.real
data['preconditioner']=[[repr(dz.imag/det),repr(-dz.real/det)],
                        [repr(-dr.imag/det),repr(dr.real/det)]]
with open('results/relay001/continuation_013/multipoles_v1.json','x',encoding='utf-8') as f:
    json.dump(data,f,indent=2)
print(json.dumps({'n':p.n,'exploratory_boundary_residual':p.residual(),'preconditioner':data['preconditioner']}))
