"""Finite-truncation large-w continuation of candidate cubic graph collisions.
All outputs are exploratory and do not assert continuation of a field zero germ.
"""
import cmath,json
from root_collision_probe import seed

a,b,ec,evaluate=seed(64,512)
def graphs(u,w):
    _,_,A=evaluate(u); s=cmath.sqrt(1-u*u)
    cs=[]; rs=[]; ws=[]
    for R,aa,e in ((a,A[0],ec),(b,A[1],0j)):
        c1=s*aa;c2=s*s*(e+aa*aa/R);c3=s**3*((R*R+4)/(6*R*R)*aa**3+2*aa*e/R)
        cs.append([c1,c2,c3]);rs.append(R+c1*w+c2*w*w+c3*w**3);ws.append(c1+2*c2*w+3*c3*w*w)
    return rs,ws,cs
def du(u,w):
    ep=1e-6;gp=graphs(u+ep,w)[0];gm=graphs(u-ep,w)[0]
    return [(p-m)/(2*ep) for p,m in zip(gp,gm)]
rows=[]
for w in (1,2,5,10,20,50,100,200):
    u=.07637312639911413-.08605676027323793j
    for _ in range(30):
        rs,ws,cs=graphs(u,w);ds=du(u,w);step=(rs[0]-rs[1])/(ds[0]-ds[1]);u-=step
        if abs(step)<1e-14:break
    rs,ws,cs=graphs(u,w);ds=du(u,w);r=rs[1]
    gU=(1-u*u)/(r*r);gW=-w*w/(r*r*(1-u*u))
    aa=1+gU*ds[0]**2+gW*ws[0]**2
    bb=1+gU*ds[1]**2+gW*ws[1]**2
    ab=1+gU*ds[0]*ds[1]+gW*ws[0]*ws[1]
    rows.append({'w':w,'u':u,'r':r,'r_over_w':abs(r)/w,'relative_graph_residual':abs(rs[0]-rs[1])/(1+abs(r)),
                 'normal_squared_cosine':ab*ab/(aa*bb),'normal_gram_determinant':aa*bb-ab*ab})
def pack(x):
    if isinstance(x,complex):return [x.real,x.imag]
    if isinstance(x,list):return [pack(v) for v in x]
    if isinstance(x,dict):return {k:pack(v) for k,v in x.items()}
    return x
result=pack({'status':'EXPLORATORY_NONCERTIFIED','L':64,'Q':512,'rows':rows,
             'unproved':'No certified infinite seed error and no continuation of boundary zero germs to these intersections.'})
with open('logs/relay001/continuation_010_second_pass/root_collision_branch.json','w',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
