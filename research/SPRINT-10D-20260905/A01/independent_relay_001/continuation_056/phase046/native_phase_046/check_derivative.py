"""Independent centered-difference diagnostic, not a certified theorem."""
import json,time
from decimal import Decimal as D
import nonlinear as nl
s=nl.Test(8,18,110);t=D('.001')
y=[D('1e-5'),D('-2e-6'),D('3e-6')]+[D(0)]*6+[D(s.seed['u']),D('.03')]
direction=[D((-1)**j)*D('1e-4')/(j+1) for j in range(9)]+[D('.01'),D('.02')]
f,J,info,c=s.evaluate(y,t,True)
out=[]
for eps in [D('1e-12'),D('1e-20')]:
    fp=s.evaluate([v+eps*d for v,d in zip(y,direction)],t,False)[0]
    fm=s.evaluate([v-eps*d for v,d in zip(y,direction)],t,False)[0]
    analytic=[sum(z*d for z,d in zip(row,direction)) for row in J]
    fd=[(fp[r]-fm[r])/(2*eps) for r in range(1,12)]
    err=max(abs(x-z) for x,z in zip(fd,analytic));size=max(map(abs,analytic))
    out.append({'step':str(eps),'max_absolute_error':str(err),'max_derivative':str(size),'relative_max_error':str(err/size)})
result={'scope':'AUTHOR_ONLY finite derivative diagnostic including actual solved inner coefficients and real outer roots','tests':out}
(nl.ROOT/'DERIVATIVE_CHECK.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
