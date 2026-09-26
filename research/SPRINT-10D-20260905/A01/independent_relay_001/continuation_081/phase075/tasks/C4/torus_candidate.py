import json,time,math,cmath
from pathlib import Path
out=Path(__file__).parent
source=(out/'torus_scan_stdlib.py').read_text().replace('.65*a','.4*a').replace('return dict(R=R,','return dict(coefficients=[[c.real,c.imag] for c in cc],source_locations=ys,R=R,')
(out/'torus_candidate_source.py').write_text(source)
ns={'__name__':'torus_candidate_source','__file__':str(out/'torus_candidate_source.py')}
exec(compile(source,str(out/'torus_candidate_source.py'),'exec'),ns)
start=time.time();r=ns['run'](3.,.8,.15,.7,64,20);r['source_ratio']=.4;r['seconds']=time.time()-start
(out/'torus_candidate.json').write_text(json.dumps(r,indent=2))
print(json.dumps({k:v for k,v in r.items() if k not in ['coefficients','source_locations']}),flush=True)
cc=[complex(*c) for c in r['coefficients']];ys=r['source_locations'];dot=ns['dot'];surf=ns['surf'];G=ns['G']
d=(math.sin(.7),0.,math.cos(.7));rows=[]
for j in range(45):
 th=1.3+j*.0125;q=[]
 for i in range(513):
  x,n=surf(3.,.8,.15,2*math.pi*i/512,th)
  q.append(1j*dot(n,d)*cmath.exp(1j*dot(x,d))+sum(G(x,y,n)*c for y,c in zip(ys,cc)))
 steps=[cmath.phase(b/a) for a,b in zip(q[:-1],q[1:])]
 row=dict(theta=th,winding=sum(steps)/(2*math.pi),min_abs=min(map(abs,q)),max_phase_step=max(map(abs,steps)))
 rows.append(row);print(json.dumps(row),flush=True)
 (out/'torus_candidate_theta.json').write_text(json.dumps(rows,indent=2))
