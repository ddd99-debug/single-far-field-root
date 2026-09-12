"""Signed diagnostic for the highest azimuthal coefficient at EVERY logarithmic order."""
from pathlib import Path
import json,cmath,math
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
ns={'__file__':str(Path(__file__).resolve().parent/'probe.py'),'__name__':'probe_definitions'}
exec(compile((p/'probe.py').read_text().split('\nrows=[]')[0],str(p/'probe.py'),'exec'),ns)
a,b,G,H,t=map(ns.get,['a','b','G','H','t'])
ha,hb=ns['ha'],ns['hb']; J=[]
for r,hs,rr in [(a,ha,'a'),(b,hb,'b')]:
 gr={l:G[l]*(1 if rr=='a' else t[l]) for l in G}
 tails=lambda l:sum(gr.get(j,0) for j in range(l,66,2))
 f=[(-l*(l-1)*gr.get(l,0)+2*(2*l+1)*tails(l+2)).conjugate() for l in range(66)]
 fa=[(-l*(l-1)*G.get(l,0)+2*(2*l+1)*sum(G.get(j,0) for j in range(l+2,66,2))).conjugate() for l in range(66)]
 hp=[-hs[1]]+[hs[l-1]-(l+1)*hs[l]/r for l in range(1,66)]
 ap=[(2*l+1)*(1j**l)*hp[l].real+(fa[l]-(2*l+1)*(1j**l)*ha[l].real)*hp[l]/ha[l] for l in range(66)]
 jr=sum(2/(2*l+1)*(r*r*f[l]*ap[l]+r*f[l]*f[l]) for l in range(66))
 J.append(jr)
beta=(15/(16*b**3*math.cos(b)**2)*(J[1]-J[0])).conjugate()
P=ns['pd'](0.,65)
aa=-sum(G[l]*P[l][2] for l in G)/(a*math.cos(a)); ax=-sum(G[l]*P[l][3] for l in G)/(a*math.cos(a))
bb=-sum(t[l]*G[l]*P[l][2] for l in G)/(b*math.cos(b)); bx=-sum(t[l]*G[l]*P[l][3] for l in G)/(b*math.cos(b))
disc=cmath.sqrt(bb*bb-4*beta);u=(bb+disc)/2;v=(bb-disc)/2
if abs(u)<abs(v):u,v=v,u;disc=-disc
r=v/u; L=ax/aa; limit=bx/(u-v)
def K(T):return (L*T-1)**2/((L*L-1)*(T*T-1))
rows=[]
for n in range(1,31):
 T=limit*(1-r**n)/(1+r**n);k=K(T)
 rows.append({'N':n,'ratio':[k.real,k.imag]})
out={'scope':'floating signed diagnostic, not certificate','J':[[z.real,z.imag] for z in J],'beta':[beta.real,beta.imag],'u':[u.real,u.imag],'v':[v.real,v.imag],'root_ratio_abs':abs(r),'Alog':[L.real,L.imag],'Llimit':[limit.real,limit.imag],'Klimit':[K(limit).real,K(limit).imag],'orders':rows}
(p/'top.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
