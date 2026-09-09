"""Follow-up exploration of a candidate physical nodal ring. No certification."""
import json
import math
from two_sphere_probe_v1 import Pair

out=[]
for n in (16,22,30,40):
    pair=Pair(3,5,n)
    root=pair.root(2.27,-0.55)
    case={"a":3,"c":5,"n":n,"root":root,"boundary_residual_max":pair.residual()}
    print(json.dumps(case),flush=True);out.append(case)
for a,c in ((3,6),(3,7),(3,8),(3,10),(4,7),(4,8),(4,10),(5,8),(5,10),(5,12)):
    pair=Pair(a,c,30);found=[]
    for i in range(1,10):
        rho=i*(a+2)/10
        for j in range(25):
            z=-c+a+0.15+j*(2*c-2*a-0.3)/24
            if pair.exterior(rho,z,.03):
                root=pair.root(rho,z)
                if root and all(math.hypot(root[0]-v[0],root[1]-v[1])>1e-4 for v in found):
                    found.append(root)
    case={"a":a,"c":c,"n":30,"roots":found,"boundary_residual_max":pair.residual()}
    print(json.dumps(case),flush=True);out.append(case)
with open('results/relay001/continuation_013/two_sphere_probe_v2.json','w',encoding='utf-8') as f:
    json.dump({"status":"EXPLORATORY_ONLY_NO_OPERATOR_TAIL_OR_INTERVAL_BOUNDS","cases":out},f,indent=2)
