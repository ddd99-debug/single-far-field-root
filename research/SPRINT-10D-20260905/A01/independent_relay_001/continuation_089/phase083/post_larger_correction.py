"""ONE post-update full-response check, same family. Discovery UNVALIDATED."""
import sys,json,math
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT/'tasks/A2'))
from current_response import bundle,pair,norm
from escape4_correction import project
src=json.loads((OUT/'tasks/A2/REFINED_LARGER_RESPONSE.json').read_text()); beta=src['beta']
R=[complex(*z) for z in src['R']]; J=[[complex(*z) for z in col] for col in src['Jcolumns']];w=src['weights']
H=[[pair(a,b,w) for b in J] for a in J];g=[pair(R,a,w) for a in J]
lo=[max(-.2-b,-.5) for b in beta];hi=[min(1.8-b,.5) for b in beta]
constraints=[(8,17,4-(4+beta[8]-beta[17])),(9,0,4-(4+beta[9]-beta[0]))]
lam=.001;lip=sum(H[i][i] for i in range(18))+lam
eta=project([0.]*18,lo,hi,constraints);y=eta[:];tt=1
for _ in range(24000):
 grad=[g[i]+sum(H[i][j]*y[j] for j in range(18))+lam*y[i] for i in range(18)]
 en=project([y[i]-grad[i]/lip for i in range(18)],lo,hi,constraints)
 tn=(1+math.sqrt(1+4*tt*tt))/2;y=[en[i]+(tt-1)/tn*(en[i]-eta[i]) for i in range(18)];eta=en;tt=tn
bn=[max(-.2,min(1.8,b+e)) for b,e in zip(beta,eta)]
eta=[b-a for a,b in zip(beta,bn)]
new,RR,MM,_,ww=bundle(bn,96,320,False)
JJ=[sum(e*a[i] for e,a in zip(eta,J)) for i in range(len(R))]
linear=[r+j for r,j in zip(R,JJ)]
aa=[sum(eta[j]*J[j][i] for j in range(9)) for i in range(len(R))]
bb=[-sum(eta[j]*J[j][i] for j in range(9,18)) for i in range(len(R))]
CC=[(a+b)/2 for a,b in zip(aa,bb)]
result={'scope':'UNVALIDATED one post-update full-response check; no uniform continuation or root claim','input':'A2/REFINED_LARGER_RESPONSE.json','before_beta':beta,'after_beta':bn,'eta':eta,'before_norm':norm(R,w),'predicted_norm':norm(linear,w),'after_norm':norm(RR,ww),'Jnorm':norm(JJ,w),'Cnorm':norm(CC,w),'remainder_norm':norm([a-b for a,b in zip(RR,linear)],w),'squared_slope':2*pair(R,JJ,w),'step_cost':max(map(abs,eta)),'positive_axis_width':4+bn[8]-bn[17],'negative_axis_width':4+bn[9]-bn[0],'new_response':new}
(OUT/'POST_LARGER_CORRECTION.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='new_response'},indent=2))
