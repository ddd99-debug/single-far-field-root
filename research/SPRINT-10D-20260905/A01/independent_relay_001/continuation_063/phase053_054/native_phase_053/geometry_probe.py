from joint_response import *
d=json.loads((P/'joint_a.json').read_text());x=d['x'];m=Joint();n=2049
target=[];common=[]
for j in range(n):
    th=PI*j/(n-1);u=math.cos(th);r=m.radii(x,u)[1];c=m.cr(x,u)
    target.append((r*math.sin(th),r*u));common.append((c*math.sin(th),x[14]+c*u))
Rta=math.exp(x[0]+sum(map(abs,x[1:5])));Rtb=math.exp(x[5]+sum(map(abs,x[6:10])));Rc=math.exp(x[10]+sum(map(abs,x[11:14])))
La=Rta*sum(abs(x[l])*l*(l+1)/2 for l in range(1,5));Lb=Rtb*sum(abs(x[5+l])*l*(l+1)/2 for l in range(1,5));Lc=Rc*sum(abs(x[10+l])*l*(l+1)/2 for l in range(1,4))
margin=(La+Lb+Rta+1+Rtb+Lc+Rc)*PI/(2*(n-1))
zgap=min(z for r,z in target)-max(z for r,z in common)
data={'x':x,'sphere_bound':m.geometry(x),'axial_gap_sample':zgap,'axial_lipschitz_margin_float':margin,'axial_lower_float':zgap-margin,'status':'analytic Lipschitz form evaluated in floating arithmetic, not interval certification'}
(P/'GEOMETRY_PROBE.json').write_text(json.dumps(data,indent=2));print(json.dumps(data,indent=2))
